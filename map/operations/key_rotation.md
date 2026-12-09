<!-- Generated file — do not edit; regenerated with the SDK. -->

# KeyRotation — operations

Accessor: `client.key_rotation` · Source: `amazon_kms/apis/key_rotation.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.key_rotation.disable_key_rotation

- **Route**: `POST /#DisableKeyRotation`
- **Auth**: `sigv4`
- **Signature**: `def disable_key_rotation(x_amz_target: XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableKeyRotationErrorBody]`
- **Error**: `DisableKeyRotationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr` | `amazon_kms/models/enums/x_amz_target_aws_key_management_service_key_rotation_api.py` |
| `DisableKeyRotationErrorBody` | `amazon_kms/errors/disable_key_rotation_error.py` |

### client.key_rotation.enable_key_rotation

- **Route**: `POST /#EnableKeyRotation`
- **Auth**: `sigv4`
- **Signature**: `def enable_key_rotation(x_amz_target: XAmzTargetEnableKeyRotationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableKeyRotationErrorBody]`
- **Error**: `EnableKeyRotationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableKeyRotationOrStr` | `amazon_kms/models/enums/x_amz_target_enable_key_rotation.py` |
| `EnableKeyRotationErrorBody` | `amazon_kms/errors/enable_key_rotation_error.py` |

### client.key_rotation.list_key_rotations

- **Route**: `POST /#ListKeyRotations`
- **Auth**: `sigv4`
- **Signature**: `def list_key_rotations(x_amz_target: XAmzTargetListKeyRotationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListKeyRotationsErrorBody]`
- **Error**: `ListKeyRotationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListKeyRotationsOrStr` | `amazon_kms/models/enums/x_amz_target_list_key_rotations.py` |
| `ListKeyRotationsErrorBody` | `amazon_kms/errors/list_key_rotations_error.py` |

