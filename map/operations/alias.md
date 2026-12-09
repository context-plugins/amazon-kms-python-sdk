<!-- Generated file — do not edit; regenerated with the SDK. -->

# Alias — operations

Accessor: `client.alias` · Source: `amazon_kms/apis/alias.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.alias.create_alias

- **Route**: `POST /#CreateAlias`
- **Auth**: `sigv4`
- **Signature**: `def create_alias(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAliasErrorBody]`
- **Error**: `CreateAliasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_kms/models/enums/x_amz_target.py` |
| `CreateAliasErrorBody` | `amazon_kms/errors/create_alias_error.py` |

### client.alias.delete_alias

- **Route**: `POST /#DeleteAlias`
- **Auth**: `sigv4`
- **Signature**: `def delete_alias(x_amz_target: XAmzTargetDeleteAliasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAliasErrorBody]`
- **Error**: `DeleteAliasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAliasOrStr` | `amazon_kms/models/enums/x_amz_target_delete_alias.py` |
| `DeleteAliasErrorBody` | `amazon_kms/errors/delete_alias_error.py` |

### client.alias.update_alias

- **Route**: `POST /#UpdateAlias`
- **Auth**: `sigv4`
- **Signature**: `def update_alias(x_amz_target: XAmzTargetUpdateAliasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAliasErrorBody]`
- **Error**: `UpdateAliasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateAliasOrStr` | `amazon_kms/models/enums/x_amz_target_update_alias.py` |
| `UpdateAliasErrorBody` | `amazon_kms/errors/update_alias_error.py` |

