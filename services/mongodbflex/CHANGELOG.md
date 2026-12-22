## v1.7.0
- **Breaking Change:** `storage` field of `UpdateInstancePayload` and `PartialUpdateInstancePayload` changed from type `Storage` to the new model class `StorageUpdate`
- **Deprecation:** `var_class` field of `StorageUpdate` is deprecated. Since November 2026, the API rejects requests that attempt to modify the storage class.

## v1.6.0
- **Chore:** Bump minimum Python version to 3.11
- **Chore:** Support Python version 3.15
- **Chore:** Update dependencies

## v1.5.0
- **Chore:** Bump minimum Python version to 3.10
- **Chore:** Update dependencies

## v1.4.0
- **Breaking change:** Introduce validators for `name`, `database` and `username`

## v1.3.0
- **Feature:** regenerate with openapi-generator v7.22.0

## v1.2.3
- **Feature:** client now supports UUID and decimal types
- **Bugfix:** timeouts now passed to requests library

## v1.2.2
- **Docs:** Extend description of `roles` field in `CreateUserPayload`, `PartialUpdateUserPayload`, `UpdateUserPayload` and `User` model

## v1.2.1
- **Improvement:** Improve documentation for user roles field with descriptions of available values and behavior

## v1.2.0
- **Version**: Minimal version is now python 3.9

## v1.1.0
- **Breaking Change:** Add required `region` parameter to all API methods.
- **Feature:** Add new methods `clone_instance()` and `restore_instance()`.
- **Feature:** Add new models `InstanceFlavor` and `InstanceResponse`.

## v1.0.1 (2025-05-09)
    - **Feature:** Update user-agent header

## v1.0.0 (2025-05-05)
    - **Breaking Change:** Introduce typed enum constants for status attributes

## v0.3.0 (2025-01-21)

- **Breaking change**: Delete endpoint made private.

## v0.2.1 (2025-01-14)

- **Bugfix**: `configuration.py` region adjustment was missing

## v0.2.0 (2025-01-13)

- **Breaking Change:**: `get_host_from_settings` returns an error if a region is specified for a global URL.

STACKIT will move to a new way of specifying regions, where the region is provided as a function argument instead of being set in the client configuration. Once all services have migrated, the methods to specify the region in the client configuration will be removed.

## v0.1.0 (2024-12-04)

- Manage your STACKIT MongoDB Flex resources
- [Usage example](https://github.com/stackitcloud/stackit-sdk-python/tree/main/examples/mongodbflex)
