<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomKeyStore — operations

Accessor: `client.custom_key_store` · Source: `amazon_kms/apis/custom_key_store.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.custom_key_store.connect_custom_key_store

- **Route**: `POST /#ConnectCustomKeyStore`
- **Auth**: `sigv4`
- **Signature**: `def connect_custom_key_store(x_amz_target: XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConnectCustomKeyStoreErrorBody]`
- **Error**: `ConnectCustomKeyStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr` | `amazon_kms/models/enums/x_amz_target_aws_key_management_service_custom_key_store_api.py` |
| `ConnectCustomKeyStoreErrorBody` | `amazon_kms/errors/connect_custom_key_store_error.py` |

### client.custom_key_store.create_custom_key_store

- **Route**: `POST /#CreateCustomKeyStore`
- **Auth**: `sigv4`
- **Signature**: `def create_custom_key_store(x_amz_target: XAmzTargetCreateCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCustomKeyStoreErrorBody]`
- **Error**: `CreateCustomKeyStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateCustomKeyStoreOrStr` | `amazon_kms/models/enums/x_amz_target_create_custom_key_store.py` |
| `CreateCustomKeyStoreErrorBody` | `amazon_kms/errors/create_custom_key_store_error.py` |

### client.custom_key_store.delete_custom_key_store

- **Route**: `POST /#DeleteCustomKeyStore`
- **Auth**: `sigv4`
- **Signature**: `def delete_custom_key_store(x_amz_target: XAmzTargetDeleteCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCustomKeyStoreErrorBody]`
- **Error**: `DeleteCustomKeyStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteCustomKeyStoreOrStr` | `amazon_kms/models/enums/x_amz_target_delete_custom_key_store.py` |
| `DeleteCustomKeyStoreErrorBody` | `amazon_kms/errors/delete_custom_key_store_error.py` |

### client.custom_key_store.describe_custom_key_stores

- **Route**: `POST /#DescribeCustomKeyStores`
- **Auth**: `sigv4`
- **Signature**: `def describe_custom_key_stores(x_amz_target: XAmzTargetDescribeCustomKeyStoresOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCustomKeyStoresErrorBody]`
- **Error**: `DescribeCustomKeyStoresErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeCustomKeyStoresOrStr` | `amazon_kms/models/enums/x_amz_target_describe_custom_key_stores.py` |
| `DescribeCustomKeyStoresErrorBody` | `amazon_kms/errors/describe_custom_key_stores_error.py` |

### client.custom_key_store.disconnect_custom_key_store

- **Route**: `POST /#DisconnectCustomKeyStore`
- **Auth**: `sigv4`
- **Signature**: `def disconnect_custom_key_store(x_amz_target: XAmzTargetDisconnectCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisconnectCustomKeyStoreErrorBody]`
- **Error**: `DisconnectCustomKeyStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisconnectCustomKeyStoreOrStr` | `amazon_kms/models/enums/x_amz_target_disconnect_custom_key_store.py` |
| `DisconnectCustomKeyStoreErrorBody` | `amazon_kms/errors/disconnect_custom_key_store_error.py` |

### client.custom_key_store.update_custom_key_store

- **Route**: `POST /#UpdateCustomKeyStore`
- **Auth**: `sigv4`
- **Signature**: `def update_custom_key_store(x_amz_target: XAmzTargetUpdateCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateCustomKeyStoreErrorBody]`
- **Error**: `UpdateCustomKeyStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateCustomKeyStoreOrStr` | `amazon_kms/models/enums/x_amz_target_update_custom_key_store.py` |
| `UpdateCustomKeyStoreErrorBody` | `amazon_kms/errors/update_custom_key_store_error.py` |

