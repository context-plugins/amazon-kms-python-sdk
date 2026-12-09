# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonKmsClient](amazon_kms/client.py)

## Alias

> Source: [Alias](amazon_kms/apis/alias.py)

<details>
<summary><code>def create_alias(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a friendly name for a KMS key. Adding, deleting, or updating an alias can allow or deny permission to the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide. You can use an alias to identify a KMS key in the KMS console, in the DescribeKey operation and in cryptographic operations, such as Encrypt and GenerateDataKey. You can also change the KMS key that's associated with the alias (UpdateAlias) or delete the alias (DeleteAlias) at any time. These operations don't affect the underlying KMS key. You can associate the alias with any customer managed key in the same Amazon Web Services Region. Each alias is associated with only one KMS key at a time, but a KMS key can have multiple aliases. A valid KMS key is required. You can't create an alias without a KMS key. The alias must be unique in the account and Region, but you can have aliases with the same name in different Regions. For detailed information about aliases, see Aliases in KMS in the Key Management Service Developer Guide. This operation does not return a response. To get the alias that you created, use the ListAliases operation. The KMS key that you use for this operation must be in

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alias.with_raw_response.create_alias(XAmzTarget.TRENT_SERVICE_CREATE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAliasErrorBody
```

**Async**

```python
result = await async_client.alias.with_raw_response.create_alias(XAmzTarget.TRENT_SERVICE_CREATE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_kms/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [CreateAliasErrorBody](amazon_kms/errors/create_alias_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAliasErrorBody](amazon_kms/errors/create_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_alias(x_amz_target: XAmzTargetDeleteAliasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified alias. Adding, deleting, or updating an alias can allow or deny permission to the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide. Because an alias is not a property of a KMS key, you can delete and change the aliases of a KMS key without affecting the KMS key. Also, aliases do not appear in the response from the DescribeKey operation. To get the aliases of all KMS keys, use the ListAliases operation. Each KMS key can have multiple aliases. To change the alias of a KMS key, use DeleteAlias to delete the current alias and CreateAlias to create a new alias. To associate an existing alias with a different KMS key, call UpdateAlias. Cross-account use: No. You cannot perform this operation on an alias in a different Amazon Web Services account. Required permissions kms:DeleteAlias on the alias (IAM policy). kms:DeleteAlias on the KMS key (key policy). For details, see Controlling access to aliases in the Key Management Service Developer Guide. Related operations: CreateAlias ListAliases UpdateAlias Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alias.with_raw_response.delete_alias(XAmzTargetDeleteAlias.TRENT_SERVICE_DELETE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAliasErrorBody
```

**Async**

```python
result = await async_client.alias.with_raw_response.delete_alias(XAmzTargetDeleteAlias.TRENT_SERVICE_DELETE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAliasOrStr](amazon_kms/models/enums/x_amz_target_delete_alias.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [DeleteAliasErrorBody](amazon_kms/errors/delete_alias_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAliasErrorBody](amazon_kms/errors/delete_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_alias(x_amz_target: XAmzTargetUpdateAliasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates an existing KMS alias with a different KMS key. Each alias is associated with only one KMS key at a time, although a KMS key can have multiple aliases. The alias and the KMS key must be in the same Amazon Web Services account and Region. Adding, deleting, or updating an alias can allow or deny permission to the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide. The current and new KMS key must be the same type (both symmetric or both asymmetric or both HMAC), and they must have the same key usage. This restriction prevents errors in code that uses aliases. If you must assign an alias to a different type of KMS key, use DeleteAlias to delete the old alias and CreateAlias to create a new alias. You cannot use UpdateAlias to change an alias name. To change an alias name, use DeleteAlias to delete the old alias and CreateAlias to create a new alias. Because an alias is not a property of a KMS key, you can create, update, and delete the aliases of a KMS key without affecting the KMS key. Also, aliases do not appear in the response from the DescribeKey operation. To get the aliases of all KMS keys in the account, use the ListAliases operation

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.alias.with_raw_response.update_alias(XAmzTargetUpdateAlias.TRENT_SERVICE_UPDATE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAliasErrorBody
```

**Async**

```python
result = await async_client.alias.with_raw_response.update_alias(XAmzTargetUpdateAlias.TRENT_SERVICE_UPDATE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateAliasOrStr](amazon_kms/models/enums/x_amz_target_update_alias.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [UpdateAliasErrorBody](amazon_kms/errors/update_alias_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAliasErrorBody](amazon_kms/errors/update_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CryptographicOperations

> Source: [CryptographicOperations](amazon_kms/apis/cryptographic_operations.py)

<details>
<summary><code>def decapsulate(x_amz_target: XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DecapsulateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Recovers the shared secret that was encapsulated with the public key of an ML-KEM KMS key. Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in FIPS 203 on the NIST website, is a post-quantum algorithm for establishing a shared secret between two parties. For an example of how two parties establish a shared secret over an insecure channel using ML-KEM, see ML-KEM keys in KMS in the Key Management Service Developer Guide. The Decapsulate operation is not available in China Regions. Decapsulate returns the shared secret as a 32-byte value. You can use it directly as key material, or run it through a key derivation function to derive multiple keys and nonces. Decapsulate returns an InvalidCiphertextException when the length of the SharedSecretCiphertextBlob is inconsistent with the ML-KEM key spec. In all other cases, Decapsulate returns a 32-byte pseudo-random value. This is true even when the SharedSecretCiphertextBlob was created using a different ML-KEM key or altered from its original value. This behavior is a security feature called implicit rejection that helps protect against chosen-ciphertext attacks. Because a response does not indicate that the ciphertext

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cryptographic_operations.with_raw_response.decapsulate(
    XAmzTargetAwsKeyManagementServiceCryptographicOperationsApi.TRENT_SERVICE_DECAPSULATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecapsulateErrorBody
```

**Async**

```python
result = await async_client.cryptographic_operations.with_raw_response.decapsulate(
    XAmzTargetAwsKeyManagementServiceCryptographicOperationsApi.TRENT_SERVICE_DECAPSULATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecapsulateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr](amazon_kms/models/enums/x_amz_target_aws_key_management_service_cryptographic_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [DecapsulateErrorBody](amazon_kms/errors/decapsulate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DecapsulateErrorBody](amazon_kms/errors/decapsulate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def decrypt(x_amz_target: XAmzTargetDecryptOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DecryptErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Decrypts ciphertext that was encrypted by a KMS key using any of the following operations: Encrypt GenerateDataKey GenerateDataKeyPair GenerateDataKeyWithoutPlaintext GenerateDataKeyPairWithoutPlaintext You can use this operation to decrypt ciphertext that was encrypted under a symmetric encryption KMS key or an asymmetric encryption KMS key. When the KMS key is asymmetric, you must specify the KMS key and the encryption algorithm that was used to encrypt the ciphertext. For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service Developer Guide. The Decrypt operation also decrypts ciphertext that was encrypted outside of KMS by the public key in an KMS asymmetric KMS key. However, it cannot decrypt symmetric ciphertext produced by other libraries, such as the Amazon Web Services Encryption SDK or Amazon S3 client-side encryption. These libraries return a ciphertext format that is incompatible with KMS. If the ciphertext was encrypted under a symmetric encryption KMS key, the KeyId parameter is optional. KMS can get this information from metadata that it adds to the symmetric ciphertext blob. This feature adds durability to your implementation b

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cryptographic_operations.with_raw_response.decrypt(XAmzTargetDecrypt.TRENT_SERVICE_DECRYPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecryptErrorBody
```

**Async**

```python
result = await async_client.cryptographic_operations.with_raw_response.decrypt(XAmzTargetDecrypt.TRENT_SERVICE_DECRYPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecryptErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDecryptOrStr](amazon_kms/models/enums/x_amz_target_decrypt.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [DecryptErrorBody](amazon_kms/errors/decrypt_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DecryptErrorBody](amazon_kms/errors/decrypt_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def derive_shared_secret(x_amz_target: XAmzTargetDeriveSharedSecretOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeriveSharedSecretErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Derives a shared secret using a key agreement algorithm. You must use an asymmetric NIST-standard elliptic curve (ECC) or SM2 (China Regions only) KMS key pair with a KeyUsage value of KEY_AGREEMENT to call DeriveSharedSecret. DeriveSharedSecret uses the Elliptic Curve Cryptography Cofactor Diffie-Hellman Primitive (ECDH) to establish a key agreement between two peers by deriving a shared secret from their elliptic curve public-private key pairs. You can use the raw shared secret that DeriveSharedSecret returns to derive a symmetric key that can encrypt and decrypt data that is sent between the two peers, or that can generate and verify HMACs. KMS recommends that you follow NIST recommendations for key derivation when using the raw shared secret to derive a symmetric key. The following workflow demonstrates how to establish key agreement over an insecure communication channel using DeriveSharedSecret. Alice calls CreateKey to create an asymmetric KMS key pair with a KeyUsage value of KEY_AGREEMENT. The asymmetric KMS key must use a NIST-standard elliptic curve (ECC) or SM2 (China Regions only) key spec. Bob creates an elliptic curve key pair. Bob can call CreateKey to create an asy

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cryptographic_operations.with_raw_response.derive_shared_secret(
    XAmzTargetDeriveSharedSecret.TRENT_SERVICE_DERIVE_SHARED_SECRET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeriveSharedSecretErrorBody
```

**Async**

```python
result = await async_client.cryptographic_operations.with_raw_response.derive_shared_secret(
    XAmzTargetDeriveSharedSecret.TRENT_SERVICE_DERIVE_SHARED_SECRET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeriveSharedSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeriveSharedSecretOrStr](amazon_kms/models/enums/x_amz_target_derive_shared_secret.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [DeriveSharedSecretErrorBody](amazon_kms/errors/derive_shared_secret_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeriveSharedSecretErrorBody](amazon_kms/errors/derive_shared_secret_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def encapsulate(x_amz_target: XAmzTargetEncapsulateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EncapsulateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a shared secret and its encapsulated (ciphertext) form using the public key of an ML-KEM KMS key pair. Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in FIPS 203 on the NIST website, is a post-quantum algorithm for establishing a shared secret between two parties. For an example of how two parties establish a shared secret over an insecure channel using ML-KEM, see ML-KEM keys in KMS in the Key Management Service Developer Guide. The Encapsulate operation is not available in China Regions. The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the KeyId parameter. Required permissions: kms:Encapsulate (key policy) Related operations: Decapsulate DeriveSharedSecret CreateKey GetPublicKey DescribeKey Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cryptographic_operations.with_raw_response.encapsulate(XAmzTargetEncapsulate.TRENT_SERVICE_ENCAPSULATE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EncapsulateErrorBody
```

**Async**

```python
result = await async_client.cryptographic_operations.with_raw_response.encapsulate(
    XAmzTargetEncapsulate.TRENT_SERVICE_ENCAPSULATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EncapsulateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEncapsulateOrStr](amazon_kms/models/enums/x_amz_target_encapsulate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [EncapsulateErrorBody](amazon_kms/errors/encapsulate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EncapsulateErrorBody](amazon_kms/errors/encapsulate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def encrypt(x_amz_target: XAmzTargetEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EncryptErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Encrypts plaintext of up to 4,096 bytes using a KMS key. You can use a symmetric or asymmetric KMS key with a KeyUsage of ENCRYPT_DECRYPT. You can use this operation to encrypt small amounts of arbitrary data, such as a personal identifier or database password, or other sensitive information. You don't need to use the Encrypt operation to encrypt a data key. The GenerateDataKey and GenerateDataKeyPair operations return a plaintext data key and an encrypted copy of that data key. If you use a symmetric encryption KMS key, you can use an encryption context to add additional security to your encryption operation. If you specify an EncryptionContext when encrypting data, you must specify the same encryption context (a case-sensitive exact match) when decrypting the data. Otherwise, the request to decrypt fails with an InvalidCiphertextException. For more information, see Encryption Context in the Key Management Service Developer Guide. If you specify an asymmetric KMS key, you must also specify the encryption algorithm. The algorithm must be compatible with the KMS key spec. When you use an asymmetric KMS key to encrypt or reencrypt data, be sure to record the KMS key and encryption al

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cryptographic_operations.with_raw_response.encrypt(XAmzTargetEncrypt.TRENT_SERVICE_ENCRYPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EncryptErrorBody
```

**Async**

```python
result = await async_client.cryptographic_operations.with_raw_response.encrypt(XAmzTargetEncrypt.TRENT_SERVICE_ENCRYPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EncryptErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEncryptOrStr](amazon_kms/models/enums/x_amz_target_encrypt.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [EncryptErrorBody](amazon_kms/errors/encrypt_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EncryptErrorBody](amazon_kms/errors/encrypt_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_data_key(x_amz_target: XAmzTargetGenerateDataKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GenerateDataKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a unique symmetric data key for use outside of KMS. This operation returns a plaintext copy of the data key and a copy that is encrypted under a symmetric encryption KMS key that you specify. The bytes in the plaintext key are random; they are not related to the caller or the KMS key. You can use the plaintext key to encrypt your data outside of KMS and store the encrypted data key with the encrypted data. To generate a data key, specify the symmetric encryption KMS key that will be used to encrypt the data key. You cannot use an asymmetric KMS key to encrypt data keys. To get the type of your KMS key, use the DescribeKey operation. You must also specify the length of the data key. Use either the KeySpec or NumberOfBytes parameters (but not both). For 128-bit and 256-bit data keys, use the KeySpec parameter. To generate a 128-bit SM4 data key (China Regions only), specify a KeySpec value of AES_128 or a NumberOfBytes value of 16. The symmetric encryption key used in China Regions to encrypt your data key is an SM4 encryption key. To get only an encrypted copy of the data key, use GenerateDataKeyWithoutPlaintext. To generate an asymmetric data key pair, use the GenerateDataK

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cryptographic_operations.with_raw_response.generate_data_key(
    XAmzTargetGenerateDataKey.TRENT_SERVICE_GENERATE_DATA_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateDataKeyErrorBody
```

**Async**

```python
result = await async_client.cryptographic_operations.with_raw_response.generate_data_key(
    XAmzTargetGenerateDataKey.TRENT_SERVICE_GENERATE_DATA_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateDataKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGenerateDataKeyOrStr](amazon_kms/models/enums/x_amz_target_generate_data_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [GenerateDataKeyErrorBody](amazon_kms/errors/generate_data_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GenerateDataKeyErrorBody](amazon_kms/errors/generate_data_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def re_encrypt(x_amz_target: XAmzTargetReEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ReEncryptErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Decrypts ciphertext and then reencrypts it entirely within KMS. You can use this operation to change the KMS key under which data is encrypted, such as when you manually rotate a KMS key or change the KMS key that protects a ciphertext. You can also use it to reencrypt ciphertext under the same KMS key, such as to change the encryption context of a ciphertext. The ReEncrypt operation can decrypt ciphertext that was encrypted by using a KMS key in an KMS operation, such as Encrypt or GenerateDataKey. It can also decrypt ciphertext that was encrypted by using the public key of an asymmetric KMS key outside of KMS. However, it cannot decrypt ciphertext produced by other libraries, such as the Amazon Web Services Encryption SDK or Amazon S3 client-side encryption. These libraries return a ciphertext format that is incompatible with KMS. When you use the ReEncrypt operation, you need to provide information for the decrypt operation and the subsequent encrypt operation. If your ciphertext was encrypted under an asymmetric KMS key, you must use the SourceKeyId parameter to identify the KMS key that encrypted the ciphertext. You must also supply the encryption algorithm that was used. This

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cryptographic_operations.with_raw_response.re_encrypt(XAmzTargetReEncrypt.TRENT_SERVICE_RE_ENCRYPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReEncryptErrorBody
```

**Async**

```python
result = await async_client.cryptographic_operations.with_raw_response.re_encrypt(
    XAmzTargetReEncrypt.TRENT_SERVICE_RE_ENCRYPT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReEncryptErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetReEncryptOrStr](amazon_kms/models/enums/x_amz_target_re_encrypt.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ReEncryptErrorBody](amazon_kms/errors/re_encrypt_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ReEncryptErrorBody](amazon_kms/errors/re_encrypt_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def sign(x_amz_target: XAmzTargetSignOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SignErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a digital signature for a message or message digest by using the private key in an asymmetric signing KMS key. To verify the signature, use the Verify operation, or use the public key in the same asymmetric KMS key outside of KMS. For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service Developer Guide. Digital signatures are generated and verified by using asymmetric key pair, such as an RSA, ECC, or ML-DSA pair that is represented by an asymmetric KMS key. The key owner (or an authorized user) uses their private key to sign a message. Anyone with the public key can verify that the message was signed with that particular private key and that the message hasn't changed since it was signed. To use the Sign operation, provide the following information: Use the KeyId parameter to identify an asymmetric KMS key with a KeyUsage value of SIGN_VERIFY. To get the KeyUsage value of a KMS key, use the DescribeKey operation. The caller must have kms:Sign permission on the KMS key. Use the Message parameter to specify the message or message digest to sign. You can submit messages of up to 4096 bytes. To sign a larger message, generate a hash dige

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cryptographic_operations.with_raw_response.sign(XAmzTargetSign.TRENT_SERVICE_SIGN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SignErrorBody
```

**Async**

```python
result = await async_client.cryptographic_operations.with_raw_response.sign(XAmzTargetSign.TRENT_SERVICE_SIGN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SignErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSignOrStr](amazon_kms/models/enums/x_amz_target_sign.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [SignErrorBody](amazon_kms/errors/sign_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SignErrorBody](amazon_kms/errors/sign_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify(x_amz_target: XAmzTargetVerifyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, VerifyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verifies a digital signature that was generated by the Sign operation. Verification confirms that an authorized user signed the message with the specified KMS key and signing algorithm, and the message hasn't changed since it was signed. If the signature is verified, the value of the SignatureValid field in the response is True. If the signature verification fails, the Verify operation fails with an KMSInvalidSignatureException exception. A digital signature is generated by using the private key in an asymmetric KMS key. The signature is verified by using the public key in the same asymmetric KMS key. For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service Developer Guide. To use the Verify operation, specify the same asymmetric KMS key, message, and signing algorithm that were used to produce the signature. The message type does not need to be the same as the one used for signing, but it must indicate whether the value of the Message parameter should be hashed as part of the verification process. You can also verify the digital signature by using the public key of the KMS key outside of KMS. Use the GetPublicKey operation to download the pu

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cryptographic_operations.with_raw_response.verify(XAmzTargetVerify.TRENT_SERVICE_VERIFY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyErrorBody
```

**Async**

```python
result = await async_client.cryptographic_operations.with_raw_response.verify(XAmzTargetVerify.TRENT_SERVICE_VERIFY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetVerifyOrStr](amazon_kms/models/enums/x_amz_target_verify.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [VerifyErrorBody](amazon_kms/errors/verify_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[VerifyErrorBody](amazon_kms/errors/verify_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_mac(x_amz_target: XAmzTargetVerifyMacOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, VerifyMacErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verifies the hash-based message authentication code (HMAC) for a specified message, HMAC KMS key, and MAC algorithm. To verify the HMAC, VerifyMac computes an HMAC using the message, HMAC KMS key, and MAC algorithm that you specify, and compares the computed HMAC to the HMAC that you specify. If the HMACs are identical, the verification succeeds; otherwise, it fails. Verification indicates that the message hasn't changed since the HMAC was calculated, and the specified key was used to generate and verify the HMAC. HMAC KMS keys and the HMAC algorithms that KMS uses conform to industry standards defined in RFC 2104. This operation is part of KMS support for HMAC KMS keys. For details, see HMAC keys in KMS in the Key Management Service Developer Guide. The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the KeyId parameter. Required permissions: kms:VerifyMac (key policy) Related operations: GenerateMac Eventual cons

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cryptographic_operations.with_raw_response.verify_mac(XAmzTargetVerifyMac.TRENT_SERVICE_VERIFY_MAC)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyMacErrorBody
```

**Async**

```python
result = await async_client.cryptographic_operations.with_raw_response.verify_mac(
    XAmzTargetVerifyMac.TRENT_SERVICE_VERIFY_MAC
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyMacErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetVerifyMacOrStr](amazon_kms/models/enums/x_amz_target_verify_mac.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [VerifyMacErrorBody](amazon_kms/errors/verify_mac_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[VerifyMacErrorBody](amazon_kms/errors/verify_mac_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CustomKeyStore

> Source: [CustomKeyStore](amazon_kms/apis/custom_key_store.py)

<details>
<summary><code>def connect_custom_key_store(x_amz_target: XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConnectCustomKeyStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Connects or reconnects a custom key store to its backing key store. For an CloudHSM key store, ConnectCustomKeyStore connects the key store to its associated CloudHSM cluster. For an external key store, ConnectCustomKeyStore connects the key store to the external key store proxy that communicates with your external key manager. The custom key store must be connected before you can create KMS keys in the key store or use the KMS keys it contains. You can disconnect and reconnect a custom key store at any time. The connection process for a custom key store can take an extended amount of time to complete. This operation starts the connection process, but it does not wait for it to complete. When it succeeds, this operation quickly returns an HTTP 200 response and a JSON object with no properties. However, this response does not indicate that the custom key store is connected. To get the connection state of the custom key store, use the DescribeCustomKeyStores operation. This operation is part of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and control of a key store that you own and manage. The ConnectCustomKe

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_key_store.with_raw_response.connect_custom_key_store(
    XAmzTargetAwsKeyManagementServiceCustomKeyStoreApi.TRENT_SERVICE_CONNECT_CUSTOM_KEY_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConnectCustomKeyStoreErrorBody
```

**Async**

```python
result = await async_client.custom_key_store.with_raw_response.connect_custom_key_store(
    XAmzTargetAwsKeyManagementServiceCustomKeyStoreApi.TRENT_SERVICE_CONNECT_CUSTOM_KEY_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConnectCustomKeyStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr](amazon_kms/models/enums/x_amz_target_aws_key_management_service_custom_key_store_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ConnectCustomKeyStoreErrorBody](amazon_kms/errors/connect_custom_key_store_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConnectCustomKeyStoreErrorBody](amazon_kms/errors/connect_custom_key_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_custom_key_store(x_amz_target: XAmzTargetCreateCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCustomKeyStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a custom key store backed by a key store that you own and manage. When you use a KMS key in a custom key store for a cryptographic operation, the cryptographic operation is actually performed in your key store using your keys. KMS supports CloudHSM key stores backed by an CloudHSM cluster and external key stores backed by an external key store proxy and external key manager outside of Amazon Web Services. This operation is part of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and control of a key store that you own and manage. Before you create the custom key store, the required elements must be in place and operational. We recommend that you use the test tools that KMS provides to verify the configuration your external key store proxy. For details about the required elements and verification tests, see Assemble the prerequisites (for CloudHSM key stores) or Assemble the prerequisites (for external key stores) in the Key Management Service Developer Guide. To create a custom key store, use the following parameters. To create an CloudHSM key store, specify the CustomKeyStoreName, CloudHsmClusterId, Ke

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_key_store.with_raw_response.create_custom_key_store(
    XAmzTargetCreateCustomKeyStore.TRENT_SERVICE_CREATE_CUSTOM_KEY_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomKeyStoreErrorBody
```

**Async**

```python
result = await async_client.custom_key_store.with_raw_response.create_custom_key_store(
    XAmzTargetCreateCustomKeyStore.TRENT_SERVICE_CREATE_CUSTOM_KEY_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomKeyStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateCustomKeyStoreOrStr](amazon_kms/models/enums/x_amz_target_create_custom_key_store.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [CreateCustomKeyStoreErrorBody](amazon_kms/errors/create_custom_key_store_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCustomKeyStoreErrorBody](amazon_kms/errors/create_custom_key_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_custom_key_store(x_amz_target: XAmzTargetDeleteCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCustomKeyStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a custom key store. This operation does not affect any backing elements of the custom key store. It does not delete the CloudHSM cluster that is associated with an CloudHSM key store, or affect any users or keys in the cluster. For an external key store, it does not affect the external key store proxy, external key manager, or any external keys. This operation is part of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and control of a key store that you own and manage. The custom key store that you delete cannot contain any KMS keys. Before deleting the key store, verify that you will never need to use any of the KMS keys in the key store for any cryptographic operations. Then, use ScheduleKeyDeletion to delete the KMS keys from the key store. After the required waiting period expires and all KMS keys are deleted from the custom key store, use DisconnectCustomKeyStore to disconnect the key store from KMS. Then, you can delete the custom key store. For keys in an CloudHSM key store, the ScheduleKeyDeletion operation makes a best effort to delete the key material from the associated cluster. However, you

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_key_store.with_raw_response.delete_custom_key_store(
    XAmzTargetDeleteCustomKeyStore.TRENT_SERVICE_DELETE_CUSTOM_KEY_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCustomKeyStoreErrorBody
```

**Async**

```python
result = await async_client.custom_key_store.with_raw_response.delete_custom_key_store(
    XAmzTargetDeleteCustomKeyStore.TRENT_SERVICE_DELETE_CUSTOM_KEY_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCustomKeyStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteCustomKeyStoreOrStr](amazon_kms/models/enums/x_amz_target_delete_custom_key_store.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [DeleteCustomKeyStoreErrorBody](amazon_kms/errors/delete_custom_key_store_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCustomKeyStoreErrorBody](amazon_kms/errors/delete_custom_key_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_custom_key_stores(x_amz_target: XAmzTargetDescribeCustomKeyStoresOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCustomKeyStoresErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about custom key stores in the account and Region. This operation is part of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and control of a key store that you own and manage. By default, this operation returns information about all custom key stores in the account and Region. To get only information about a particular custom key store, use either the CustomKeyStoreName or CustomKeyStoreId parameter (but not both). To determine whether the custom key store is connected to its CloudHSM cluster or external key store proxy, use the ConnectionState element in the response. If an attempt to connect the custom key store failed, the ConnectionState value is FAILED and the ConnectionErrorCode element in the response indicates the cause of the failure. For help interpreting the ConnectionErrorCode, see CustomKeyStoresListEntry. Custom key stores have a DISCONNECTED connection state if the key store has never been connected or you used the DisconnectCustomKeyStore operation to disconnect it. Otherwise, the connection state is CONNECTED. If your custom key store connection state is CONNECTED but you are

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_key_store.with_raw_response.describe_custom_key_stores(
    XAmzTargetDescribeCustomKeyStores.TRENT_SERVICE_DESCRIBE_CUSTOM_KEY_STORES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCustomKeyStoresErrorBody
```

**Async**

```python
result = await async_client.custom_key_store.with_raw_response.describe_custom_key_stores(
    XAmzTargetDescribeCustomKeyStores.TRENT_SERVICE_DESCRIBE_CUSTOM_KEY_STORES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCustomKeyStoresErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeCustomKeyStoresOrStr](amazon_kms/models/enums/x_amz_target_describe_custom_key_stores.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [DescribeCustomKeyStoresErrorBody](amazon_kms/errors/describe_custom_key_stores_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCustomKeyStoresErrorBody](amazon_kms/errors/describe_custom_key_stores_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disconnect_custom_key_store(x_amz_target: XAmzTargetDisconnectCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisconnectCustomKeyStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disconnects the custom key store from its backing key store. This operation disconnects an CloudHSM key store from its associated CloudHSM cluster or disconnects an external key store from the external key store proxy that communicates with your external key manager. This operation is part of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and control of a key store that you own and manage. While a custom key store is disconnected, you can manage the custom key store and its KMS keys, but you cannot create or use its KMS keys. You can reconnect the custom key store at any time. While a custom key store is disconnected, all attempts to create KMS keys in the custom key store or to use existing KMS keys in cryptographic operations will fail. This action can prevent users from storing and accessing sensitive data. When you disconnect a custom key store, its ConnectionState changes to Disconnected. To find the connection state of a custom key store, use the DescribeCustomKeyStores operation. To reconnect a custom key store, use the ConnectCustomKeyStore operation. If the operation succeeds, it returns a JSON objec

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_key_store.with_raw_response.disconnect_custom_key_store(
    XAmzTargetDisconnectCustomKeyStore.TRENT_SERVICE_DISCONNECT_CUSTOM_KEY_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisconnectCustomKeyStoreErrorBody
```

**Async**

```python
result = await async_client.custom_key_store.with_raw_response.disconnect_custom_key_store(
    XAmzTargetDisconnectCustomKeyStore.TRENT_SERVICE_DISCONNECT_CUSTOM_KEY_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisconnectCustomKeyStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisconnectCustomKeyStoreOrStr](amazon_kms/models/enums/x_amz_target_disconnect_custom_key_store.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [DisconnectCustomKeyStoreErrorBody](amazon_kms/errors/disconnect_custom_key_store_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisconnectCustomKeyStoreErrorBody](amazon_kms/errors/disconnect_custom_key_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_custom_key_store(x_amz_target: XAmzTargetUpdateCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateCustomKeyStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the properties of a custom key store. You can use this operation to change the properties of an CloudHSM key store or an external key store. Use the required CustomKeyStoreId parameter to identify the custom key store. Use the remaining optional parameters to change its properties. This operation does not return any property values. To verify the updated property values, use the DescribeCustomKeyStores operation. This operation is part of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and control of a key store that you own and manage. When updating the properties of an external key store, verify that the updated settings connect your key store, via the external key store proxy, to the same external key manager as the previous settings, or to a backup or snapshot of the external key manager with the same cryptographic keys. If the updated connection settings fail, you can fix them and retry, although an extended delay might disrupt Amazon Web Services services. However, if KMS permanently loses its access to cryptographic keys, ciphertext encrypted under those keys is unrecoverable. For external key s

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_key_store.with_raw_response.update_custom_key_store(
    XAmzTargetUpdateCustomKeyStore.TRENT_SERVICE_UPDATE_CUSTOM_KEY_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCustomKeyStoreErrorBody
```

**Async**

```python
result = await async_client.custom_key_store.with_raw_response.update_custom_key_store(
    XAmzTargetUpdateCustomKeyStore.TRENT_SERVICE_UPDATE_CUSTOM_KEY_STORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCustomKeyStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateCustomKeyStoreOrStr](amazon_kms/models/enums/x_amz_target_update_custom_key_store.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [UpdateCustomKeyStoreErrorBody](amazon_kms/errors/update_custom_key_store_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateCustomKeyStoreErrorBody](amazon_kms/errors/update_custom_key_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Grant

> Source: [Grant](amazon_kms/apis/grant.py)

<details>
<summary><code>def create_grant(x_amz_target: XAmzTargetAwsKeyManagementServiceGrantApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a grant to a KMS key. A grant is a policy instrument that allows Amazon Web Services principals to use KMS keys in cryptographic operations. It also can allow them to view a KMS key (DescribeKey) and create and manage grants. When authorizing access to a KMS key, grants are considered along with key policies and IAM policies. Grants are often used for temporary permissions because you can create one, use its permissions, and delete it without changing your key policies or IAM policies. You can create a grant for an Amazon Web Services principal (IAM user, IAM role, or Amazon Web Services account) by specifying the GranteePrincipal parameter. You can also create a grant for an Amazon Web Services service principal by specifying the GranteeServicePrincipal parameter. For detailed information about grants, including grant terminology, see Grants in KMS in the Key Management Service Developer Guide . For examples of creating grants in several programming languages, see Use CreateGrant with an Amazon Web Services SDK or CLI. The CreateGrant operation returns a GrantToken and a GrantId. When you create, retire, or revoke a grant, there might be a brief delay, usually less than five

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.grant.with_raw_response.create_grant(
    XAmzTargetAwsKeyManagementServiceGrantApi.TRENT_SERVICE_CREATE_GRANT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGrantErrorBody
```

**Async**

```python
result = await async_client.grant.with_raw_response.create_grant(
    XAmzTargetAwsKeyManagementServiceGrantApi.TRENT_SERVICE_CREATE_GRANT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKeyManagementServiceGrantApiOrStr](amazon_kms/models/enums/x_amz_target_aws_key_management_service_grant_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [CreateGrantErrorBody](amazon_kms/errors/create_grant_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGrantErrorBody](amazon_kms/errors/create_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_grants(x_amz_target: XAmzTargetListGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListGrantsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of all grants for the specified KMS key. You must specify the KMS key in all requests. You can filter the grant list by grant ID, grantee principal, or grantee service principal. For detailed information about grants, including grant terminology, see Grants in KMS in the Key Management Service Developer Guide . For examples of creating grants in several programming languages, see Use CreateGrant with an Amazon Web Services SDK or CLI. When a grant is created with the GranteePrincipal field, the ListGrants response usually contains the user or role designated as the grantee principal in the grant. However, if the grantee principal is an Amazon Web Services service, the GranteePrincipal field contains an Amazon Web Services service principal, which might correspond to several different grantee principals, such as an IAM user, IAM role, or Amazon Web Services account. When a grant is created with the GranteeServicePrincipal field, the ListGrants response always includes a GranteeServicePrincipal that indicates the grantee is actually an Amazon Web Services service principal. Cross-account use: Yes. To perform this operation on a KMS key in a different Amazon Web Services a

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.grant.with_raw_response.list_grants(XAmzTargetListGrants.TRENT_SERVICE_LIST_GRANTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGrantsErrorBody
```

**Async**

```python
result = await async_client.grant.with_raw_response.list_grants(XAmzTargetListGrants.TRENT_SERVICE_LIST_GRANTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGrantsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListGrantsOrStr](amazon_kms/models/enums/x_amz_target_list_grants.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ListGrantsErrorBody](amazon_kms/errors/list_grants_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListGrantsErrorBody](amazon_kms/errors/list_grants_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retire_grant(x_amz_target: XAmzTargetRetireGrantOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RetireGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a grant. Typically, you retire a grant when you no longer need its permissions. To identify the grant to retire, use a grant token, or both the grant ID and a key identifier (key ID or key ARN) of the KMS key. The CreateGrant operation returns both values. This operation can be called by the retiring principal for a grant, by the grantee principal if the grant allows the RetireGrant operation, and by the Amazon Web Services account in which the grant is created. It can also be called by principals to whom permission for retiring a grant is delegated. For detailed information about grants, including grant terminology, see Grants in KMS in the Key Management Service Developer Guide . For examples of creating grants in several programming languages, see Use CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: Yes. You can retire a grant on a KMS key in a different Amazon Web Services account. Required permissions: Permission to retire a grant is determined primarily by the grant. For details, see Retiring and revoking grants in the Key Management Service Developer Guide. Related operations: CreateGrant ListGrants ListRetirableGrants RevokeGrant Eventual consi

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.grant.with_raw_response.retire_grant(XAmzTargetRetireGrant.TRENT_SERVICE_RETIRE_GRANT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetireGrantErrorBody
```

**Async**

```python
result = await async_client.grant.with_raw_response.retire_grant(XAmzTargetRetireGrant.TRENT_SERVICE_RETIRE_GRANT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetireGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRetireGrantOrStr](amazon_kms/models/enums/x_amz_target_retire_grant.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [RetireGrantErrorBody](amazon_kms/errors/retire_grant_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RetireGrantErrorBody](amazon_kms/errors/retire_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def revoke_grant(x_amz_target: XAmzTargetRevokeGrantOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RevokeGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified grant. You revoke a grant to terminate the permissions that the grant allows. For more information, see Retiring and revoking grants in the Key Management Service Developer Guide . When you create, retire, or revoke a grant, there might be a brief delay, usually less than five minutes, until the grant is available throughout KMS. This state is known as eventual consistency. For details, see Eventual consistency in the Key Management Service Developer Guide . For detailed information about grants, including grant terminology, see Grants in KMS in the Key Management Service Developer Guide . For examples of creating grants in several programming languages, see Use CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: Yes. To perform this operation on a KMS key in a different Amazon Web Services account, specify the key ARN in the value of the KeyId parameter. Required permissions: kms:RevokeGrant (key policy). Related operations: CreateGrant ListGrants ListRetirableGrants RetireGrant Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.grant.with_raw_response.revoke_grant(XAmzTargetRevokeGrant.TRENT_SERVICE_REVOKE_GRANT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeGrantErrorBody
```

**Async**

```python
result = await async_client.grant.with_raw_response.revoke_grant(XAmzTargetRevokeGrant.TRENT_SERVICE_REVOKE_GRANT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRevokeGrantOrStr](amazon_kms/models/enums/x_amz_target_revoke_grant.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [RevokeGrantErrorBody](amazon_kms/errors/revoke_grant_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RevokeGrantErrorBody](amazon_kms/errors/revoke_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## KeyPolicy

> Source: [KeyPolicy](amazon_kms/apis/key_policy.py)

<details>
<summary><code>def get_key_policy(x_amz_target: XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetKeyPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a key policy attached to the specified KMS key. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions: kms:GetKeyPolicy (key policy) Related operations: PutKeyPolicy Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.key_policy.with_raw_response.get_key_policy(
    XAmzTargetAwsKeyManagementServiceKeyPolicyApi.TRENT_SERVICE_GET_KEY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKeyPolicyErrorBody
```

**Async**

```python
result = await async_client.key_policy.with_raw_response.get_key_policy(
    XAmzTargetAwsKeyManagementServiceKeyPolicyApi.TRENT_SERVICE_GET_KEY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKeyPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr](amazon_kms/models/enums/x_amz_target_aws_key_management_service_key_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [GetKeyPolicyErrorBody](amazon_kms/errors/get_key_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetKeyPolicyErrorBody](amazon_kms/errors/get_key_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_key_policies(x_amz_target: XAmzTargetListKeyPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListKeyPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the names of the key policies that are attached to a KMS key. This operation is designed to get policy names that you can use in a GetKeyPolicy operation. However, the only valid policy name is default. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions: kms:ListKeyPolicies (key policy) Related operations: GetKeyPolicy PutKeyPolicy Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.key_policy.with_raw_response.list_key_policies(
    XAmzTargetListKeyPolicies.TRENT_SERVICE_LIST_KEY_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListKeyPoliciesErrorBody
```

**Async**

```python
result = await async_client.key_policy.with_raw_response.list_key_policies(
    XAmzTargetListKeyPolicies.TRENT_SERVICE_LIST_KEY_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListKeyPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListKeyPoliciesOrStr](amazon_kms/models/enums/x_amz_target_list_key_policies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ListKeyPoliciesErrorBody](amazon_kms/errors/list_key_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListKeyPoliciesErrorBody](amazon_kms/errors/list_key_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_key_policy(x_amz_target: XAmzTargetPutKeyPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutKeyPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches a key policy to the specified KMS key. For more information about key policies, see Key Policies in the Key Management Service Developer Guide. For help writing and formatting a JSON policy document, see the IAM JSON Policy Reference in the Identity and Access Management User Guide . For examples of adding a key policy in multiple programming languages, see Use PutKeyPolicy with an Amazon Web Services SDK or CLI in the Key Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions: kms:PutKeyPolicy (key policy) Related operations: GetKeyPolicy Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.key_policy.with_raw_response.put_key_policy(XAmzTargetPutKeyPolicy.TRENT_SERVICE_PUT_KEY_POLICY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutKeyPolicyErrorBody
```

**Async**

```python
result = await async_client.key_policy.with_raw_response.put_key_policy(
    XAmzTargetPutKeyPolicy.TRENT_SERVICE_PUT_KEY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutKeyPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutKeyPolicyOrStr](amazon_kms/models/enums/x_amz_target_put_key_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [PutKeyPolicyErrorBody](amazon_kms/errors/put_key_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutKeyPolicyErrorBody](amazon_kms/errors/put_key_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## KeyRotation

> Source: [KeyRotation](amazon_kms/apis/key_rotation.py)

<details>
<summary><code>def disable_key_rotation(x_amz_target: XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableKeyRotationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables automatic rotation of the key material of the specified symmetric encryption KMS key. Automatic key rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic rotation of asymmetric KMS keys, HMAC KMS keys, KMS keys with imported key material, or KMS keys in a custom key store. To enable or disable automatic rotation of a set of related multi-Region keys, set the property on the primary key. You can enable (EnableKeyRotation) and disable automatic rotation of the key material in customer managed KMS keys. Key material rotation of Amazon Web Services managed KMS keys is not configurable. KMS always rotates the key material for every year. Rotation of Amazon Web Services owned KMS keys varies. In May 2022, KMS changed the rotation schedule for Amazon Web Services managed keys from every three years to every year. For details, see EnableKeyRotation. The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions:

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.key_rotation.with_raw_response.disable_key_rotation(
    XAmzTargetAwsKeyManagementServiceKeyRotationApi.TRENT_SERVICE_DISABLE_KEY_ROTATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableKeyRotationErrorBody
```

**Async**

```python
result = await async_client.key_rotation.with_raw_response.disable_key_rotation(
    XAmzTargetAwsKeyManagementServiceKeyRotationApi.TRENT_SERVICE_DISABLE_KEY_ROTATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableKeyRotationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr](amazon_kms/models/enums/x_amz_target_aws_key_management_service_key_rotation_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [DisableKeyRotationErrorBody](amazon_kms/errors/disable_key_rotation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableKeyRotationErrorBody](amazon_kms/errors/disable_key_rotation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_key_rotation(x_amz_target: XAmzTargetEnableKeyRotationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableKeyRotationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables automatic rotation of the key material of the specified symmetric encryption KMS key. By default, when you enable automatic rotation of a customer managed KMS key, KMS rotates the key material of the KMS key one year (approximately 365 days) from the enable date and every year thereafter. You can use the optional RotationPeriodInDays parameter to specify a custom rotation period when you enable key rotation, or you can use RotationPeriodInDays to modify the rotation period of a key that you previously enabled automatic key rotation on. You can monitor rotation of the key material for your KMS keys in CloudTrail and Amazon CloudWatch. To disable rotation of the key material in a customer managed KMS key, use the DisableKeyRotation operation. You can use the GetKeyRotationStatus operation to identify any in progress rotations. You can use the ListKeyRotations operation to view the details of completed rotations. Automatic key rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic rotation of asymmetric KMS keys, HMAC KMS keys, KMS keys with imported key material, or KMS keys in a custom key store. To enable or disable automatic rotation of a

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.key_rotation.with_raw_response.enable_key_rotation(
    XAmzTargetEnableKeyRotation.TRENT_SERVICE_ENABLE_KEY_ROTATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableKeyRotationErrorBody
```

**Async**

```python
result = await async_client.key_rotation.with_raw_response.enable_key_rotation(
    XAmzTargetEnableKeyRotation.TRENT_SERVICE_ENABLE_KEY_ROTATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableKeyRotationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableKeyRotationOrStr](amazon_kms/models/enums/x_amz_target_enable_key_rotation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [EnableKeyRotationErrorBody](amazon_kms/errors/enable_key_rotation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableKeyRotationErrorBody](amazon_kms/errors/enable_key_rotation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_key_rotations(x_amz_target: XAmzTargetListKeyRotationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListKeyRotationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the key materials associated with the specified KMS key. You can use the optional IncludeKeyMaterial parameter to control which key materials are included in the response. You must specify the KMS key in all requests. You can refine the key rotations list by limiting the number of rotations returned. For detailed information about automatic and on-demand key rotations, see Rotate KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions: kms:ListKeyRotations (key policy) Related operations: EnableKeyRotation DeleteImportedKeyMaterial DisableKeyRotation GetKeyRotationStatus ImportKeyMaterial RotateKeyOnDemand Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.key_rotation.with_raw_response.list_key_rotations(
    XAmzTargetListKeyRotations.TRENT_SERVICE_LIST_KEY_ROTATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListKeyRotationsErrorBody
```

**Async**

```python
result = await async_client.key_rotation.with_raw_response.list_key_rotations(
    XAmzTargetListKeyRotations.TRENT_SERVICE_LIST_KEY_ROTATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListKeyRotationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListKeyRotationsOrStr](amazon_kms/models/enums/x_amz_target_list_key_rotations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ListKeyRotationsErrorBody](amazon_kms/errors/list_key_rotations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListKeyRotationsErrorBody](amazon_kms/errors/list_key_rotations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Keys

> Source: [Keys](amazon_kms/apis/keys.py)

<details>
<summary><code>def create_key(x_amz_target: XAmzTargetAwsKeyManagementServiceKeysApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a unique customer managed KMS key in your Amazon Web Services account and Region. You can use a KMS key in cryptographic operations, such as encryption and signing. Some Amazon Web Services services let you use KMS keys that you create and manage to protect your service resources. A KMS key is a logical representation of a cryptographic key. In addition to the key material used in cryptographic operations, a KMS key includes metadata, such as the key ID, key policy, creation date, description, and key state. Use the parameters of CreateKey to specify the type of KMS key, the source of its key material, its key policy, description, tags, and other properties. KMS has replaced the term customer master key (CMK) with Key Management Service key and KMS key. The concept has not changed. To prevent breaking changes, KMS is keeping some variations of this term. To create different types of KMS keys, use the following guidance: Symmetric encryption KMS key By default, CreateKey creates a symmetric encryption KMS key with key material that KMS generates. This is the basic and most widely used type of KMS key, and provides the best performance. To create a symmetric encryption KMS ke

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keys.with_raw_response.create_key(XAmzTargetAwsKeyManagementServiceKeysApi.TRENT_SERVICE_CREATE_KEY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateKeyErrorBody
```

**Async**

```python
result = await async_client.keys.with_raw_response.create_key(
    XAmzTargetAwsKeyManagementServiceKeysApi.TRENT_SERVICE_CREATE_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKeyManagementServiceKeysApiOrStr](amazon_kms/models/enums/x_amz_target_aws_key_management_service_keys_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [CreateKeyErrorBody](amazon_kms/errors/create_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateKeyErrorBody](amazon_kms/errors/create_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_key(x_amz_target: XAmzTargetDescribeKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides detailed information about a KMS key. You can run DescribeKey on a customer managed key or an Amazon Web Services managed key. This detailed information includes the key ARN, creation date (and deletion date, if applicable), the key state, and the origin and expiration date (if any) of the key material. It includes fields, like KeySpec, that help you distinguish different types of KMS keys. It also displays the key usage (encryption, signing, or generating and verifying MACs) and the algorithms that the KMS key supports. For multi-Region keys, DescribeKey displays the primary key and all related replica keys. For KMS keys in CloudHSM key stores, it includes information about the key store, such as the key store ID and the CloudHSM cluster ID. For KMS keys in external key stores, it includes the custom key store ID and the ID of the external key. DescribeKey does not return the following information: Aliases associated with the KMS key. To get this information, use ListAliases. Whether automatic key rotation is enabled on the KMS key. To get this information, use GetKeyRotationStatus. Also, some key states prevent a KMS key from being automatically rotated. For details, see

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keys.with_raw_response.describe_key(XAmzTargetDescribeKey.TRENT_SERVICE_DESCRIBE_KEY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeKeyErrorBody
```

**Async**

```python
result = await async_client.keys.with_raw_response.describe_key(XAmzTargetDescribeKey.TRENT_SERVICE_DESCRIBE_KEY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeKeyOrStr](amazon_kms/models/enums/x_amz_target_describe_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [DescribeKeyErrorBody](amazon_kms/errors/describe_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeKeyErrorBody](amazon_kms/errors/describe_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_key(x_amz_target: XAmzTargetDisableKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the state of a KMS key to disabled. This change temporarily prevents use of the KMS key for cryptographic operations. The KMS key that you use for this operation must be in a compatible key state. For more information about how key state affects the use of a KMS key, see Key states of KMS keys in the Key Management Service Developer Guide . Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions: kms:DisableKey (key policy) Related operations: EnableKey Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keys.with_raw_response.disable_key(XAmzTargetDisableKey.TRENT_SERVICE_DISABLE_KEY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableKeyErrorBody
```

**Async**

```python
result = await async_client.keys.with_raw_response.disable_key(XAmzTargetDisableKey.TRENT_SERVICE_DISABLE_KEY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableKeyOrStr](amazon_kms/models/enums/x_amz_target_disable_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [DisableKeyErrorBody](amazon_kms/errors/disable_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableKeyErrorBody](amazon_kms/errors/disable_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_key(x_amz_target: XAmzTargetEnableKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the key state of a KMS key to enabled. This allows you to use the KMS key for cryptographic operations. The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions: kms:EnableKey (key policy) Related operations: DisableKey Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keys.with_raw_response.enable_key(XAmzTargetEnableKey.TRENT_SERVICE_ENABLE_KEY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableKeyErrorBody
```

**Async**

```python
result = await async_client.keys.with_raw_response.enable_key(XAmzTargetEnableKey.TRENT_SERVICE_ENABLE_KEY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableKeyOrStr](amazon_kms/models/enums/x_amz_target_enable_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [EnableKeyErrorBody](amazon_kms/errors/enable_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableKeyErrorBody](amazon_kms/errors/enable_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_keys(x_amz_target: XAmzTargetListKeysOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of all KMS keys in the caller's Amazon Web Services account and Region. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions: kms:ListKeys (IAM policy) Related operations: CreateKey DescribeKey ListAliases ListResourceTags Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keys.with_raw_response.list_keys(XAmzTargetListKeys.TRENT_SERVICE_LIST_KEYS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListKeysErrorBody
```

**Async**

```python
result = await async_client.keys.with_raw_response.list_keys(XAmzTargetListKeys.TRENT_SERVICE_LIST_KEYS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListKeysOrStr](amazon_kms/models/enums/x_amz_target_list_keys.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ListKeysErrorBody](amazon_kms/errors/list_keys_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListKeysErrorBody](amazon_kms/errors/list_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def replicate_key(x_amz_target: XAmzTargetReplicateKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ReplicateKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replicates a multi-Region key into the specified Region. This operation creates a multi-Region replica key based on a multi-Region primary key in a different Region of the same Amazon Web Services partition. You can create multiple replicas of a primary key, but each must be in a different Region. To create a multi-Region primary key, use the CreateKey operation. This operation supports multi-Region keys, an KMS feature that lets you create multiple interoperable KMS keys in different Amazon Web Services Regions. Because these KMS keys have the same key ID, key material, and other metadata, you can use them interchangeably to encrypt data in one Amazon Web Services Region and decrypt it in a different Amazon Web Services Region without re-encrypting the data or making a cross-Region call. For more information about multi-Region keys, see Multi-Region keys in KMS in the Key Management Service Developer Guide. A replica key is a fully-functional KMS key that can be used independently of its primary and peer replica keys. A primary key and its replica keys share properties that make them interoperable. They have the same key ID and key material. They also have the same key spec, key u

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keys.with_raw_response.replicate_key(XAmzTargetReplicateKey.TRENT_SERVICE_REPLICATE_KEY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReplicateKeyErrorBody
```

**Async**

```python
result = await async_client.keys.with_raw_response.replicate_key(XAmzTargetReplicateKey.TRENT_SERVICE_REPLICATE_KEY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReplicateKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetReplicateKeyOrStr](amazon_kms/models/enums/x_amz_target_replicate_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ReplicateKeyErrorBody](amazon_kms/errors/replicate_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ReplicateKeyErrorBody](amazon_kms/errors/replicate_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def rotate_key_on_demand(x_amz_target: XAmzTargetRotateKeyOnDemandOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RotateKeyOnDemandErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Immediately initiates rotation of the key material of the specified symmetric encryption KMS key. You can perform on-demand rotation of the key material in customer managed KMS keys, regardless of whether or not automatic key rotation is enabled. On-demand rotations do not change existing automatic rotation schedules. For example, consider a KMS key that has automatic key rotation enabled with a rotation period of 730 days. If the key is scheduled to automatically rotate on April 14, 2024, and you perform an on-demand rotation on April 10, 2024, the key will automatically rotate, as scheduled, on April 14, 2024 and every 730 days thereafter. You can perform on-demand key rotation a maximum of 25 times per KMS key. You can use the KMS console to view the number of remaining on-demand rotations available for a KMS key. You can use GetKeyRotationStatus to identify any in progress on-demand rotations. You can use ListKeyRotations to identify the date that completed on-demand rotations were performed. You can monitor rotation of the key material for your KMS keys in CloudTrail and Amazon CloudWatch. On-demand key rotation is supported only on symmetric encryption KMS keys. You cannot pe

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keys.with_raw_response.rotate_key_on_demand(
    XAmzTargetRotateKeyOnDemand.TRENT_SERVICE_ROTATE_KEY_ON_DEMAND
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RotateKeyOnDemandErrorBody
```

**Async**

```python
result = await async_client.keys.with_raw_response.rotate_key_on_demand(
    XAmzTargetRotateKeyOnDemand.TRENT_SERVICE_ROTATE_KEY_ON_DEMAND
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RotateKeyOnDemandErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRotateKeyOnDemandOrStr](amazon_kms/models/enums/x_amz_target_rotate_key_on_demand.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [RotateKeyOnDemandErrorBody](amazon_kms/errors/rotate_key_on_demand_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RotateKeyOnDemandErrorBody](amazon_kms/errors/rotate_key_on_demand_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def schedule_key_deletion(x_amz_target: XAmzTargetScheduleKeyDeletionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ScheduleKeyDeletionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Schedules the deletion of a KMS key. By default, KMS applies a waiting period of 30 days, but you can specify a waiting period of 7-30 days. When this operation is successful, the key state of the KMS key changes to PendingDeletion and the key can't be used in any cryptographic operations. It remains in this state for the duration of the waiting period. Before the waiting period ends, you can use CancelKeyDeletion to cancel the deletion of the KMS key. After the waiting period ends, KMS deletes the KMS key, its key material, and all KMS data associated with it, including all aliases that refer to it. Deleting a KMS key is a destructive and potentially dangerous operation. When a KMS key is deleted, all data that was encrypted under the KMS key is unrecoverable. (The only exception is a multi-Region replica key, or an asymmetric or HMAC KMS key with imported key material.) To prevent the use of a KMS key without deleting it, use DisableKey. You can schedule the deletion of a multi-Region primary key and its replica keys at any time. However, KMS will not delete a multi-Region primary key with existing replica keys. If you schedule the deletion of a primary key with replicas, its key

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keys.with_raw_response.schedule_key_deletion(
    XAmzTargetScheduleKeyDeletion.TRENT_SERVICE_SCHEDULE_KEY_DELETION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScheduleKeyDeletionErrorBody
```

**Async**

```python
result = await async_client.keys.with_raw_response.schedule_key_deletion(
    XAmzTargetScheduleKeyDeletion.TRENT_SERVICE_SCHEDULE_KEY_DELETION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScheduleKeyDeletionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetScheduleKeyDeletionOrStr](amazon_kms/models/enums/x_amz_target_schedule_key_deletion.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ScheduleKeyDeletionErrorBody](amazon_kms/errors/schedule_key_deletion_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ScheduleKeyDeletionErrorBody](amazon_kms/errors/schedule_key_deletion_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_kms/apis/operations.py)

<details>
<summary><code>def cancel_key_deletion(x_amz_target: XAmzTargetCancelKeyDeletionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelKeyDeletionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels the deletion of a KMS key. When this operation succeeds, the key state of the KMS key is Disabled. To enable the KMS key, use EnableKey. For more information about scheduling and canceling deletion of a KMS key, see Deleting KMS keys in the Key Management Service Developer Guide. The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions: kms:CancelKeyDeletion (key policy) Related operations: ScheduleKeyDeletion Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.cancel_key_deletion(
    XAmzTargetCancelKeyDeletion.TRENT_SERVICE_CANCEL_KEY_DELETION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelKeyDeletionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.cancel_key_deletion(
    XAmzTargetCancelKeyDeletion.TRENT_SERVICE_CANCEL_KEY_DELETION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelKeyDeletionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCancelKeyDeletionOrStr](amazon_kms/models/enums/x_amz_target_cancel_key_deletion.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [CancelKeyDeletionErrorBody](amazon_kms/errors/cancel_key_deletion_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelKeyDeletionErrorBody](amazon_kms/errors/cancel_key_deletion_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def decapsulate2(x_amz_target: XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, Decapsulate2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Recovers the shared secret that was encapsulated with the public key of an ML-KEM KMS key. Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in FIPS 203 on the NIST website, is a post-quantum algorithm for establishing a shared secret between two parties. For an example of how two parties establish a shared secret over an insecure channel using ML-KEM, see ML-KEM keys in KMS in the Key Management Service Developer Guide. The Decapsulate operation is not available in China Regions. Decapsulate returns the shared secret as a 32-byte value. You can use it directly as key material, or run it through a key derivation function to derive multiple keys and nonces. Decapsulate returns an InvalidCiphertextException when the length of the SharedSecretCiphertextBlob is inconsistent with the ML-KEM key spec. In all other cases, Decapsulate returns a 32-byte pseudo-random value. This is true even when the SharedSecretCiphertextBlob was created using a different ML-KEM key or altered from its original value. This behavior is a security feature called implicit rejection that helps protect against chosen-ciphertext attacks. Because a response does not indicate that the ciphertext

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.decapsulate2(
    XAmzTargetAwsKeyManagementServiceCryptographicOperationsApi.TRENT_SERVICE_DECAPSULATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Decapsulate2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.decapsulate2(
    XAmzTargetAwsKeyManagementServiceCryptographicOperationsApi.TRENT_SERVICE_DECAPSULATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Decapsulate2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr](amazon_kms/models/enums/x_amz_target_aws_key_management_service_cryptographic_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [Decapsulate2ErrorBody](amazon_kms/errors/decapsulate2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[Decapsulate2ErrorBody](amazon_kms/errors/decapsulate2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def decrypt2(x_amz_target: XAmzTargetDecryptOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, Decrypt2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Decrypts ciphertext that was encrypted by a KMS key using any of the following operations: Encrypt GenerateDataKey GenerateDataKeyPair GenerateDataKeyWithoutPlaintext GenerateDataKeyPairWithoutPlaintext You can use this operation to decrypt ciphertext that was encrypted under a symmetric encryption KMS key or an asymmetric encryption KMS key. When the KMS key is asymmetric, you must specify the KMS key and the encryption algorithm that was used to encrypt the ciphertext. For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service Developer Guide. The Decrypt operation also decrypts ciphertext that was encrypted outside of KMS by the public key in an KMS asymmetric KMS key. However, it cannot decrypt symmetric ciphertext produced by other libraries, such as the Amazon Web Services Encryption SDK or Amazon S3 client-side encryption. These libraries return a ciphertext format that is incompatible with KMS. If the ciphertext was encrypted under a symmetric encryption KMS key, the KeyId parameter is optional. KMS can get this information from metadata that it adds to the symmetric ciphertext blob. This feature adds durability to your implementation b

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.decrypt2(XAmzTargetDecrypt.TRENT_SERVICE_DECRYPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Decrypt2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.decrypt2(XAmzTargetDecrypt.TRENT_SERVICE_DECRYPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Decrypt2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDecryptOrStr](amazon_kms/models/enums/x_amz_target_decrypt.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [Decrypt2ErrorBody](amazon_kms/errors/decrypt2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[Decrypt2ErrorBody](amazon_kms/errors/decrypt2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_imported_key_material(x_amz_target: XAmzTargetDeleteImportedKeyMaterialOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteImportedKeyMaterialErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes key material that was previously imported. This operation makes the specified KMS key temporarily unusable. To restore the usability of the KMS key, reimport the same key material. For more information about importing key material into KMS, see Importing Key Material in the Key Management Service Developer Guide. When the specified KMS key is in the PendingDeletion state, this operation does not change the KMS key's state. Otherwise, it changes the KMS key's state to PendingImport. Considerations for multi-Region symmetric encryption keys When you delete the key material of a primary Region key that is in PENDING_ROTATION or PENDING_MULTI_REGION_IMPORT_AND_ROTATIONstate, you'll also be deleting the key materials for the replica Region keys. If you delete any key material of a replica Region key, the primary Region key and other replica Region keys remain unchanged. The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions: kms:DeleteIm

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_imported_key_material(
    XAmzTargetDeleteImportedKeyMaterial.TRENT_SERVICE_DELETE_IMPORTED_KEY_MATERIAL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteImportedKeyMaterialErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_imported_key_material(
    XAmzTargetDeleteImportedKeyMaterial.TRENT_SERVICE_DELETE_IMPORTED_KEY_MATERIAL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteImportedKeyMaterialErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteImportedKeyMaterialOrStr](amazon_kms/models/enums/x_amz_target_delete_imported_key_material.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [DeleteImportedKeyMaterialErrorBody](amazon_kms/errors/delete_imported_key_material_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteImportedKeyMaterialErrorBody](amazon_kms/errors/delete_imported_key_material_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def derive_shared_secret2(x_amz_target: XAmzTargetDeriveSharedSecretOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeriveSharedSecret2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Derives a shared secret using a key agreement algorithm. You must use an asymmetric NIST-standard elliptic curve (ECC) or SM2 (China Regions only) KMS key pair with a KeyUsage value of KEY_AGREEMENT to call DeriveSharedSecret. DeriveSharedSecret uses the Elliptic Curve Cryptography Cofactor Diffie-Hellman Primitive (ECDH) to establish a key agreement between two peers by deriving a shared secret from their elliptic curve public-private key pairs. You can use the raw shared secret that DeriveSharedSecret returns to derive a symmetric key that can encrypt and decrypt data that is sent between the two peers, or that can generate and verify HMACs. KMS recommends that you follow NIST recommendations for key derivation when using the raw shared secret to derive a symmetric key. The following workflow demonstrates how to establish key agreement over an insecure communication channel using DeriveSharedSecret. Alice calls CreateKey to create an asymmetric KMS key pair with a KeyUsage value of KEY_AGREEMENT. The asymmetric KMS key must use a NIST-standard elliptic curve (ECC) or SM2 (China Regions only) key spec. Bob creates an elliptic curve key pair. Bob can call CreateKey to create an asy

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.derive_shared_secret2(
    XAmzTargetDeriveSharedSecret.TRENT_SERVICE_DERIVE_SHARED_SECRET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeriveSharedSecret2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.derive_shared_secret2(
    XAmzTargetDeriveSharedSecret.TRENT_SERVICE_DERIVE_SHARED_SECRET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeriveSharedSecret2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeriveSharedSecretOrStr](amazon_kms/models/enums/x_amz_target_derive_shared_secret.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [DeriveSharedSecret2ErrorBody](amazon_kms/errors/derive_shared_secret2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeriveSharedSecret2ErrorBody](amazon_kms/errors/derive_shared_secret2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def encapsulate2(x_amz_target: XAmzTargetEncapsulateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, Encapsulate2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a shared secret and its encapsulated (ciphertext) form using the public key of an ML-KEM KMS key pair. Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in FIPS 203 on the NIST website, is a post-quantum algorithm for establishing a shared secret between two parties. For an example of how two parties establish a shared secret over an insecure channel using ML-KEM, see ML-KEM keys in KMS in the Key Management Service Developer Guide. The Encapsulate operation is not available in China Regions. The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the KeyId parameter. Required permissions: kms:Encapsulate (key policy) Related operations: Decapsulate DeriveSharedSecret CreateKey GetPublicKey DescribeKey Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.encapsulate2(XAmzTargetEncapsulate.TRENT_SERVICE_ENCAPSULATE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Encapsulate2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.encapsulate2(XAmzTargetEncapsulate.TRENT_SERVICE_ENCAPSULATE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Encapsulate2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEncapsulateOrStr](amazon_kms/models/enums/x_amz_target_encapsulate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [Encapsulate2ErrorBody](amazon_kms/errors/encapsulate2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[Encapsulate2ErrorBody](amazon_kms/errors/encapsulate2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def encrypt2(x_amz_target: XAmzTargetEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, Encrypt2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Encrypts plaintext of up to 4,096 bytes using a KMS key. You can use a symmetric or asymmetric KMS key with a KeyUsage of ENCRYPT_DECRYPT. You can use this operation to encrypt small amounts of arbitrary data, such as a personal identifier or database password, or other sensitive information. You don't need to use the Encrypt operation to encrypt a data key. The GenerateDataKey and GenerateDataKeyPair operations return a plaintext data key and an encrypted copy of that data key. If you use a symmetric encryption KMS key, you can use an encryption context to add additional security to your encryption operation. If you specify an EncryptionContext when encrypting data, you must specify the same encryption context (a case-sensitive exact match) when decrypting the data. Otherwise, the request to decrypt fails with an InvalidCiphertextException. For more information, see Encryption Context in the Key Management Service Developer Guide. If you specify an asymmetric KMS key, you must also specify the encryption algorithm. The algorithm must be compatible with the KMS key spec. When you use an asymmetric KMS key to encrypt or reencrypt data, be sure to record the KMS key and encryption al

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.encrypt2(XAmzTargetEncrypt.TRENT_SERVICE_ENCRYPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Encrypt2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.encrypt2(XAmzTargetEncrypt.TRENT_SERVICE_ENCRYPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Encrypt2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEncryptOrStr](amazon_kms/models/enums/x_amz_target_encrypt.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [Encrypt2ErrorBody](amazon_kms/errors/encrypt2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[Encrypt2ErrorBody](amazon_kms/errors/encrypt2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_data_key2(x_amz_target: XAmzTargetGenerateDataKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GenerateDataKey2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a unique symmetric data key for use outside of KMS. This operation returns a plaintext copy of the data key and a copy that is encrypted under a symmetric encryption KMS key that you specify. The bytes in the plaintext key are random; they are not related to the caller or the KMS key. You can use the plaintext key to encrypt your data outside of KMS and store the encrypted data key with the encrypted data. To generate a data key, specify the symmetric encryption KMS key that will be used to encrypt the data key. You cannot use an asymmetric KMS key to encrypt data keys. To get the type of your KMS key, use the DescribeKey operation. You must also specify the length of the data key. Use either the KeySpec or NumberOfBytes parameters (but not both). For 128-bit and 256-bit data keys, use the KeySpec parameter. To generate a 128-bit SM4 data key (China Regions only), specify a KeySpec value of AES_128 or a NumberOfBytes value of 16. The symmetric encryption key used in China Regions to encrypt your data key is an SM4 encryption key. To get only an encrypted copy of the data key, use GenerateDataKeyWithoutPlaintext. To generate an asymmetric data key pair, use the GenerateDataK

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.generate_data_key2(
    XAmzTargetGenerateDataKey.TRENT_SERVICE_GENERATE_DATA_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateDataKey2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.generate_data_key2(
    XAmzTargetGenerateDataKey.TRENT_SERVICE_GENERATE_DATA_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateDataKey2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGenerateDataKeyOrStr](amazon_kms/models/enums/x_amz_target_generate_data_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [GenerateDataKey2ErrorBody](amazon_kms/errors/generate_data_key2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GenerateDataKey2ErrorBody](amazon_kms/errors/generate_data_key2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_data_key_pair(x_amz_target: XAmzTargetGenerateDataKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GenerateDataKeyPairErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a unique asymmetric data key pair for use outside of KMS. This operation returns a plaintext public key, a plaintext private key, and a copy of the private key that is encrypted under the symmetric encryption KMS key you specify. You can use the data key pair to perform asymmetric cryptography and implement digital signatures outside of KMS. The bytes in the keys are random; they are not related to the caller or to the KMS key that is used to encrypt the private key. You can use the public key that GenerateDataKeyPair returns to encrypt data or verify a signature outside of KMS. Then, store the encrypted private key with the data. When you are ready to decrypt data or sign a message, you can use the Decrypt operation to decrypt the encrypted private key. To generate a data key pair, you must specify a symmetric encryption KMS key to encrypt the private key in a data key pair. You cannot use an asymmetric KMS key or a KMS key in a custom key store. To get the type and origin of your KMS key, use the DescribeKey operation. Use the KeyPairSpec parameter to choose an RSA or Elliptic Curve (ECC) data key pair. In China Regions, you can also choose an SM2 data key pair. KMS recom

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.generate_data_key_pair(
    XAmzTargetGenerateDataKeyPair.TRENT_SERVICE_GENERATE_DATA_KEY_PAIR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateDataKeyPairErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.generate_data_key_pair(
    XAmzTargetGenerateDataKeyPair.TRENT_SERVICE_GENERATE_DATA_KEY_PAIR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateDataKeyPairErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGenerateDataKeyPairOrStr](amazon_kms/models/enums/x_amz_target_generate_data_key_pair.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [GenerateDataKeyPairErrorBody](amazon_kms/errors/generate_data_key_pair_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GenerateDataKeyPairErrorBody](amazon_kms/errors/generate_data_key_pair_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_data_key_pair_without_plaintext(x_amz_target: XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GenerateDataKeyPairWithoutPlaintextErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a unique asymmetric data key pair for use outside of KMS. This operation returns a plaintext public key and a copy of the private key that is encrypted under the symmetric encryption KMS key you specify. Unlike GenerateDataKeyPair, this operation does not return a plaintext private key. The bytes in the keys are random; they are not related to the caller or to the KMS key that is used to encrypt the private key. You can use the public key that GenerateDataKeyPairWithoutPlaintext returns to encrypt data or verify a signature outside of KMS. Then, store the encrypted private key with the data. When you are ready to decrypt data or sign a message, you can use the Decrypt operation to decrypt the encrypted private key. To generate a data key pair, you must specify a symmetric encryption KMS key to encrypt the private key in a data key pair. You cannot use an asymmetric KMS key or a KMS key in a custom key store. To get the type and origin of your KMS key, use the DescribeKey operation. Use the KeyPairSpec parameter to choose an RSA or Elliptic Curve (ECC) data key pair. In China Regions, you can also choose an SM2 data key pair. KMS recommends that you use ECC key pairs for sig

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.generate_data_key_pair_without_plaintext(
    XAmzTargetGenerateDataKeyPairWithoutPlaintext.TRENT_SERVICE_GENERATE_DATA_KEY_PAIR_WITHOUT_PLAINTEXT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateDataKeyPairWithoutPlaintextErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.generate_data_key_pair_without_plaintext(
    XAmzTargetGenerateDataKeyPairWithoutPlaintext.TRENT_SERVICE_GENERATE_DATA_KEY_PAIR_WITHOUT_PLAINTEXT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateDataKeyPairWithoutPlaintextErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr](amazon_kms/models/enums/x_amz_target_generate_data_key_pair_without_plaintext.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [GenerateDataKeyPairWithoutPlaintextErrorBody](amazon_kms/errors/generate_data_key_pair_without_plaintext_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GenerateDataKeyPairWithoutPlaintextErrorBody](amazon_kms/errors/generate_data_key_pair_without_plaintext_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_data_key_without_plaintext(x_amz_target: XAmzTargetGenerateDataKeyWithoutPlaintextOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GenerateDataKeyWithoutPlaintextErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a unique symmetric data key for use outside of KMS. This operation returns a data key that is encrypted under a symmetric encryption KMS key that you specify. The bytes in the key are random; they are not related to the caller or to the KMS key. GenerateDataKeyWithoutPlaintext is identical to the GenerateDataKey operation except that it does not return a plaintext copy of the data key. This operation is useful for systems that need to encrypt data at some point, but not immediately. When you need to encrypt the data, you call the Decrypt operation on the encrypted copy of the key. It's also useful in distributed systems with different levels of trust. For example, you might store encrypted data in containers. One component of your system creates new containers and stores an encrypted data key with each container. Then, a different component puts the data into the containers. That component first decrypts the data key, uses the plaintext data key to encrypt data, puts the encrypted data into the container, and then destroys the plaintext data key. In this system, the component that creates the containers never sees the plaintext data key. To request an asymmetric data key pa

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.generate_data_key_without_plaintext(
    XAmzTargetGenerateDataKeyWithoutPlaintext.TRENT_SERVICE_GENERATE_DATA_KEY_WITHOUT_PLAINTEXT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateDataKeyWithoutPlaintextErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.generate_data_key_without_plaintext(
    XAmzTargetGenerateDataKeyWithoutPlaintext.TRENT_SERVICE_GENERATE_DATA_KEY_WITHOUT_PLAINTEXT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateDataKeyWithoutPlaintextErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGenerateDataKeyWithoutPlaintextOrStr](amazon_kms/models/enums/x_amz_target_generate_data_key_without_plaintext.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [GenerateDataKeyWithoutPlaintextErrorBody](amazon_kms/errors/generate_data_key_without_plaintext_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GenerateDataKeyWithoutPlaintextErrorBody](amazon_kms/errors/generate_data_key_without_plaintext_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_mac(x_amz_target: XAmzTargetGenerateMacOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GenerateMacErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a hash-based message authentication code (HMAC) for a message using an HMAC KMS key and a MAC algorithm that the key supports. HMAC KMS keys and the HMAC algorithms that KMS uses conform to industry standards defined in RFC 2104. You can use value that GenerateMac returns in the VerifyMac operation to demonstrate that the original message has not changed. Also, because a secret key is used to create the hash, you can verify that the party that generated the hash has the required secret key. You can also use the raw result to implement HMAC-based algorithms such as key derivation functions. This operation is part of KMS support for HMAC KMS keys. For details, see HMAC keys in KMS in the Key Management Service Developer Guide . Best practices recommend that you limit the time during which any signing mechanism, including an HMAC, is effective. This deters an attack where the actor uses a signed message to establish validity repeatedly or long after the message is superseded. HMAC tags do not include a timestamp, but you can include a timestamp in the token or message to help you detect when its time to refresh the HMAC. The KMS key that you use for this operation must be in

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.generate_mac(XAmzTargetGenerateMac.TRENT_SERVICE_GENERATE_MAC)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateMacErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.generate_mac(XAmzTargetGenerateMac.TRENT_SERVICE_GENERATE_MAC)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateMacErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGenerateMacOrStr](amazon_kms/models/enums/x_amz_target_generate_mac.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [GenerateMacErrorBody](amazon_kms/errors/generate_mac_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GenerateMacErrorBody](amazon_kms/errors/generate_mac_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_random(x_amz_target: XAmzTargetGenerateRandomOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GenerateRandomErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a random byte string that is cryptographically secure. You must use the NumberOfBytes parameter to specify the length of the random byte string. There is no default value for string length. By default, the random byte string is generated in KMS. To generate the byte string in the CloudHSM cluster associated with an CloudHSM key store, use the CustomKeyStoreId parameter. GenerateRandom also supports Amazon Web Services Nitro Enclaves, which provide an isolated compute environment in Amazon EC2. To call GenerateRandom for a Nitro enclave or NitroTPM, use the Amazon Web Services Nitro Enclaves SDK or any Amazon Web Services SDK. Use the Recipient parameter to provide the attestation document for the attested environment. Instead of plaintext bytes, the response includes the plaintext bytes encrypted under the public key from the attestation document (CiphertextForRecipient). For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see Cryptographic attestation support in KMS in the Key Management Service Developer Guide. For more information about entropy and random number generation, see Entropy and random numbe

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.generate_random(XAmzTargetGenerateRandom.TRENT_SERVICE_GENERATE_RANDOM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateRandomErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.generate_random(
    XAmzTargetGenerateRandom.TRENT_SERVICE_GENERATE_RANDOM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateRandomErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGenerateRandomOrStr](amazon_kms/models/enums/x_amz_target_generate_random.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [GenerateRandomErrorBody](amazon_kms/errors/generate_random_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GenerateRandomErrorBody](amazon_kms/errors/generate_random_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_key_last_usage(x_amz_target: XAmzTargetGetKeyLastUsageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetKeyLastUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns usage information about the last successful cryptographic operation performed with a specified KMS key, including the operation type, timestamp, and associated CloudTrail event ID. The TrackingStartDate in the GetKeyLastUsage response indicates the date from which KMS began recording cryptographic activity for a given key. Use this value together with KeyCreationDate to understand the key's usage history: If the KeyLastUsage response element is present, the key has been used for a successful cryptographic operation since the TrackingStartDate. The response includes the operation type, timestamp, and associated CloudTrail event ID. If the KeyLastUsage response element is empty and KeyCreationDate is on or after TrackingStartDate, the key has not been used for a successful cryptographic operation since it was created. If the KeyLastUsage response element is empty and KeyCreationDate is before TrackingStartDate, there is no record of the key being used for a successful cryptographic operation since the TrackingStartDate. However, the key may have been used before tracking began. To determine whether the key was used before the TrackingStartDate, examine your past CloudTrail lo

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_key_last_usage(
    XAmzTargetGetKeyLastUsage.TRENT_SERVICE_GET_KEY_LAST_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKeyLastUsageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_key_last_usage(
    XAmzTargetGetKeyLastUsage.TRENT_SERVICE_GET_KEY_LAST_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKeyLastUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetKeyLastUsageOrStr](amazon_kms/models/enums/x_amz_target_get_key_last_usage.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [GetKeyLastUsageErrorBody](amazon_kms/errors/get_key_last_usage_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetKeyLastUsageErrorBody](amazon_kms/errors/get_key_last_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_key_rotation_status(x_amz_target: XAmzTargetGetKeyRotationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetKeyRotationStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides detailed information about the rotation status for a KMS key, including whether automatic rotation of the key material is enabled for the specified KMS key, the rotation period, and the next scheduled rotation date. Automatic key rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic rotation of asymmetric KMS keys, HMAC KMS keys, KMS keys with imported key material, or KMS keys in a custom key store. To enable or disable automatic rotation of a set of related multi-Region keys, set the property on the primary key. You can enable (EnableKeyRotation) and disable automatic rotation (DisableKeyRotation) of the key material in customer managed KMS keys. Key material rotation of Amazon Web Services managed KMS keys is not configurable. KMS always rotates the key material in Amazon Web Services managed KMS keys every year. The key rotation status for Amazon Web Services managed KMS keys is always true. You can perform on-demand (RotateKeyOnDemand) rotation of the key material in customer managed KMS keys, regardless of whether or not automatic key rotation is enabled. You can use GetKeyRotationStatus to identify the date and time that an in prog

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_key_rotation_status(
    XAmzTargetGetKeyRotationStatus.TRENT_SERVICE_GET_KEY_ROTATION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKeyRotationStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_key_rotation_status(
    XAmzTargetGetKeyRotationStatus.TRENT_SERVICE_GET_KEY_ROTATION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKeyRotationStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetKeyRotationStatusOrStr](amazon_kms/models/enums/x_amz_target_get_key_rotation_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [GetKeyRotationStatusErrorBody](amazon_kms/errors/get_key_rotation_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetKeyRotationStatusErrorBody](amazon_kms/errors/get_key_rotation_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_parameters_for_import(x_amz_target: XAmzTargetGetParametersForImportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetParametersForImportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the public key and an import token you need to import or reimport key material for a KMS key. By default, KMS keys are created with key material that KMS generates. This operation supports Importing key material, an advanced feature that lets you generate and import the cryptographic key material for a KMS key. Before calling GetParametersForImport, use the CreateKey operation with an Origin value of EXTERNAL to create a KMS key with no key material. You can import key material for a symmetric encryption KMS key, HMAC KMS key, asymmetric encryption KMS key, or asymmetric signing KMS key. You can also import key material into a multi-Region key of any supported type. However, you can't import key material into a KMS key in a custom key store. You can also use GetParametersForImport to get a public key and import token to reimport the original key material into a KMS key whose key material expired or was deleted. GetParametersForImport returns the items that you need to import your key material. The public key (or "wrapping key") of an RSA key pair that KMS generates. You will use this public key to encrypt ("wrap") your key material while it's in transit to KMS. A import tok

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_parameters_for_import(
    XAmzTargetGetParametersForImport.TRENT_SERVICE_GET_PARAMETERS_FOR_IMPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetParametersForImportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_parameters_for_import(
    XAmzTargetGetParametersForImport.TRENT_SERVICE_GET_PARAMETERS_FOR_IMPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetParametersForImportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetParametersForImportOrStr](amazon_kms/models/enums/x_amz_target_get_parameters_for_import.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [GetParametersForImportErrorBody](amazon_kms/errors/get_parameters_for_import_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetParametersForImportErrorBody](amazon_kms/errors/get_parameters_for_import_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_public_key(x_amz_target: XAmzTargetGetPublicKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetPublicKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the public key of an asymmetric KMS key. Unlike the private key of a asymmetric KMS key, which never leaves KMS unencrypted, callers with kms:GetPublicKey permission can download the public key of an asymmetric KMS key. You can share the public key to allow others to encrypt messages and verify signatures outside of KMS. For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service Developer Guide. You do not need to download the public key. Instead, you can use the public key within KMS by calling the Encrypt, ReEncrypt, or Verify operations with the identifier of an asymmetric KMS key. When you use the public key within KMS, you benefit from the authentication, authorization, and logging that are part of every KMS operation. You also reduce of risk of encrypting data that cannot be decrypted. These features are not effective outside of KMS. To help you use the public key safely outside of KMS, GetPublicKey returns important information about the public key in the response, including: KeySpec: The type of key material in the public key, such as RSA_4096 or ECC_NIST_P521. KeyUsage: Whether the key is used for encryption, signing, or derivi

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_public_key(XAmzTargetGetPublicKey.TRENT_SERVICE_GET_PUBLIC_KEY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPublicKeyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_public_key(
    XAmzTargetGetPublicKey.TRENT_SERVICE_GET_PUBLIC_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPublicKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPublicKeyOrStr](amazon_kms/models/enums/x_amz_target_get_public_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [GetPublicKeyErrorBody](amazon_kms/errors/get_public_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetPublicKeyErrorBody](amazon_kms/errors/get_public_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_key_material(x_amz_target: XAmzTargetImportKeyMaterialOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ImportKeyMaterialErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports or reimports key material into an existing KMS key that was created without key material. You can also use this operation to set or update the expiration model and expiration date of the imported key material. By default, KMS creates KMS keys with key material that it generates. You can also generate and import your own key material. For more information about importing key material, see Importing key material. For asymmetric and HMAC keys, you cannot change the key material after the initial import. You can import multiple key materials into symmetric encryption keys and rotate the key material on demand using RotateKeyOnDemand. You can import new key materials into multi-Region symmetric encryption keys. To do so, you must import the new key material into the primary Region key. Then you can import the same key materials into the replica Region keys. You cannot directly import new key material into the replica Region keys. To import new key material for a multi-Region symmetric key, you’ll need to complete the following: Call ImportKeyMaterial on the primary Region key with the ImportTypeset to NEW_KEY_MATERIAL. Call ImportKeyMaterial on the replica Region key with the Im

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.import_key_material(
    XAmzTargetImportKeyMaterial.TRENT_SERVICE_IMPORT_KEY_MATERIAL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportKeyMaterialErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.import_key_material(
    XAmzTargetImportKeyMaterial.TRENT_SERVICE_IMPORT_KEY_MATERIAL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportKeyMaterialErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetImportKeyMaterialOrStr](amazon_kms/models/enums/x_amz_target_import_key_material.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ImportKeyMaterialErrorBody](amazon_kms/errors/import_key_material_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ImportKeyMaterialErrorBody](amazon_kms/errors/import_key_material_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_aliases(x_amz_target: XAmzTargetListAliasesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAliasesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of aliases in the caller's Amazon Web Services account and region. For more information about aliases, see CreateAlias. By default, the ListAliases operation returns all aliases in the account and region. To get only the aliases associated with a particular KMS key, use the KeyId parameter. The ListAliases response can include aliases that you created and associated with your customer managed keys, and aliases that Amazon Web Services created and associated with Amazon Web Services managed keys in your account. You can recognize Amazon Web Services aliases because their names have the format aws/, such as aws/dynamodb. The response might also include aliases that have no TargetKeyId field. These are predefined aliases that Amazon Web Services has created but has not yet associated with a KMS key. Aliases that Amazon Web Services creates in your account, including predefined aliases, do not count against your KMS aliases quota. Cross-account use: No. ListAliases does not return aliases in other Amazon Web Services accounts. Required permissions: kms:ListAliases (IAM policy) For details, see Controlling access to aliases in the Key Management Service Developer Guide. Rela

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_aliases(XAmzTargetListAliases.TRENT_SERVICE_LIST_ALIASES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAliasesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_aliases(XAmzTargetListAliases.TRENT_SERVICE_LIST_ALIASES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAliasesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAliasesOrStr](amazon_kms/models/enums/x_amz_target_list_aliases.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ListAliasesErrorBody](amazon_kms/errors/list_aliases_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAliasesErrorBody](amazon_kms/errors/list_aliases_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resource_tags(x_amz_target: XAmzTargetListResourceTagsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListResourceTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all tags on the specified KMS key. For general information about tags, including the format and syntax, see Tagging Amazon Web Services resources in the Amazon Web Services General Reference. For information about using tags in KMS, see Tags in KMS. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions: kms:ListResourceTags (key policy) Related operations: CreateKey ReplicateKey TagResource UntagResource Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_resource_tags(
    XAmzTargetListResourceTags.TRENT_SERVICE_LIST_RESOURCE_TAGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_resource_tags(
    XAmzTargetListResourceTags.TRENT_SERVICE_LIST_RESOURCE_TAGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListResourceTagsOrStr](amazon_kms/models/enums/x_amz_target_list_resource_tags.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ListResourceTagsErrorBody](amazon_kms/errors/list_resource_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListResourceTagsErrorBody](amazon_kms/errors/list_resource_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_retirable_grants(x_amz_target: XAmzTargetListRetirableGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRetirableGrantsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all grants in the Amazon Web Services account and Region that have the specified retiring principal or retiring service principal. You can specify any principal in your Amazon Web Services account. The grants that are returned include grants for KMS keys in your Amazon Web Services account and other Amazon Web Services accounts. You might use this operation to determine which grants you may retire. To retire a grant, use the RetireGrant operation. For detailed information about grants, including grant terminology, see Grants in KMS in the Key Management Service Developer Guide . For examples of creating grants in several programming languages, see Use CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: You must specify a principal in your Amazon Web Services account. This operation returns a list of grants where the retiring principal specified in the ListRetirableGrants request is the same retiring principal on the grant. This can include grants on KMS keys owned by other Amazon Web Services accounts, but you do not need kms:ListRetirableGrants permission (or any other additional permission) in any Amazon Web Services account other than

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_retirable_grants(
    XAmzTargetListRetirableGrants.TRENT_SERVICE_LIST_RETIRABLE_GRANTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRetirableGrantsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_retirable_grants(
    XAmzTargetListRetirableGrants.TRENT_SERVICE_LIST_RETIRABLE_GRANTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRetirableGrantsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRetirableGrantsOrStr](amazon_kms/models/enums/x_amz_target_list_retirable_grants.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ListRetirableGrantsErrorBody](amazon_kms/errors/list_retirable_grants_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRetirableGrantsErrorBody](amazon_kms/errors/list_retirable_grants_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def re_encrypt2(x_amz_target: XAmzTargetReEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ReEncrypt2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Decrypts ciphertext and then reencrypts it entirely within KMS. You can use this operation to change the KMS key under which data is encrypted, such as when you manually rotate a KMS key or change the KMS key that protects a ciphertext. You can also use it to reencrypt ciphertext under the same KMS key, such as to change the encryption context of a ciphertext. The ReEncrypt operation can decrypt ciphertext that was encrypted by using a KMS key in an KMS operation, such as Encrypt or GenerateDataKey. It can also decrypt ciphertext that was encrypted by using the public key of an asymmetric KMS key outside of KMS. However, it cannot decrypt ciphertext produced by other libraries, such as the Amazon Web Services Encryption SDK or Amazon S3 client-side encryption. These libraries return a ciphertext format that is incompatible with KMS. When you use the ReEncrypt operation, you need to provide information for the decrypt operation and the subsequent encrypt operation. If your ciphertext was encrypted under an asymmetric KMS key, you must use the SourceKeyId parameter to identify the KMS key that encrypted the ciphertext. You must also supply the encryption algorithm that was used. This

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.re_encrypt2(XAmzTargetReEncrypt.TRENT_SERVICE_RE_ENCRYPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReEncrypt2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.re_encrypt2(XAmzTargetReEncrypt.TRENT_SERVICE_RE_ENCRYPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReEncrypt2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetReEncryptOrStr](amazon_kms/models/enums/x_amz_target_re_encrypt.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ReEncrypt2ErrorBody](amazon_kms/errors/re_encrypt2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ReEncrypt2ErrorBody](amazon_kms/errors/re_encrypt2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def schedule_key_deletion2(x_amz_target: XAmzTargetScheduleKeyDeletionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ScheduleKeyDeletion2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Schedules the deletion of a KMS key. By default, KMS applies a waiting period of 30 days, but you can specify a waiting period of 7-30 days. When this operation is successful, the key state of the KMS key changes to PendingDeletion and the key can't be used in any cryptographic operations. It remains in this state for the duration of the waiting period. Before the waiting period ends, you can use CancelKeyDeletion to cancel the deletion of the KMS key. After the waiting period ends, KMS deletes the KMS key, its key material, and all KMS data associated with it, including all aliases that refer to it. Deleting a KMS key is a destructive and potentially dangerous operation. When a KMS key is deleted, all data that was encrypted under the KMS key is unrecoverable. (The only exception is a multi-Region replica key, or an asymmetric or HMAC KMS key with imported key material.) To prevent the use of a KMS key without deleting it, use DisableKey. You can schedule the deletion of a multi-Region primary key and its replica keys at any time. However, KMS will not delete a multi-Region primary key with existing replica keys. If you schedule the deletion of a primary key with replicas, its key

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.schedule_key_deletion2(
    XAmzTargetScheduleKeyDeletion.TRENT_SERVICE_SCHEDULE_KEY_DELETION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScheduleKeyDeletion2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.schedule_key_deletion2(
    XAmzTargetScheduleKeyDeletion.TRENT_SERVICE_SCHEDULE_KEY_DELETION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScheduleKeyDeletion2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetScheduleKeyDeletionOrStr](amazon_kms/models/enums/x_amz_target_schedule_key_deletion.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [ScheduleKeyDeletion2ErrorBody](amazon_kms/errors/schedule_key_deletion2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ScheduleKeyDeletion2ErrorBody](amazon_kms/errors/schedule_key_deletion2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def sign2(x_amz_target: XAmzTargetSignOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, Sign2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a digital signature for a message or message digest by using the private key in an asymmetric signing KMS key. To verify the signature, use the Verify operation, or use the public key in the same asymmetric KMS key outside of KMS. For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service Developer Guide. Digital signatures are generated and verified by using asymmetric key pair, such as an RSA, ECC, or ML-DSA pair that is represented by an asymmetric KMS key. The key owner (or an authorized user) uses their private key to sign a message. Anyone with the public key can verify that the message was signed with that particular private key and that the message hasn't changed since it was signed. To use the Sign operation, provide the following information: Use the KeyId parameter to identify an asymmetric KMS key with a KeyUsage value of SIGN_VERIFY. To get the KeyUsage value of a KMS key, use the DescribeKey operation. The caller must have kms:Sign permission on the KMS key. Use the Message parameter to specify the message or message digest to sign. You can submit messages of up to 4096 bytes. To sign a larger message, generate a hash dige

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.sign2(XAmzTargetSign.TRENT_SERVICE_SIGN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Sign2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.sign2(XAmzTargetSign.TRENT_SERVICE_SIGN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Sign2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSignOrStr](amazon_kms/models/enums/x_amz_target_sign.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [Sign2ErrorBody](amazon_kms/errors/sign2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[Sign2ErrorBody](amazon_kms/errors/sign2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or edits tags on a customer managed key. Tagging or untagging a KMS key can allow or deny permission to the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide. Each tag consists of a tag key and a tag value, both of which are case-sensitive strings. The tag value can be an empty (null) string. To add a tag, specify a new tag key and a tag value. To edit a tag, specify an existing tag key and a new tag value. You can use this operation to tag a customer managed key, but you cannot tag an Amazon Web Services managed key, an Amazon Web Services owned key, a custom key store, or an alias. You can also add tags to a KMS key while creating it (CreateKey) or replicating it (ReplicateKey). For information about using tags in KMS, see Tagging keys. For general information about tags, including the format and syntax, see Tagging Amazon Web Services resources in the Amazon Web Services General Reference. The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Ama

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource(XAmzTargetTagResource.TRENT_SERVICE_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource(XAmzTargetTagResource.TRENT_SERVICE_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_kms/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [TagResourceErrorBody](amazon_kms/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_kms/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes tags from a customer managed key. To delete a tag, specify the tag key and the KMS key. Tagging or untagging a KMS key can allow or deny permission to the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide. When it succeeds, the UntagResource operation doesn't return any output. Also, if the specified tag key isn't found on the KMS key, it doesn't throw an exception or return a response. To confirm that the operation worked, use the ListResourceTags operation. For information about using tags in KMS, see Tagging keys. For general information about tags, including the format and syntax, see Tagging Amazon Web Services resources in the Amazon Web Services General Reference. The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions: kms:UntagResource (key policy) Related operations CreateKey ListResourceTags ReplicateKey TagResource Eventual consistency: The KMS API follows an eventual consistency model.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(XAmzTargetUntagResource.TRENT_SERVICE_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.TRENT_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_kms/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_kms/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_kms/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_key_description(x_amz_target: XAmzTargetUpdateKeyDescriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateKeyDescriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the description of a KMS key. To see the description of a KMS key, use DescribeKey. The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions: kms:UpdateKeyDescription (key policy) Related operations CreateKey DescribeKey Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual consistency.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_key_description(
    XAmzTargetUpdateKeyDescription.TRENT_SERVICE_UPDATE_KEY_DESCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateKeyDescriptionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_key_description(
    XAmzTargetUpdateKeyDescription.TRENT_SERVICE_UPDATE_KEY_DESCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateKeyDescriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateKeyDescriptionOrStr](amazon_kms/models/enums/x_amz_target_update_key_description.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [UpdateKeyDescriptionErrorBody](amazon_kms/errors/update_key_description_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateKeyDescriptionErrorBody](amazon_kms/errors/update_key_description_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_primary_region(x_amz_target: XAmzTargetUpdatePrimaryRegionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdatePrimaryRegionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the primary key of a multi-Region key. This operation changes the replica key in the specified Region to a primary key and changes the former primary key to a replica key. For example, suppose you have a primary key in us-east-1 and a replica key in eu-west-2. If you run UpdatePrimaryRegion with a PrimaryRegion value of eu-west-2, the primary key is now the key in eu-west-2, and the key in us-east-1 becomes a replica key. For details, see Change the primary key in a set of multi-Region keys in the Key Management Service Developer Guide. This operation supports multi-Region keys, an KMS feature that lets you create multiple interoperable KMS keys in different Amazon Web Services Regions. Because these KMS keys have the same key ID, key material, and other metadata, you can use them interchangeably to encrypt data in one Amazon Web Services Region and decrypt it in a different Amazon Web Services Region without re-encrypting the data or making a cross-Region call. For more information about multi-Region keys, see Multi-Region keys in KMS in the Key Management Service Developer Guide. The primary key of a multi-Region key is the source for properties that are always shared by

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_primary_region(
    XAmzTargetUpdatePrimaryRegion.TRENT_SERVICE_UPDATE_PRIMARY_REGION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePrimaryRegionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_primary_region(
    XAmzTargetUpdatePrimaryRegion.TRENT_SERVICE_UPDATE_PRIMARY_REGION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePrimaryRegionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePrimaryRegionOrStr](amazon_kms/models/enums/x_amz_target_update_primary_region.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [UpdatePrimaryRegionErrorBody](amazon_kms/errors/update_primary_region_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdatePrimaryRegionErrorBody](amazon_kms/errors/update_primary_region_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify2(x_amz_target: XAmzTargetVerifyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, Verify2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verifies a digital signature that was generated by the Sign operation. Verification confirms that an authorized user signed the message with the specified KMS key and signing algorithm, and the message hasn't changed since it was signed. If the signature is verified, the value of the SignatureValid field in the response is True. If the signature verification fails, the Verify operation fails with an KMSInvalidSignatureException exception. A digital signature is generated by using the private key in an asymmetric KMS key. The signature is verified by using the public key in the same asymmetric KMS key. For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service Developer Guide. To use the Verify operation, specify the same asymmetric KMS key, message, and signing algorithm that were used to produce the signature. The message type does not need to be the same as the one used for signing, but it must indicate whether the value of the Message parameter should be hashed as part of the verification process. You can also verify the digital signature by using the public key of the KMS key outside of KMS. Use the GetPublicKey operation to download the pu

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.verify2(XAmzTargetVerify.TRENT_SERVICE_VERIFY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Verify2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.verify2(XAmzTargetVerify.TRENT_SERVICE_VERIFY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Verify2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetVerifyOrStr](amazon_kms/models/enums/x_amz_target_verify.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [Verify2ErrorBody](amazon_kms/errors/verify2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[Verify2ErrorBody](amazon_kms/errors/verify2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500, 503 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_mac2(x_amz_target: XAmzTargetVerifyMacOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, VerifyMac2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verifies the hash-based message authentication code (HMAC) for a specified message, HMAC KMS key, and MAC algorithm. To verify the HMAC, VerifyMac computes an HMAC using the message, HMAC KMS key, and MAC algorithm that you specify, and compares the computed HMAC to the HMAC that you specify. If the HMACs are identical, the verification succeeds; otherwise, it fails. Verification indicates that the message hasn't changed since the HMAC was calculated, and the specified key was used to generate and verify the HMAC. HMAC KMS keys and the HMAC algorithms that KMS uses conform to industry standards defined in RFC 2104. This operation is part of KMS support for HMAC KMS keys. For details, see HMAC keys in KMS in the Key Management Service Developer Guide. The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the KeyId parameter. Required permissions: kms:VerifyMac (key policy) Related operations: GenerateMac Eventual cons

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.verify_mac2(XAmzTargetVerifyMac.TRENT_SERVICE_VERIFY_MAC)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyMac2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.verify_mac2(XAmzTargetVerifyMac.TRENT_SERVICE_VERIFY_MAC)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyMac2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetVerifyMacOrStr](amazon_kms/models/enums/x_amz_target_verify_mac.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kms/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kms/core/results.py)&#91;None, [VerifyMac2ErrorBody](amazon_kms/errors/verify_mac2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[VerifyMac2ErrorBody](amazon_kms/errors/verify_mac2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409, 412, 500 | <code>[RawError](amazon_kms/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kms/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

