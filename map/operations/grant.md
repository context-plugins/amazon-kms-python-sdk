<!-- Generated file — do not edit; regenerated with the SDK. -->

# Grant — operations

Accessor: `client.grant` · Source: `amazon_kms/apis/grant.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.grant.create_grant

- **Route**: `POST /#CreateGrant`
- **Auth**: `sigv4`
- **Signature**: `def create_grant(x_amz_target: XAmzTargetAwsKeyManagementServiceGrantApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGrantErrorBody]`
- **Error**: `CreateGrantErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKeyManagementServiceGrantApiOrStr` | `amazon_kms/models/enums/x_amz_target_aws_key_management_service_grant_api.py` |
| `CreateGrantErrorBody` | `amazon_kms/errors/create_grant_error.py` |

### client.grant.list_grants

- **Route**: `POST /#ListGrants`
- **Auth**: `sigv4`
- **Signature**: `def list_grants(x_amz_target: XAmzTargetListGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGrantsErrorBody]`
- **Error**: `ListGrantsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListGrantsOrStr` | `amazon_kms/models/enums/x_amz_target_list_grants.py` |
| `ListGrantsErrorBody` | `amazon_kms/errors/list_grants_error.py` |

### client.grant.retire_grant

- **Route**: `POST /#RetireGrant`
- **Auth**: `sigv4`
- **Signature**: `def retire_grant(x_amz_target: XAmzTargetRetireGrantOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RetireGrantErrorBody]`
- **Error**: `RetireGrantErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRetireGrantOrStr` | `amazon_kms/models/enums/x_amz_target_retire_grant.py` |
| `RetireGrantErrorBody` | `amazon_kms/errors/retire_grant_error.py` |

### client.grant.revoke_grant

- **Route**: `POST /#RevokeGrant`
- **Auth**: `sigv4`
- **Signature**: `def revoke_grant(x_amz_target: XAmzTargetRevokeGrantOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RevokeGrantErrorBody]`
- **Error**: `RevokeGrantErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRevokeGrantOrStr` | `amazon_kms/models/enums/x_amz_target_revoke_grant.py` |
| `RevokeGrantErrorBody` | `amazon_kms/errors/revoke_grant_error.py` |

