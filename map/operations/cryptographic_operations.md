<!-- Generated file — do not edit; regenerated with the SDK. -->

# CryptographicOperations — operations

Accessor: `client.cryptographic_operations` · Source: `amazon_kms/apis/cryptographic_operations.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cryptographic_operations.decapsulate

- **Route**: `POST /#Decapsulate`
- **Auth**: `sigv4`
- **Signature**: `def decapsulate(x_amz_target: XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DecapsulateErrorBody]`
- **Error**: `DecapsulateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr` | `amazon_kms/models/enums/x_amz_target_aws_key_management_service_cryptographic_operations_api.py` |
| `DecapsulateErrorBody` | `amazon_kms/errors/decapsulate_error.py` |

### client.cryptographic_operations.decrypt

- **Route**: `POST /#Decrypt`
- **Auth**: `sigv4`
- **Signature**: `def decrypt(x_amz_target: XAmzTargetDecryptOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DecryptErrorBody]`
- **Error**: `DecryptErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDecryptOrStr` | `amazon_kms/models/enums/x_amz_target_decrypt.py` |
| `DecryptErrorBody` | `amazon_kms/errors/decrypt_error.py` |

### client.cryptographic_operations.derive_shared_secret

- **Route**: `POST /#DeriveSharedSecret`
- **Auth**: `sigv4`
- **Signature**: `def derive_shared_secret(x_amz_target: XAmzTargetDeriveSharedSecretOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeriveSharedSecretErrorBody]`
- **Error**: `DeriveSharedSecretErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeriveSharedSecretOrStr` | `amazon_kms/models/enums/x_amz_target_derive_shared_secret.py` |
| `DeriveSharedSecretErrorBody` | `amazon_kms/errors/derive_shared_secret_error.py` |

### client.cryptographic_operations.encapsulate

- **Route**: `POST /#Encapsulate`
- **Auth**: `sigv4`
- **Signature**: `def encapsulate(x_amz_target: XAmzTargetEncapsulateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EncapsulateErrorBody]`
- **Error**: `EncapsulateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEncapsulateOrStr` | `amazon_kms/models/enums/x_amz_target_encapsulate.py` |
| `EncapsulateErrorBody` | `amazon_kms/errors/encapsulate_error.py` |

### client.cryptographic_operations.encrypt

- **Route**: `POST /#Encrypt`
- **Auth**: `sigv4`
- **Signature**: `def encrypt(x_amz_target: XAmzTargetEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EncryptErrorBody]`
- **Error**: `EncryptErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEncryptOrStr` | `amazon_kms/models/enums/x_amz_target_encrypt.py` |
| `EncryptErrorBody` | `amazon_kms/errors/encrypt_error.py` |

### client.cryptographic_operations.generate_data_key

- **Route**: `POST /#GenerateDataKey`
- **Auth**: `sigv4`
- **Signature**: `def generate_data_key(x_amz_target: XAmzTargetGenerateDataKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GenerateDataKeyErrorBody]`
- **Error**: `GenerateDataKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGenerateDataKeyOrStr` | `amazon_kms/models/enums/x_amz_target_generate_data_key.py` |
| `GenerateDataKeyErrorBody` | `amazon_kms/errors/generate_data_key_error.py` |

### client.cryptographic_operations.re_encrypt

- **Route**: `POST /#ReEncrypt`
- **Auth**: `sigv4`
- **Signature**: `def re_encrypt(x_amz_target: XAmzTargetReEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ReEncryptErrorBody]`
- **Error**: `ReEncryptErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetReEncryptOrStr` | `amazon_kms/models/enums/x_amz_target_re_encrypt.py` |
| `ReEncryptErrorBody` | `amazon_kms/errors/re_encrypt_error.py` |

### client.cryptographic_operations.sign

- **Route**: `POST /#Sign`
- **Auth**: `sigv4`
- **Signature**: `def sign(x_amz_target: XAmzTargetSignOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SignErrorBody]`
- **Error**: `SignErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSignOrStr` | `amazon_kms/models/enums/x_amz_target_sign.py` |
| `SignErrorBody` | `amazon_kms/errors/sign_error.py` |

### client.cryptographic_operations.verify

- **Route**: `POST /#Verify`
- **Auth**: `sigv4`
- **Signature**: `def verify(x_amz_target: XAmzTargetVerifyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, VerifyErrorBody]`
- **Error**: `VerifyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetVerifyOrStr` | `amazon_kms/models/enums/x_amz_target_verify.py` |
| `VerifyErrorBody` | `amazon_kms/errors/verify_error.py` |

### client.cryptographic_operations.verify_mac

- **Route**: `POST /#VerifyMac`
- **Auth**: `sigv4`
- **Signature**: `def verify_mac(x_amz_target: XAmzTargetVerifyMacOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, VerifyMacErrorBody]`
- **Error**: `VerifyMacErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetVerifyMacOrStr` | `amazon_kms/models/enums/x_amz_target_verify_mac.py` |
| `VerifyMacErrorBody` | `amazon_kms/errors/verify_mac_error.py` |

