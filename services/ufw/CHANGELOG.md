## v0.5.0

- **Feature:** Add new model class `ICMPParameters` and optional `icmp_parameters` field to `CreateRulePayload`, `UpdateRulePayload` and `RuleResponse` models
- **Feature:** Add optional `description` and `remote_security_group_id` fields to `UpdateRulePayload` model
- **Improvement:** `source_ip` field of `CreateRulePayload`/`UpdateRulePayload` is no longer required

## v0.4.0

- **Feature:** Add optional `sync_status` field to `RuleResponse` model

## v0.3.0

- **Breaking Change:** `list_provider_options` now returns a single `ProviderOptionsResponse` instead of `List[ProviderOptionsResponse]`, matching the endpoint's actual (non-array) response
- **Breaking Change:** Removal of `security_group` field from `RuleResponse` model
- **Breaking Change:** `type` field in `RuleResponse` model now validates against a fixed set of values (`ACL`, `SecurityRule`, `SecurityGroup`); previously any string was accepted
- **Breaking Change:** Rule type `PublicIP` is no longer supported: it can no longer be used to create rules (`CreateRulePayload.type`) or to filter `list_rules`
- **Feature:** Add `ref_id`, `remote_security_group_name` and `stateful` fields to `RuleResponse` model
- **Feature:** Add `remote_security_group_id` and `stateful` fields to `CreateRulePayload` model

## v0.2.0

- **Chore:** Bump minimum Python version to 3.11 
- **Chore:** Support Python version 3.15
- **Chore:** Update dependencies

## v0.1.0

- **New**: STACKIT Unified Firewall (UFW) module
