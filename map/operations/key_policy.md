<!-- Generated file — do not edit; regenerated with the SDK. -->

# KeyPolicy — operations

Accessor: `client.key_policy` · Source: `amazon_kms/apis/key_policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.key_policy.get_key_policy

- **Route**: `POST /#GetKeyPolicy`
- **Auth**: `sigv4`
- **Signature**: `def get_key_policy(x_amz_target: XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetKeyPolicyErrorBody]`
- **Error**: `GetKeyPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr` | `amazon_kms/models/enums/x_amz_target_aws_key_management_service_key_policy_api.py` |
| `GetKeyPolicyErrorBody` | `amazon_kms/errors/get_key_policy_error.py` |

### client.key_policy.list_key_policies

- **Route**: `POST /#ListKeyPolicies`
- **Auth**: `sigv4`
- **Signature**: `def list_key_policies(x_amz_target: XAmzTargetListKeyPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListKeyPoliciesErrorBody]`
- **Error**: `ListKeyPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListKeyPoliciesOrStr` | `amazon_kms/models/enums/x_amz_target_list_key_policies.py` |
| `ListKeyPoliciesErrorBody` | `amazon_kms/errors/list_key_policies_error.py` |

### client.key_policy.put_key_policy

- **Route**: `POST /#PutKeyPolicy`
- **Auth**: `sigv4`
- **Signature**: `def put_key_policy(x_amz_target: XAmzTargetPutKeyPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutKeyPolicyErrorBody]`
- **Error**: `PutKeyPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutKeyPolicyOrStr` | `amazon_kms/models/enums/x_amz_target_put_key_policy.py` |
| `PutKeyPolicyErrorBody` | `amazon_kms/errors/put_key_policy_error.py` |

