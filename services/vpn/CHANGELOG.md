## v0.9.0
- **Feature:** Add new optional fields `local_ts` and `remote_ts` (negotiated local/remote traffic selectors) to `Phase2Status`

## v0.8.0
- **Chore:** Bump minimum Python version to 3.11
- **Chore:** Support Python version 3.15
- **Chore:** Update dependencies
- 
## v0.7.3
- **Improvement:** Relax maximum `rekey_time` validation to `86400` (previously `28800`) in `TunnelConfigurationPhase1`
- **Improvement:** Relax maximum `rekey_time` validation to `14400` (previously `3600`) in `TunnelConfigurationPhase2`

## v0.7.2
- **Breaking Change:** `predefined_network_prefix` attribute in `NetworkConfig` model class changed type from `Optional[List[str]]` to `Optional[str]` to match actual API behavior
- **Improvement:** Relax minimum ASN validation to `1` (previously `64512`) for `as_path_contains_any` and `first_asn` in `BGPFilterRuleMatch` and `remote_asn` in `BGPTunnelConfig`

## v0.7.1
- **Fix:** Corrected an invalid `pyproject.toml` build configuration (`wheel-sources` instead of `wheel.sources`) that caused `import stackit.vpn` to fail with `ModuleNotFoundError`

## v0.7.0
- **Feature:** Add support for managing BGP filters and BGP filter rules on gateways (new API methods and models)
- **Feature:** Add new optional field `inbound_filter_id` to `BGPTunnelConfig`
- **Feature:** Add new optional field `network_config` (`NetworkConfig`) to `Gateway`, `GatewayResponse`, `CreateGatewayPayload` and `UpdateGatewayPayload`
- **Feature:** Add `sha2_512` as allowed value for `integrity_algorithms` in `Phase`
- **Improvement:** Add `RESOURCE_IN_USE` as allowed value for `reason` in `ApiErrorDetail`

## v0.6.0
- **Chore:** Bump minimum Python version to 3.10
- **Chore:** Update dependencies

## v0.5.0
- **Fix:** Flag `local_asn` field as required for `BGPGatewayConfig`
- **Feature:** Add `error_message` field to `GatewayStatusResponse`
- **Improvement:** Add description that `RoutingType` can only be set at the creation

## v0.4.0
- **Feature:** Add new optional attribute `labels` to `CreateGatewayConnectionPayload` and `UpdateGatewayConnectionPayload`

## v0.3.0
- **Breaking Change:** switch from `v1beta` version to `v1` version of the API

## v0.2.0
- **Feature:** regenerate with openapi-generator v7.22.0

## v0.1.0
- Initial publication of STACKIT Python SDK module for STACKIT VPN service
