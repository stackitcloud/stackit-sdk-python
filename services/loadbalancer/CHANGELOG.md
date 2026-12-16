## v0.14.0
- **Feature:** Add new optional field `access_logs` to `LoadBalancerOptions` model
- **Feature:** Add new optional field `disable_connection_reuse` to `HttpHealthChecks` model
- **Improvement:** Add validation for `path` field in `HttpHealthChecks` model

## v0.13.0
- **Chore:** Bump minimum Python version to 3.11
- **Chore:** Support Python version 3.15
- **Chore:** Update dependencies

## v0.12.0
- **Feature:** Add new enum values `TYPE_IP_EXHAUSTED`, `TYPE_DNS_NOT_CONFIGURED` and `TYPE_VM_PORT_NOT_CONFIGURED` to `LoadBalancerError` model

## v0.11.0
- **Chore:** Bump minimum Python version to 3.10
- **Chore:** Update dependencies

## v0.10.0
- **Feature:** regenerate with openapi-generator v7.22.0

## v0.9.3
- Add HTTP 429 status code to some API client methods

## v0.9.2
- **Improvement:** Increase limit for `max_credentials` in `GetQuotaResponse` model to 1000000
- **Improvement:** Update docs of `get_quota` method

## v0.9.1
- **Feature:** client now supports UUID and decimal types
- **Bugfix:** timeouts now passed to requests library

## v0.9.0
- **Feature:** Add new fields `AltPort` and `HttpHealthCheck` to `ActiveHealthCheck`

## v0.8.1
- Update regular expressions to allow longer names

## v0.8.0
- **Feature:** Add new fields `max_credentials`, `used_credentials` and `used_load_balancers` to `GetQuotaResponse` model

## v0.7.0
- **Feature**: Add new attribute `labels` to `LoadBalancer`, `CreateLoadBalancerPayload`, `UpdateLoadBalancerPayload` model classes

## v0.6.0
- **Version**: Minimal version is now python 3.9

## v0.5.0
- **Feature:** Add new field `load_balancer_security_group` in `LoadBalancer`, `CreateLoadBalancerPayload` and `UpdateLoadBalancerPayload` Models

## v0.4.1
- **Internal:** Improve deserializing and error types

## v0.4.0 (2025-06-12)
- **Feature:** Add new field `disable_target_security_group_assignment` in `LoadBalancer`, `CreateLoadBalancerPayload` and `UpdateLoadBalancerPayload` Models

## v0.3.0 (2025-06-10)
- **Feature:** Add new field `target_security_group` in `LoadBalancer` Model

## v0.2.4 (2025-06-02)
- **Improvement:** Adjusted `GetQuotaResponse` and `RESTResponseType` message

## v0.2.3 (2025-05-09)
- **Feature:** Update user-agent header

## v0.2.2 (2025-03-18)
- Adapted to minor API changes

## v0.2.1 (2025-01-14)

- **Bugfix**: `configuration.py` region adjustment was missing

## v0.2.0 (2025-01-13)

- **Breaking Change:**: `get_host_from_settings` returns an error if a region is specified for a global URL.

STACKIT will move to a new way of specifying regions, where the region is provided as a function argument instead of being set in the client configuration. Once all services have migrated, the methods to specify the region in the client configuration will be removed.

## v0.1.0 (2024-12-04)

- Manage your STACKIT Load Balancer resources
- [Usage example](https://github.com/stackitcloud/stackit-sdk-python/tree/main/examples/loadbalancer)
