<!-- Generated file — do not edit; regenerated with the SDK. -->

# Keys — operations

Accessor: `client.keys` · Source: `amazon_kms/apis/keys.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.keys.create_key

- **Route**: `POST /#CreateKey`
- **Auth**: `sigv4`
- **Signature**: `def create_key(x_amz_target: XAmzTargetAwsKeyManagementServiceKeysApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateKeyErrorBody]`
- **Error**: `CreateKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKeyManagementServiceKeysApiOrStr` | `amazon_kms/models/enums/x_amz_target_aws_key_management_service_keys_api.py` |
| `CreateKeyErrorBody` | `amazon_kms/errors/create_key_error.py` |

### client.keys.describe_key

- **Route**: `POST /#DescribeKey`
- **Auth**: `sigv4`
- **Signature**: `def describe_key(x_amz_target: XAmzTargetDescribeKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeKeyErrorBody]`
- **Error**: `DescribeKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeKeyOrStr` | `amazon_kms/models/enums/x_amz_target_describe_key.py` |
| `DescribeKeyErrorBody` | `amazon_kms/errors/describe_key_error.py` |

### client.keys.disable_key

- **Route**: `POST /#DisableKey`
- **Auth**: `sigv4`
- **Signature**: `def disable_key(x_amz_target: XAmzTargetDisableKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableKeyErrorBody]`
- **Error**: `DisableKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableKeyOrStr` | `amazon_kms/models/enums/x_amz_target_disable_key.py` |
| `DisableKeyErrorBody` | `amazon_kms/errors/disable_key_error.py` |

### client.keys.enable_key

- **Route**: `POST /#EnableKey`
- **Auth**: `sigv4`
- **Signature**: `def enable_key(x_amz_target: XAmzTargetEnableKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableKeyErrorBody]`
- **Error**: `EnableKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableKeyOrStr` | `amazon_kms/models/enums/x_amz_target_enable_key.py` |
| `EnableKeyErrorBody` | `amazon_kms/errors/enable_key_error.py` |

### client.keys.list_keys

- **Route**: `POST /#ListKeys`
- **Auth**: `sigv4`
- **Signature**: `def list_keys(x_amz_target: XAmzTargetListKeysOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListKeysErrorBody]`
- **Error**: `ListKeysErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListKeysOrStr` | `amazon_kms/models/enums/x_amz_target_list_keys.py` |
| `ListKeysErrorBody` | `amazon_kms/errors/list_keys_error.py` |

### client.keys.replicate_key

- **Route**: `POST /#ReplicateKey`
- **Auth**: `sigv4`
- **Signature**: `def replicate_key(x_amz_target: XAmzTargetReplicateKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ReplicateKeyErrorBody]`
- **Error**: `ReplicateKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetReplicateKeyOrStr` | `amazon_kms/models/enums/x_amz_target_replicate_key.py` |
| `ReplicateKeyErrorBody` | `amazon_kms/errors/replicate_key_error.py` |

### client.keys.rotate_key_on_demand

- **Route**: `POST /#RotateKeyOnDemand`
- **Auth**: `sigv4`
- **Signature**: `def rotate_key_on_demand(x_amz_target: XAmzTargetRotateKeyOnDemandOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RotateKeyOnDemandErrorBody]`
- **Error**: `RotateKeyOnDemandErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRotateKeyOnDemandOrStr` | `amazon_kms/models/enums/x_amz_target_rotate_key_on_demand.py` |
| `RotateKeyOnDemandErrorBody` | `amazon_kms/errors/rotate_key_on_demand_error.py` |

### client.keys.schedule_key_deletion

- **Route**: `POST /#ScheduleKeyDeletion`
- **Auth**: `sigv4`
- **Signature**: `def schedule_key_deletion(x_amz_target: XAmzTargetScheduleKeyDeletionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ScheduleKeyDeletionErrorBody]`
- **Error**: `ScheduleKeyDeletionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetScheduleKeyDeletionOrStr` | `amazon_kms/models/enums/x_amz_target_schedule_key_deletion.py` |
| `ScheduleKeyDeletionErrorBody` | `amazon_kms/errors/schedule_key_deletion_error.py` |

