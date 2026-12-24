import atexit
import threading
import time
import uuid
from concurrent import futures
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from typing import Optional

import jwt
import requests
from pydantic import BaseModel, ConfigDict, Field
from requests import Request
from requests.auth import AuthBase


class ServiceAccountKeyCredentials(BaseModel):
    model_config = ConfigDict(strict=True, populate_by_name=True)

    audience: str = Field(alias="aud")
    issuer: str = Field(alias="iss")
    key_id: str = Field(alias="kid")
    private_key: Optional[str] = Field(None, alias="privateKey")
    subject: str = Field(alias="sub")


class ServiceAccountKey(BaseModel):
    model_config = ConfigDict(strict=True)

    active: bool
    created_at: datetime = Field(alias="createdAt")
    credentials: ServiceAccountKeyCredentials
    id: str
    key_algorithm: str = Field(alias="keyAlgorithm")
    key_origin: str = Field(alias="keyOrigin")
    key_type: str = Field(alias="keyType")
    public_key: str = Field(alias="publicKey")
    valid_until: Optional[datetime] = Field(None, alias="validUntil")


class KeyAuth(AuthBase):
    DEFAULT_TOKEN_ENDPOINT = "https://service-account.api.stackit.cloud/token"  # noqa S105 false positive
    TOKEN_EXPIRY_CHECK_INTERVAL = timedelta(seconds=60)
    EXPIRATION_LEEWAY = timedelta(minutes=5)
    MAX_REFRESH_RETRIES = 3

    timeout: Optional[int] = 30
    initial_token: Optional[str]
    access_token: Optional[str]
    refresh_token: Optional[str]
    token_endpoint: str
    token_expiry_check_interval: int
    lock: threading.Lock
    executor: ThreadPoolExecutor
    refresh_future: Optional[futures.Future]
    service_account_key: ServiceAccountKey
    _stop: threading.Event
    _refresh_thread: Optional[threading.Thread]

    def __init__(
        self,
        service_account_key: ServiceAccountKey,
        token_endpoint: Optional[str] = None,
    ):
        self.service_account_key = service_account_key
        self.token_endpoint = token_endpoint if token_endpoint else self.DEFAULT_TOKEN_ENDPOINT
        self.lock = threading.Lock()
        self.executor = ThreadPoolExecutor(max_workers=1)
        self.access_token = None
        self.refresh_future = None
        self._stop = threading.Event()
        self._refresh_thread = None
        self.__create_initial_token()
        self.__fetch_token_from_endpoint()
        self.__start_token_refresh_task()

        atexit.register(self.__shutdown)

    def __call__(self, r: Request) -> Request:
        with self.lock:
            if self.__is_token_expired(self.access_token):
                # A failed refresh is not final, e.g. the token endpoint may be available again. Therefore,
                # start a new one. If it fails as well, waiting for it below raises the error.
                if self.refresh_future is None or self.refresh_future.done():
                    self.refresh_future = self.executor.submit(self.__refresh_token)
                refresh_future = self.refresh_future
            else:
                refresh_future = None

        # Do not hold the lock while waiting. The refresh worker acquires it when
        # updating the access token.
        if refresh_future is not None:
            refresh_future.result()

        with self.lock:
            r.headers["Authorization"] = f"Bearer {self.access_token}"
        return r

    def close(self) -> None:
        """Stop the background token refresh and release its worker.

        Call this when the instance is no longer needed, for example after
        replacing it during key rotation in a long-running process. Without it
        the refresh thread keeps running and keeps requesting tokens. When it
        returns, no refresh is running and none will start. Safe to call more
        than once.
        """
        # Set under the lock so the refresh loop cannot submit after shutdown.
        with self.lock:
            self._stop.set()
        atexit.unregister(self.__shutdown)
        thread = self._refresh_thread
        if thread is not None and thread is not threading.current_thread():
            thread.join()
        self.executor.shutdown(wait=True, cancel_futures=True)

    def __create_initial_token(self) -> None:
        payload = {
            "iss": self.service_account_key.credentials.issuer,
            "sub": self.service_account_key.credentials.subject,
            "aud": self.service_account_key.credentials.audience,
            "jti": str(uuid.uuid4()),
            "iat": datetime.utcnow(),
            "exp": datetime.utcnow() + timedelta(minutes=10),
        }
        headers = {"kid": str(self.service_account_key.credentials.key_id)}
        self.initial_token = jwt.encode(
            payload,
            self.service_account_key.credentials.private_key,
            headers=headers,
            algorithm="RS512",
        )

    def __fetch_token_from_endpoint(self) -> None:
        body = {
            "grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
            "assertion": self.initial_token,
        }
        try:
            response = requests.post(self.token_endpoint, data=body, timeout=self.timeout)
            response.raise_for_status()
            response_json = response.json()
            with self.lock:
                self.access_token = response_json["access_token"]
                self.refresh_token = response_json["refresh_token"]
        except requests.RequestException as e:
            raise requests.RequestException("Initial token fetch failed") from e

    def __start_token_refresh_task(self):
        def token_refresh_task():
            while not self._stop.wait(self.TOKEN_EXPIRY_CHECK_INTERVAL.total_seconds()):
                with self.lock:
                    if self._stop.is_set():
                        return
                    # Do not raise the error of a failed refresh here, it would end this thread. The next
                    # interval tries again, and requests report the error if they need a new token.
                    if self.__is_token_expired(self.access_token) and (
                        self.refresh_future is None or self.refresh_future.done()
                    ):
                        self.refresh_future = self.executor.submit(self.__refresh_token)

        thread = threading.Thread(target=token_refresh_task)
        thread.daemon = True
        thread.start()
        self._refresh_thread = thread

    def __refresh_token(self):
        with self.lock:
            refresh_token = self.refresh_token

        if self.__is_token_expired(refresh_token):
            self.__create_initial_token()
            self.__fetch_token_from_endpoint()
            return

        body = {
            "grant_type": "refresh_token",
            "refresh_token": refresh_token,
        }

        last_exception = None
        for _ in range(self.MAX_REFRESH_RETRIES):
            if self._stop.is_set():
                return
            try:
                response = requests.post(self.token_endpoint, data=body, timeout=self.timeout)
                response.raise_for_status()
                response_data = response.json()
                new_token = response_data.get("access_token")
                with self.lock:
                    self.access_token = new_token
                return
            except requests.RequestException as e:
                last_exception = e

        raise requests.RequestException("Token refresh failed after retries") from last_exception

    def __is_token_expired(self, token: Optional[str]) -> bool:
        try:
            decoded_token = jwt.decode(token, options={"verify_signature": False})
            exp = decoded_token.get("exp")
            if exp is None:
                return True
            return time.time() > (float(exp) - self.EXPIRATION_LEEWAY.total_seconds())
        except (jwt.InvalidTokenError, TypeError, ValueError):
            return True

    def __shutdown(self):
        self.executor.shutdown(wait=False)
