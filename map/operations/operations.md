<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_kms/apis/operations.py` · 30 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.cancel_key_deletion

- **Route**: `POST /#CancelKeyDeletion`
- **Auth**: `sigv4`
- **Signature**: `def cancel_key_deletion(x_amz_target: XAmzTargetCancelKeyDeletionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelKeyDeletionErrorBody]`
- **Error**: `CancelKeyDeletionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCancelKeyDeletionOrStr` | `amazon_kms/models/enums/x_amz_target_cancel_key_deletion.py` |
| `CancelKeyDeletionErrorBody` | `amazon_kms/errors/cancel_key_deletion_error.py` |

### client.operations.decapsulate2

- **Route**: `POST /#Decapsulate`
- **Auth**: `sigv4`
- **Signature**: `def decapsulate2(x_amz_target: XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, Decapsulate2ErrorBody]`
- **Error**: `Decapsulate2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr` | `amazon_kms/models/enums/x_amz_target_aws_key_management_service_cryptographic_operations_api.py` |
| `Decapsulate2ErrorBody` | `amazon_kms/errors/decapsulate2_error.py` |

### client.operations.decrypt2

- **Route**: `POST /#Decrypt`
- **Auth**: `sigv4`
- **Signature**: `def decrypt2(x_amz_target: XAmzTargetDecryptOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, Decrypt2ErrorBody]`
- **Error**: `Decrypt2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDecryptOrStr` | `amazon_kms/models/enums/x_amz_target_decrypt.py` |
| `Decrypt2ErrorBody` | `amazon_kms/errors/decrypt2_error.py` |

### client.operations.delete_imported_key_material

- **Route**: `POST /#DeleteImportedKeyMaterial`
- **Auth**: `sigv4`
- **Signature**: `def delete_imported_key_material(x_amz_target: XAmzTargetDeleteImportedKeyMaterialOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteImportedKeyMaterialErrorBody]`
- **Error**: `DeleteImportedKeyMaterialErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteImportedKeyMaterialOrStr` | `amazon_kms/models/enums/x_amz_target_delete_imported_key_material.py` |
| `DeleteImportedKeyMaterialErrorBody` | `amazon_kms/errors/delete_imported_key_material_error.py` |

### client.operations.derive_shared_secret2

- **Route**: `POST /#DeriveSharedSecret`
- **Auth**: `sigv4`
- **Signature**: `def derive_shared_secret2(x_amz_target: XAmzTargetDeriveSharedSecretOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeriveSharedSecret2ErrorBody]`
- **Error**: `DeriveSharedSecret2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeriveSharedSecretOrStr` | `amazon_kms/models/enums/x_amz_target_derive_shared_secret.py` |
| `DeriveSharedSecret2ErrorBody` | `amazon_kms/errors/derive_shared_secret2_error.py` |

### client.operations.encapsulate2

- **Route**: `POST /#Encapsulate`
- **Auth**: `sigv4`
- **Signature**: `def encapsulate2(x_amz_target: XAmzTargetEncapsulateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, Encapsulate2ErrorBody]`
- **Error**: `Encapsulate2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEncapsulateOrStr` | `amazon_kms/models/enums/x_amz_target_encapsulate.py` |
| `Encapsulate2ErrorBody` | `amazon_kms/errors/encapsulate2_error.py` |

### client.operations.encrypt2

- **Route**: `POST /#Encrypt`
- **Auth**: `sigv4`
- **Signature**: `def encrypt2(x_amz_target: XAmzTargetEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, Encrypt2ErrorBody]`
- **Error**: `Encrypt2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEncryptOrStr` | `amazon_kms/models/enums/x_amz_target_encrypt.py` |
| `Encrypt2ErrorBody` | `amazon_kms/errors/encrypt2_error.py` |

### client.operations.generate_data_key2

- **Route**: `POST /#GenerateDataKey`
- **Auth**: `sigv4`
- **Signature**: `def generate_data_key2(x_amz_target: XAmzTargetGenerateDataKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GenerateDataKey2ErrorBody]`
- **Error**: `GenerateDataKey2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGenerateDataKeyOrStr` | `amazon_kms/models/enums/x_amz_target_generate_data_key.py` |
| `GenerateDataKey2ErrorBody` | `amazon_kms/errors/generate_data_key2_error.py` |

### client.operations.generate_data_key_pair

- **Route**: `POST /#GenerateDataKeyPair`
- **Auth**: `sigv4`
- **Signature**: `def generate_data_key_pair(x_amz_target: XAmzTargetGenerateDataKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GenerateDataKeyPairErrorBody]`
- **Error**: `GenerateDataKeyPairErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGenerateDataKeyPairOrStr` | `amazon_kms/models/enums/x_amz_target_generate_data_key_pair.py` |
| `GenerateDataKeyPairErrorBody` | `amazon_kms/errors/generate_data_key_pair_error.py` |

### client.operations.generate_data_key_pair_without_plaintext

- **Route**: `POST /#GenerateDataKeyPairWithoutPlaintext`
- **Auth**: `sigv4`
- **Signature**: `def generate_data_key_pair_without_plaintext(x_amz_target: XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GenerateDataKeyPairWithoutPlaintextErrorBody]`
- **Error**: `GenerateDataKeyPairWithoutPlaintextErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr` | `amazon_kms/models/enums/x_amz_target_generate_data_key_pair_without_plaintext.py` |
| `GenerateDataKeyPairWithoutPlaintextErrorBody` | `amazon_kms/errors/generate_data_key_pair_without_plaintext_error.py` |

### client.operations.generate_data_key_without_plaintext

- **Route**: `POST /#GenerateDataKeyWithoutPlaintext`
- **Auth**: `sigv4`
- **Signature**: `def generate_data_key_without_plaintext(x_amz_target: XAmzTargetGenerateDataKeyWithoutPlaintextOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GenerateDataKeyWithoutPlaintextErrorBody]`
- **Error**: `GenerateDataKeyWithoutPlaintextErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGenerateDataKeyWithoutPlaintextOrStr` | `amazon_kms/models/enums/x_amz_target_generate_data_key_without_plaintext.py` |
| `GenerateDataKeyWithoutPlaintextErrorBody` | `amazon_kms/errors/generate_data_key_without_plaintext_error.py` |

### client.operations.generate_mac

- **Route**: `POST /#GenerateMac`
- **Auth**: `sigv4`
- **Signature**: `def generate_mac(x_amz_target: XAmzTargetGenerateMacOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GenerateMacErrorBody]`
- **Error**: `GenerateMacErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGenerateMacOrStr` | `amazon_kms/models/enums/x_amz_target_generate_mac.py` |
| `GenerateMacErrorBody` | `amazon_kms/errors/generate_mac_error.py` |

### client.operations.generate_random

- **Route**: `POST /#GenerateRandom`
- **Auth**: `sigv4`
- **Signature**: `def generate_random(x_amz_target: XAmzTargetGenerateRandomOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GenerateRandomErrorBody]`
- **Error**: `GenerateRandomErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGenerateRandomOrStr` | `amazon_kms/models/enums/x_amz_target_generate_random.py` |
| `GenerateRandomErrorBody` | `amazon_kms/errors/generate_random_error.py` |

### client.operations.get_key_last_usage

- **Route**: `POST /#GetKeyLastUsage`
- **Auth**: `sigv4`
- **Signature**: `def get_key_last_usage(x_amz_target: XAmzTargetGetKeyLastUsageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetKeyLastUsageErrorBody]`
- **Error**: `GetKeyLastUsageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetKeyLastUsageOrStr` | `amazon_kms/models/enums/x_amz_target_get_key_last_usage.py` |
| `GetKeyLastUsageErrorBody` | `amazon_kms/errors/get_key_last_usage_error.py` |

### client.operations.get_key_rotation_status

- **Route**: `POST /#GetKeyRotationStatus`
- **Auth**: `sigv4`
- **Signature**: `def get_key_rotation_status(x_amz_target: XAmzTargetGetKeyRotationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetKeyRotationStatusErrorBody]`
- **Error**: `GetKeyRotationStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetKeyRotationStatusOrStr` | `amazon_kms/models/enums/x_amz_target_get_key_rotation_status.py` |
| `GetKeyRotationStatusErrorBody` | `amazon_kms/errors/get_key_rotation_status_error.py` |

### client.operations.get_parameters_for_import

- **Route**: `POST /#GetParametersForImport`
- **Auth**: `sigv4`
- **Signature**: `def get_parameters_for_import(x_amz_target: XAmzTargetGetParametersForImportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetParametersForImportErrorBody]`
- **Error**: `GetParametersForImportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetParametersForImportOrStr` | `amazon_kms/models/enums/x_amz_target_get_parameters_for_import.py` |
| `GetParametersForImportErrorBody` | `amazon_kms/errors/get_parameters_for_import_error.py` |

### client.operations.get_public_key

- **Route**: `POST /#GetPublicKey`
- **Auth**: `sigv4`
- **Signature**: `def get_public_key(x_amz_target: XAmzTargetGetPublicKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPublicKeyErrorBody]`
- **Error**: `GetPublicKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPublicKeyOrStr` | `amazon_kms/models/enums/x_amz_target_get_public_key.py` |
| `GetPublicKeyErrorBody` | `amazon_kms/errors/get_public_key_error.py` |

### client.operations.import_key_material

- **Route**: `POST /#ImportKeyMaterial`
- **Auth**: `sigv4`
- **Signature**: `def import_key_material(x_amz_target: XAmzTargetImportKeyMaterialOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ImportKeyMaterialErrorBody]`
- **Error**: `ImportKeyMaterialErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetImportKeyMaterialOrStr` | `amazon_kms/models/enums/x_amz_target_import_key_material.py` |
| `ImportKeyMaterialErrorBody` | `amazon_kms/errors/import_key_material_error.py` |

### client.operations.list_aliases

- **Route**: `POST /#ListAliases`
- **Auth**: `sigv4`
- **Signature**: `def list_aliases(x_amz_target: XAmzTargetListAliasesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAliasesErrorBody]`
- **Error**: `ListAliasesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAliasesOrStr` | `amazon_kms/models/enums/x_amz_target_list_aliases.py` |
| `ListAliasesErrorBody` | `amazon_kms/errors/list_aliases_error.py` |

### client.operations.list_resource_tags

- **Route**: `POST /#ListResourceTags`
- **Auth**: `sigv4`
- **Signature**: `def list_resource_tags(x_amz_target: XAmzTargetListResourceTagsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListResourceTagsErrorBody]`
- **Error**: `ListResourceTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListResourceTagsOrStr` | `amazon_kms/models/enums/x_amz_target_list_resource_tags.py` |
| `ListResourceTagsErrorBody` | `amazon_kms/errors/list_resource_tags_error.py` |

### client.operations.list_retirable_grants

- **Route**: `POST /#ListRetirableGrants`
- **Auth**: `sigv4`
- **Signature**: `def list_retirable_grants(x_amz_target: XAmzTargetListRetirableGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRetirableGrantsErrorBody]`
- **Error**: `ListRetirableGrantsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRetirableGrantsOrStr` | `amazon_kms/models/enums/x_amz_target_list_retirable_grants.py` |
| `ListRetirableGrantsErrorBody` | `amazon_kms/errors/list_retirable_grants_error.py` |

### client.operations.re_encrypt2

- **Route**: `POST /#ReEncrypt`
- **Auth**: `sigv4`
- **Signature**: `def re_encrypt2(x_amz_target: XAmzTargetReEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ReEncrypt2ErrorBody]`
- **Error**: `ReEncrypt2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetReEncryptOrStr` | `amazon_kms/models/enums/x_amz_target_re_encrypt.py` |
| `ReEncrypt2ErrorBody` | `amazon_kms/errors/re_encrypt2_error.py` |

### client.operations.schedule_key_deletion2

- **Route**: `POST /#ScheduleKeyDeletion`
- **Auth**: `sigv4`
- **Signature**: `def schedule_key_deletion2(x_amz_target: XAmzTargetScheduleKeyDeletionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ScheduleKeyDeletion2ErrorBody]`
- **Error**: `ScheduleKeyDeletion2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetScheduleKeyDeletionOrStr` | `amazon_kms/models/enums/x_amz_target_schedule_key_deletion.py` |
| `ScheduleKeyDeletion2ErrorBody` | `amazon_kms/errors/schedule_key_deletion2_error.py` |

### client.operations.sign2

- **Route**: `POST /#Sign`
- **Auth**: `sigv4`
- **Signature**: `def sign2(x_amz_target: XAmzTargetSignOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, Sign2ErrorBody]`
- **Error**: `Sign2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSignOrStr` | `amazon_kms/models/enums/x_amz_target_sign.py` |
| `Sign2ErrorBody` | `amazon_kms/errors/sign2_error.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_kms/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_kms/errors/tag_resource_error.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_kms/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_kms/errors/untag_resource_error.py` |

### client.operations.update_key_description

- **Route**: `POST /#UpdateKeyDescription`
- **Auth**: `sigv4`
- **Signature**: `def update_key_description(x_amz_target: XAmzTargetUpdateKeyDescriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateKeyDescriptionErrorBody]`
- **Error**: `UpdateKeyDescriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateKeyDescriptionOrStr` | `amazon_kms/models/enums/x_amz_target_update_key_description.py` |
| `UpdateKeyDescriptionErrorBody` | `amazon_kms/errors/update_key_description_error.py` |

### client.operations.update_primary_region

- **Route**: `POST /#UpdatePrimaryRegion`
- **Auth**: `sigv4`
- **Signature**: `def update_primary_region(x_amz_target: XAmzTargetUpdatePrimaryRegionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePrimaryRegionErrorBody]`
- **Error**: `UpdatePrimaryRegionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePrimaryRegionOrStr` | `amazon_kms/models/enums/x_amz_target_update_primary_region.py` |
| `UpdatePrimaryRegionErrorBody` | `amazon_kms/errors/update_primary_region_error.py` |

### client.operations.verify2

- **Route**: `POST /#Verify`
- **Auth**: `sigv4`
- **Signature**: `def verify2(x_amz_target: XAmzTargetVerifyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, Verify2ErrorBody]`
- **Error**: `Verify2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetVerifyOrStr` | `amazon_kms/models/enums/x_amz_target_verify.py` |
| `Verify2ErrorBody` | `amazon_kms/errors/verify2_error.py` |

### client.operations.verify_mac2

- **Route**: `POST /#VerifyMac`
- **Auth**: `sigv4`
- **Signature**: `def verify_mac2(x_amz_target: XAmzTargetVerifyMacOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, VerifyMac2ErrorBody]`
- **Error**: `VerifyMac2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 412, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetVerifyMacOrStr` | `amazon_kms/models/enums/x_amz_target_verify_mac.py` |
| `VerifyMac2ErrorBody` | `amazon_kms/errors/verify_mac2_error.py` |

