from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.decapsulate_error import DecapsulateErrorBody, decapsulate_error_mapper
from ..errors.decrypt_error import DecryptErrorBody, decrypt_error_mapper
from ..errors.derive_shared_secret_error import DeriveSharedSecretErrorBody, derive_shared_secret_error_mapper
from ..errors.encapsulate_error import EncapsulateErrorBody, encapsulate_error_mapper
from ..errors.encrypt_error import EncryptErrorBody, encrypt_error_mapper
from ..errors.generate_data_key_error import GenerateDataKeyErrorBody, generate_data_key_error_mapper
from ..errors.re_encrypt_error import ReEncryptErrorBody, re_encrypt_error_mapper
from ..errors.sign_error import SignErrorBody, sign_error_mapper
from ..errors.verify_error import VerifyErrorBody, verify_error_mapper
from ..errors.verify_mac_error import VerifyMacErrorBody, verify_mac_error_mapper
from ..models.enums.x_amz_target_aws_key_management_service_cryptographic_operations_api import (
    XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr,
)
from ..models.enums.x_amz_target_decrypt import XAmzTargetDecryptOrStr
from ..models.enums.x_amz_target_derive_shared_secret import XAmzTargetDeriveSharedSecretOrStr
from ..models.enums.x_amz_target_encapsulate import XAmzTargetEncapsulateOrStr
from ..models.enums.x_amz_target_encrypt import XAmzTargetEncryptOrStr
from ..models.enums.x_amz_target_generate_data_key import XAmzTargetGenerateDataKeyOrStr
from ..models.enums.x_amz_target_re_encrypt import XAmzTargetReEncryptOrStr
from ..models.enums.x_amz_target_sign import XAmzTargetSignOrStr
from ..models.enums.x_amz_target_verify import XAmzTargetVerifyOrStr
from ..models.enums.x_amz_target_verify_mac import XAmzTargetVerifyMacOrStr
from ..server.server import Server


class CryptographicOperations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CryptographicOperationsWithRawResponse(client, server, auth)

    def decapsulate(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Recovers the shared secret that was encapsulated with the public key of an ML-KEM KMS key.
        Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in FIPS 203 on the NIST website, is a
        post-quantum algorithm for establishing a shared secret between two parties. For an example of how two parties
        establish a shared secret over an insecure channel using ML-KEM, see ML-KEM keys in KMS in the Key Management
        Service Developer Guide. The Decapsulate operation is not available in China Regions. Decapsulate returns the
        shared secret as a 32-byte value. You can use it directly as key material, or run it through a key derivation
        function to derive multiple keys and nonces. Decapsulate returns an InvalidCiphertextException when the length
        of the SharedSecretCiphertextBlob is inconsistent with the ML-KEM key spec. In all other cases, Decapsulate
        returns a 32-byte pseudo-random value. This is true even when the SharedSecretCiphertextBlob was created using a
        different ML-KEM key or altered from its original value. This behavior is a security feature called implicit
        rejection that helps protect against chosen-ciphertext attacks. Because a response does not indicate that the
        ciphertext

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidCiphertextException; InvalidGrantTokenException; InvalidKeyUsageException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.decapsulate(x_amz_target, request_options=request_options))

    def decrypt(
        self, x_amz_target: XAmzTargetDecryptOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Decrypts ciphertext that was encrypted by a KMS key using any of the following operations: Encrypt
        GenerateDataKey GenerateDataKeyPair GenerateDataKeyWithoutPlaintext GenerateDataKeyPairWithoutPlaintext You can
        use this operation to decrypt ciphertext that was encrypted under a symmetric encryption KMS key or an
        asymmetric encryption KMS key. When the KMS key is asymmetric, you must specify the KMS key and the encryption
        algorithm that was used to encrypt the ciphertext. For information about asymmetric KMS keys, see Asymmetric KMS
        keys in the Key Management Service Developer Guide. The Decrypt operation also decrypts ciphertext that was
        encrypted outside of KMS by the public key in an KMS asymmetric KMS key. However, it cannot decrypt symmetric
        ciphertext produced by other libraries, such as the Amazon Web Services Encryption SDK or Amazon S3 client-side
        encryption. These libraries return a ciphertext format that is incompatible with KMS. If the ciphertext was
        encrypted under a symmetric encryption KMS key, the KeyId parameter is optional. KMS can get this information
        from metadata that it adds to the symmetric ciphertext blob. This feature adds durability to your implementation
        b

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                IncorrectKeyException; InvalidCiphertextException; InvalidGrantTokenException; InvalidKeyUsageException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.decrypt(x_amz_target, request_options=request_options))

    def derive_shared_secret(
        self, x_amz_target: XAmzTargetDeriveSharedSecretOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Derives a shared secret using a key agreement algorithm. You must use an asymmetric NIST-standard elliptic
        curve (ECC) or SM2 (China Regions only) KMS key pair with a KeyUsage value of KEY_AGREEMENT to call
        DeriveSharedSecret. DeriveSharedSecret uses the Elliptic Curve Cryptography Cofactor Diffie-Hellman Primitive
        (ECDH) to establish a key agreement between two peers by deriving a shared secret from their elliptic curve
        public-private key pairs. You can use the raw shared secret that DeriveSharedSecret returns to derive a
        symmetric key that can encrypt and decrypt data that is sent between the two peers, or that can generate and
        verify HMACs. KMS recommends that you follow NIST recommendations for key derivation when using the raw shared
        secret to derive a symmetric key. The following workflow demonstrates how to establish key agreement over an
        insecure communication channel using DeriveSharedSecret. Alice calls CreateKey to create an asymmetric KMS key
        pair with a KeyUsage value of KEY_AGREEMENT. The asymmetric KMS key must use a NIST-standard elliptic curve
        (ECC) or SM2 (China Regions only) key spec. Bob creates an elliptic curve key pair. Bob can call CreateKey to
        create an asy

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException KeyUnavailableException; KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.derive_shared_secret(x_amz_target, request_options=request_options))

    def encapsulate(
        self, x_amz_target: XAmzTargetEncapsulateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Generates a shared secret and its encapsulated (ciphertext) form using the public key of an ML-KEM KMS key
        pair. Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in FIPS 203 on the NIST website, is a
        post-quantum algorithm for establishing a shared secret between two parties. For an example of how two parties
        establish a shared secret over an insecure channel using ML-KEM, see ML-KEM keys in KMS in the Key Management
        Service Developer Guide. The Encapsulate operation is not available in China Regions. The KMS key that you use
        for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key
        Management Service Developer Guide. Cross-account use: Yes. To perform this operation with a KMS key in a
        different Amazon Web Services account, specify the key ARN or alias ARN in the value of the KeyId parameter.
        Required permissions: kms:Encapsulate (key policy) Related operations: Decapsulate DeriveSharedSecret CreateKey
        GetPublicKey DescribeKey Eventual consistency: The KMS API follows an eventual consistency model. For more
        information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException KeyUnavailableException; KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.encapsulate(x_amz_target, request_options=request_options))

    def encrypt(
        self, x_amz_target: XAmzTargetEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Encrypts plaintext of up to 4,096 bytes using a KMS key. You can use a symmetric or asymmetric KMS key with a
        KeyUsage of ENCRYPT_DECRYPT. You can use this operation to encrypt small amounts of arbitrary data, such as a
        personal identifier or database password, or other sensitive information. You don't need to use the Encrypt
        operation to encrypt a data key. The GenerateDataKey and GenerateDataKeyPair operations return a plaintext data
        key and an encrypted copy of that data key. If you use a symmetric encryption KMS key, you can use an encryption
        context to add additional security to your encryption operation. If you specify an EncryptionContext when
        encrypting data, you must specify the same encryption context (a case-sensitive exact match) when decrypting the
        data. Otherwise, the request to decrypt fails with an InvalidCiphertextException. For more information, see
        Encryption Context in the Key Management Service Developer Guide. If you specify an asymmetric KMS key, you must
        also specify the encryption algorithm. The algorithm must be compatible with the KMS key spec. When you use an
        asymmetric KMS key to encrypt or reencrypt data, be sure to record the KMS key and encryption al

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException KeyUnavailableException; KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.encrypt(x_amz_target, request_options=request_options))

    def generate_data_key(
        self, x_amz_target: XAmzTargetGenerateDataKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a unique symmetric data key for use outside of KMS. This operation returns a plaintext copy of the
        data key and a copy that is encrypted under a symmetric encryption KMS key that you specify. The bytes in the
        plaintext key are random; they are not related to the caller or the KMS key. You can use the plaintext key to
        encrypt your data outside of KMS and store the encrypted data key with the encrypted data. To generate a data
        key, specify the symmetric encryption KMS key that will be used to encrypt the data key. You cannot use an
        asymmetric KMS key to encrypt data keys. To get the type of your KMS key, use the DescribeKey operation. You
        must also specify the length of the data key. Use either the KeySpec or NumberOfBytes parameters (but not both).
        For 128-bit and 256-bit data keys, use the KeySpec parameter. To generate a 128-bit SM4 data key (China Regions
        only), specify a KeySpec value of AES_128 or a NumberOfBytes value of 16. The symmetric encryption key used in
        China Regions to encrypt your data key is an SM4 encryption key. To get only an encrypted copy of the data key,
        use GenerateDataKeyWithoutPlaintext. To generate an asymmetric data key pair, use the GenerateDataK

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException KeyUnavailableException; KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.generate_data_key(x_amz_target, request_options=request_options))

    def re_encrypt(
        self, x_amz_target: XAmzTargetReEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Decrypts ciphertext and then reencrypts it entirely within KMS. You can use this operation to change the KMS
        key under which data is encrypted, such as when you manually rotate a KMS key or change the KMS key that
        protects a ciphertext. You can also use it to reencrypt ciphertext under the same KMS key, such as to change the
        encryption context of a ciphertext. The ReEncrypt operation can decrypt ciphertext that was encrypted by using a
        KMS key in an KMS operation, such as Encrypt or GenerateDataKey. It can also decrypt ciphertext that was
        encrypted by using the public key of an asymmetric KMS key outside of KMS. However, it cannot decrypt ciphertext
        produced by other libraries, such as the Amazon Web Services Encryption SDK or Amazon S3 client-side encryption.
        These libraries return a ciphertext format that is incompatible with KMS. When you use the ReEncrypt operation,
        you need to provide information for the decrypt operation and the subsequent encrypt operation. If your
        ciphertext was encrypted under an asymmetric KMS key, you must use the SourceKeyId parameter to identify the KMS
        key that encrypted the ciphertext. You must also supply the encryption algorithm that was used. This

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                IncorrectKeyException; InvalidCiphertextException; InvalidGrantTokenException; InvalidKeyUsageException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.re_encrypt(x_amz_target, request_options=request_options))

    def sign(self, x_amz_target: XAmzTargetSignOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Creates a digital signature for a message or message digest by using the private key in an asymmetric signing
        KMS key. To verify the signature, use the Verify operation, or use the public key in the same asymmetric KMS key
        outside of KMS. For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service
        Developer Guide. Digital signatures are generated and verified by using asymmetric key pair, such as an RSA,
        ECC, or ML-DSA pair that is represented by an asymmetric KMS key. The key owner (or an authorized user) uses
        their private key to sign a message. Anyone with the public key can verify that the message was signed with that
        particular private key and that the message hasn't changed since it was signed. To use the Sign operation,
        provide the following information: Use the KeyId parameter to identify an asymmetric KMS key with a KeyUsage
        value of SIGN_VERIFY. To get the KeyUsage value of a KMS key, use the DescribeKey operation. The caller must
        have kms:Sign permission on the KMS key. Use the Message parameter to specify the message or message digest to
        sign. You can submit messages of up to 4096 bytes. To sign a larger message, generate a hash dige

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException KeyUnavailableException; KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.sign(x_amz_target, request_options=request_options))

    def verify(
        self, x_amz_target: XAmzTargetVerifyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Verifies a digital signature that was generated by the Sign operation. Verification confirms that an
        authorized user signed the message with the specified KMS key and signing algorithm, and the message hasn't
        changed since it was signed. If the signature is verified, the value of the SignatureValid field in the response
        is True. If the signature verification fails, the Verify operation fails with an KMSInvalidSignatureException
        exception. A digital signature is generated by using the private key in an asymmetric KMS key. The signature is
        verified by using the public key in the same asymmetric KMS key. For information about asymmetric KMS keys, see
        Asymmetric KMS keys in the Key Management Service Developer Guide. To use the Verify operation, specify the same
        asymmetric KMS key, message, and signing algorithm that were used to produce the signature. The message type
        does not need to be the same as the one used for signing, but it must indicate whether the value of the Message
        parameter should be hashed as part of the verification process. You can also verify the digital signature by
        using the public key of the KMS key outside of KMS. Use the GetPublicKey operation to download the pu

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException; KMSInvalidSignatureException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.verify(x_amz_target, request_options=request_options))

    def verify_mac(
        self, x_amz_target: XAmzTargetVerifyMacOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Verifies the hash-based message authentication code (HMAC) for a specified message, HMAC KMS key, and MAC
        algorithm. To verify the HMAC, VerifyMac computes an HMAC using the message, HMAC KMS key, and MAC algorithm
        that you specify, and compares the computed HMAC to the HMAC that you specify. If the HMACs are identical, the
        verification succeeds; otherwise, it fails. Verification indicates that the message hasn't changed since the
        HMAC was calculated, and the specified key was used to generate and verify the HMAC. HMAC KMS keys and the HMAC
        algorithms that KMS uses conform to industry standards defined in RFC 2104. This operation is part of KMS
        support for HMAC KMS keys. For details, see HMAC keys in KMS in the Key Management Service Developer Guide. The
        KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS
        keys in the Key Management Service Developer Guide. Cross-account use: Yes. To perform this operation with a KMS
        key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the KeyId
        parameter. Required permissions: kms:VerifyMac (key policy) Related operations: GenerateMac Eventual cons

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledException; KMSInvalidStateException DryRunOperationException InvalidGrantTokenException;
                InvalidKeyUsageException; KMSInvalidMacException KeyUnavailableException; KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.verify_mac(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CryptographicOperationsWithRawResponse:
        return self._with_raw_response


class AsyncCryptographicOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCryptographicOperationsWithRawResponse(client, server, auth)

    async def decapsulate(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Recovers the shared secret that was encapsulated with the public key of an ML-KEM KMS key.
        Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in FIPS 203 on the NIST website, is a
        post-quantum algorithm for establishing a shared secret between two parties. For an example of how two parties
        establish a shared secret over an insecure channel using ML-KEM, see ML-KEM keys in KMS in the Key Management
        Service Developer Guide. The Decapsulate operation is not available in China Regions. Decapsulate returns the
        shared secret as a 32-byte value. You can use it directly as key material, or run it through a key derivation
        function to derive multiple keys and nonces. Decapsulate returns an InvalidCiphertextException when the length
        of the SharedSecretCiphertextBlob is inconsistent with the ML-KEM key spec. In all other cases, Decapsulate
        returns a 32-byte pseudo-random value. This is true even when the SharedSecretCiphertextBlob was created using a
        different ML-KEM key or altered from its original value. This behavior is a security feature called implicit
        rejection that helps protect against chosen-ciphertext attacks. Because a response does not indicate that the
        ciphertext

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidCiphertextException; InvalidGrantTokenException; InvalidKeyUsageException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.decapsulate(x_amz_target, request_options=request_options))

    async def decrypt(
        self, x_amz_target: XAmzTargetDecryptOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Decrypts ciphertext that was encrypted by a KMS key using any of the following operations: Encrypt
        GenerateDataKey GenerateDataKeyPair GenerateDataKeyWithoutPlaintext GenerateDataKeyPairWithoutPlaintext You can
        use this operation to decrypt ciphertext that was encrypted under a symmetric encryption KMS key or an
        asymmetric encryption KMS key. When the KMS key is asymmetric, you must specify the KMS key and the encryption
        algorithm that was used to encrypt the ciphertext. For information about asymmetric KMS keys, see Asymmetric KMS
        keys in the Key Management Service Developer Guide. The Decrypt operation also decrypts ciphertext that was
        encrypted outside of KMS by the public key in an KMS asymmetric KMS key. However, it cannot decrypt symmetric
        ciphertext produced by other libraries, such as the Amazon Web Services Encryption SDK or Amazon S3 client-side
        encryption. These libraries return a ciphertext format that is incompatible with KMS. If the ciphertext was
        encrypted under a symmetric encryption KMS key, the KeyId parameter is optional. KMS can get this information
        from metadata that it adds to the symmetric ciphertext blob. This feature adds durability to your implementation
        b

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                IncorrectKeyException; InvalidCiphertextException; InvalidGrantTokenException; InvalidKeyUsageException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.decrypt(x_amz_target, request_options=request_options))

    async def derive_shared_secret(
        self,
        x_amz_target: XAmzTargetDeriveSharedSecretOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Derives a shared secret using a key agreement algorithm. You must use an asymmetric NIST-standard elliptic
        curve (ECC) or SM2 (China Regions only) KMS key pair with a KeyUsage value of KEY_AGREEMENT to call
        DeriveSharedSecret. DeriveSharedSecret uses the Elliptic Curve Cryptography Cofactor Diffie-Hellman Primitive
        (ECDH) to establish a key agreement between two peers by deriving a shared secret from their elliptic curve
        public-private key pairs. You can use the raw shared secret that DeriveSharedSecret returns to derive a
        symmetric key that can encrypt and decrypt data that is sent between the two peers, or that can generate and
        verify HMACs. KMS recommends that you follow NIST recommendations for key derivation when using the raw shared
        secret to derive a symmetric key. The following workflow demonstrates how to establish key agreement over an
        insecure communication channel using DeriveSharedSecret. Alice calls CreateKey to create an asymmetric KMS key
        pair with a KeyUsage value of KEY_AGREEMENT. The asymmetric KMS key must use a NIST-standard elliptic curve
        (ECC) or SM2 (China Regions only) key spec. Bob creates an elliptic curve key pair. Bob can call CreateKey to
        create an asy

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException KeyUnavailableException; KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.derive_shared_secret(x_amz_target, request_options=request_options))

    async def encapsulate(
        self, x_amz_target: XAmzTargetEncapsulateOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Generates a shared secret and its encapsulated (ciphertext) form using the public key of an ML-KEM KMS key
        pair. Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in FIPS 203 on the NIST website, is a
        post-quantum algorithm for establishing a shared secret between two parties. For an example of how two parties
        establish a shared secret over an insecure channel using ML-KEM, see ML-KEM keys in KMS in the Key Management
        Service Developer Guide. The Encapsulate operation is not available in China Regions. The KMS key that you use
        for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key
        Management Service Developer Guide. Cross-account use: Yes. To perform this operation with a KMS key in a
        different Amazon Web Services account, specify the key ARN or alias ARN in the value of the KeyId parameter.
        Required permissions: kms:Encapsulate (key policy) Related operations: Decapsulate DeriveSharedSecret CreateKey
        GetPublicKey DescribeKey Eventual consistency: The KMS API follows an eventual consistency model. For more
        information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException KeyUnavailableException; KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.encapsulate(x_amz_target, request_options=request_options))

    async def encrypt(
        self, x_amz_target: XAmzTargetEncryptOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Encrypts plaintext of up to 4,096 bytes using a KMS key. You can use a symmetric or asymmetric KMS key with a
        KeyUsage of ENCRYPT_DECRYPT. You can use this operation to encrypt small amounts of arbitrary data, such as a
        personal identifier or database password, or other sensitive information. You don't need to use the Encrypt
        operation to encrypt a data key. The GenerateDataKey and GenerateDataKeyPair operations return a plaintext data
        key and an encrypted copy of that data key. If you use a symmetric encryption KMS key, you can use an encryption
        context to add additional security to your encryption operation. If you specify an EncryptionContext when
        encrypting data, you must specify the same encryption context (a case-sensitive exact match) when decrypting the
        data. Otherwise, the request to decrypt fails with an InvalidCiphertextException. For more information, see
        Encryption Context in the Key Management Service Developer Guide. If you specify an asymmetric KMS key, you must
        also specify the encryption algorithm. The algorithm must be compatible with the KMS key spec. When you use an
        asymmetric KMS key to encrypt or reencrypt data, be sure to record the KMS key and encryption al

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException KeyUnavailableException; KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.encrypt(x_amz_target, request_options=request_options))

    async def generate_data_key(
        self, x_amz_target: XAmzTargetGenerateDataKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a unique symmetric data key for use outside of KMS. This operation returns a plaintext copy of the
        data key and a copy that is encrypted under a symmetric encryption KMS key that you specify. The bytes in the
        plaintext key are random; they are not related to the caller or the KMS key. You can use the plaintext key to
        encrypt your data outside of KMS and store the encrypted data key with the encrypted data. To generate a data
        key, specify the symmetric encryption KMS key that will be used to encrypt the data key. You cannot use an
        asymmetric KMS key to encrypt data keys. To get the type of your KMS key, use the DescribeKey operation. You
        must also specify the length of the data key. Use either the KeySpec or NumberOfBytes parameters (but not both).
        For 128-bit and 256-bit data keys, use the KeySpec parameter. To generate a 128-bit SM4 data key (China Regions
        only), specify a KeySpec value of AES_128 or a NumberOfBytes value of 16. The symmetric encryption key used in
        China Regions to encrypt your data key is an SM4 encryption key. To get only an encrypted copy of the data key,
        use GenerateDataKeyWithoutPlaintext. To generate an asymmetric data key pair, use the GenerateDataK

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException KeyUnavailableException; KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.generate_data_key(x_amz_target, request_options=request_options))

    async def re_encrypt(
        self, x_amz_target: XAmzTargetReEncryptOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Decrypts ciphertext and then reencrypts it entirely within KMS. You can use this operation to change the KMS
        key under which data is encrypted, such as when you manually rotate a KMS key or change the KMS key that
        protects a ciphertext. You can also use it to reencrypt ciphertext under the same KMS key, such as to change the
        encryption context of a ciphertext. The ReEncrypt operation can decrypt ciphertext that was encrypted by using a
        KMS key in an KMS operation, such as Encrypt or GenerateDataKey. It can also decrypt ciphertext that was
        encrypted by using the public key of an asymmetric KMS key outside of KMS. However, it cannot decrypt ciphertext
        produced by other libraries, such as the Amazon Web Services Encryption SDK or Amazon S3 client-side encryption.
        These libraries return a ciphertext format that is incompatible with KMS. When you use the ReEncrypt operation,
        you need to provide information for the decrypt operation and the subsequent encrypt operation. If your
        ciphertext was encrypted under an asymmetric KMS key, you must use the SourceKeyId parameter to identify the KMS
        key that encrypted the ciphertext. You must also supply the encryption algorithm that was used. This

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                IncorrectKeyException; InvalidCiphertextException; InvalidGrantTokenException; InvalidKeyUsageException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.re_encrypt(x_amz_target, request_options=request_options))

    async def sign(
        self, x_amz_target: XAmzTargetSignOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a digital signature for a message or message digest by using the private key in an asymmetric signing
        KMS key. To verify the signature, use the Verify operation, or use the public key in the same asymmetric KMS key
        outside of KMS. For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service
        Developer Guide. Digital signatures are generated and verified by using asymmetric key pair, such as an RSA,
        ECC, or ML-DSA pair that is represented by an asymmetric KMS key. The key owner (or an authorized user) uses
        their private key to sign a message. Anyone with the public key can verify that the message was signed with that
        particular private key and that the message hasn't changed since it was signed. To use the Sign operation,
        provide the following information: Use the KeyId parameter to identify an asymmetric KMS key with a KeyUsage
        value of SIGN_VERIFY. To get the KeyUsage value of a KMS key, use the DescribeKey operation. The caller must
        have kms:Sign permission on the KMS key. Use the Message parameter to specify the message or message digest to
        sign. You can submit messages of up to 4096 bytes. To sign a larger message, generate a hash dige

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException KeyUnavailableException; KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.sign(x_amz_target, request_options=request_options))

    async def verify(
        self, x_amz_target: XAmzTargetVerifyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Verifies a digital signature that was generated by the Sign operation. Verification confirms that an
        authorized user signed the message with the specified KMS key and signing algorithm, and the message hasn't
        changed since it was signed. If the signature is verified, the value of the SignatureValid field in the response
        is True. If the signature verification fails, the Verify operation fails with an KMSInvalidSignatureException
        exception. A digital signature is generated by using the private key in an asymmetric KMS key. The signature is
        verified by using the public key in the same asymmetric KMS key. For information about asymmetric KMS keys, see
        Asymmetric KMS keys in the Key Management Service Developer Guide. To use the Verify operation, specify the same
        asymmetric KMS key, message, and signing algorithm that were used to produce the signature. The message type
        does not need to be the same as the one used for signing, but it must indicate whether the value of the Message
        parameter should be hashed as part of the verification process. You can also verify the digital signature by
        using the public key of the KMS key outside of KMS. Use the GetPublicKey operation to download the pu

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException; KMSInvalidSignatureException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.verify(x_amz_target, request_options=request_options))

    async def verify_mac(
        self, x_amz_target: XAmzTargetVerifyMacOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Verifies the hash-based message authentication code (HMAC) for a specified message, HMAC KMS key, and MAC
        algorithm. To verify the HMAC, VerifyMac computes an HMAC using the message, HMAC KMS key, and MAC algorithm
        that you specify, and compares the computed HMAC to the HMAC that you specify. If the HMACs are identical, the
        verification succeeds; otherwise, it fails. Verification indicates that the message hasn't changed since the
        HMAC was calculated, and the specified key was used to generate and verify the HMAC. HMAC KMS keys and the HMAC
        algorithms that KMS uses conform to industry standards defined in RFC 2104. This operation is part of KMS
        support for HMAC KMS keys. For details, see HMAC keys in KMS in the Key Management Service Developer Guide. The
        KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS
        keys in the Key Management Service Developer Guide. Cross-account use: Yes. To perform this operation with a KMS
        key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the KeyId
        parameter. Required permissions: kms:VerifyMac (key policy) Related operations: GenerateMac Eventual cons

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledException; KMSInvalidStateException DryRunOperationException InvalidGrantTokenException;
                InvalidKeyUsageException; KMSInvalidMacException KeyUnavailableException; KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.verify_mac(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCryptographicOperationsWithRawResponse:
        return self._with_raw_response


class CryptographicOperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def decapsulate(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DecapsulateErrorBody]:
        """Recovers the shared secret that was encapsulated with the public key of an ML-KEM KMS key.
        Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in FIPS 203 on the NIST website, is a
        post-quantum algorithm for establishing a shared secret between two parties. For an example of how two parties
        establish a shared secret over an insecure channel using ML-KEM, see ML-KEM keys in KMS in the Key Management
        Service Developer Guide. The Decapsulate operation is not available in China Regions. Decapsulate returns the
        shared secret as a 32-byte value. You can use it directly as key material, or run it through a key derivation
        function to derive multiple keys and nonces. Decapsulate returns an InvalidCiphertextException when the length
        of the SharedSecretCiphertextBlob is inconsistent with the ML-KEM key spec. In all other cases, Decapsulate
        returns a 32-byte pseudo-random value. This is true even when the SharedSecretCiphertextBlob was created using a
        different ML-KEM key or altered from its original value. This behavior is a security feature called implicit
        rejection that helps protect against chosen-ciphertext attacks. Because a response does not indicate that the
        ciphertext

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Decapsulate"),
            headers=[
                param[XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=decapsulate_error_mapper,
            request_options=request_options,
        )

    def decrypt(
        self, x_amz_target: XAmzTargetDecryptOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DecryptErrorBody]:
        """Decrypts ciphertext that was encrypted by a KMS key using any of the following operations: Encrypt
        GenerateDataKey GenerateDataKeyPair GenerateDataKeyWithoutPlaintext GenerateDataKeyPairWithoutPlaintext You can
        use this operation to decrypt ciphertext that was encrypted under a symmetric encryption KMS key or an
        asymmetric encryption KMS key. When the KMS key is asymmetric, you must specify the KMS key and the encryption
        algorithm that was used to encrypt the ciphertext. For information about asymmetric KMS keys, see Asymmetric KMS
        keys in the Key Management Service Developer Guide. The Decrypt operation also decrypts ciphertext that was
        encrypted outside of KMS by the public key in an KMS asymmetric KMS key. However, it cannot decrypt symmetric
        ciphertext produced by other libraries, such as the Amazon Web Services Encryption SDK or Amazon S3 client-side
        encryption. These libraries return a ciphertext format that is incompatible with KMS. If the ciphertext was
        encrypted under a symmetric encryption KMS key, the KeyId parameter is optional. KMS can get this information
        from metadata that it adds to the symmetric ciphertext blob. This feature adds durability to your implementation
        b

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Decrypt"),
            headers=[
                param[XAmzTargetDecryptOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=decrypt_error_mapper,
            request_options=request_options,
        )

    def derive_shared_secret(
        self, x_amz_target: XAmzTargetDeriveSharedSecretOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeriveSharedSecretErrorBody]:
        """Derives a shared secret using a key agreement algorithm. You must use an asymmetric NIST-standard elliptic
        curve (ECC) or SM2 (China Regions only) KMS key pair with a KeyUsage value of KEY_AGREEMENT to call
        DeriveSharedSecret. DeriveSharedSecret uses the Elliptic Curve Cryptography Cofactor Diffie-Hellman Primitive
        (ECDH) to establish a key agreement between two peers by deriving a shared secret from their elliptic curve
        public-private key pairs. You can use the raw shared secret that DeriveSharedSecret returns to derive a
        symmetric key that can encrypt and decrypt data that is sent between the two peers, or that can generate and
        verify HMACs. KMS recommends that you follow NIST recommendations for key derivation when using the raw shared
        secret to derive a symmetric key. The following workflow demonstrates how to establish key agreement over an
        insecure communication channel using DeriveSharedSecret. Alice calls CreateKey to create an asymmetric KMS key
        pair with a KeyUsage value of KEY_AGREEMENT. The asymmetric KMS key must use a NIST-standard elliptic curve
        (ECC) or SM2 (China Regions only) key spec. Bob creates an elliptic curve key pair. Bob can call CreateKey to
        create an asy

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeriveSharedSecret"),
            headers=[
                param[XAmzTargetDeriveSharedSecretOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=derive_shared_secret_error_mapper,
            request_options=request_options,
        )

    def encapsulate(
        self, x_amz_target: XAmzTargetEncapsulateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, EncapsulateErrorBody]:
        """Generates a shared secret and its encapsulated (ciphertext) form using the public key of an ML-KEM KMS key
        pair. Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in FIPS 203 on the NIST website, is a
        post-quantum algorithm for establishing a shared secret between two parties. For an example of how two parties
        establish a shared secret over an insecure channel using ML-KEM, see ML-KEM keys in KMS in the Key Management
        Service Developer Guide. The Encapsulate operation is not available in China Regions. The KMS key that you use
        for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key
        Management Service Developer Guide. Cross-account use: Yes. To perform this operation with a KMS key in a
        different Amazon Web Services account, specify the key ARN or alias ARN in the value of the KeyId parameter.
        Required permissions: kms:Encapsulate (key policy) Related operations: Decapsulate DeriveSharedSecret CreateKey
        GetPublicKey DescribeKey Eventual consistency: The KMS API follows an eventual consistency model. For more
        information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Encapsulate"),
            headers=[
                param[XAmzTargetEncapsulateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=encapsulate_error_mapper,
            request_options=request_options,
        )

    def encrypt(
        self, x_amz_target: XAmzTargetEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, EncryptErrorBody]:
        """Encrypts plaintext of up to 4,096 bytes using a KMS key. You can use a symmetric or asymmetric KMS key with a
        KeyUsage of ENCRYPT_DECRYPT. You can use this operation to encrypt small amounts of arbitrary data, such as a
        personal identifier or database password, or other sensitive information. You don't need to use the Encrypt
        operation to encrypt a data key. The GenerateDataKey and GenerateDataKeyPair operations return a plaintext data
        key and an encrypted copy of that data key. If you use a symmetric encryption KMS key, you can use an encryption
        context to add additional security to your encryption operation. If you specify an EncryptionContext when
        encrypting data, you must specify the same encryption context (a case-sensitive exact match) when decrypting the
        data. Otherwise, the request to decrypt fails with an InvalidCiphertextException. For more information, see
        Encryption Context in the Key Management Service Developer Guide. If you specify an asymmetric KMS key, you must
        also specify the encryption algorithm. The algorithm must be compatible with the KMS key spec. When you use an
        asymmetric KMS key to encrypt or reencrypt data, be sure to record the KMS key and encryption al

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Encrypt"),
            headers=[
                param[XAmzTargetEncryptOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=encrypt_error_mapper,
            request_options=request_options,
        )

    def generate_data_key(
        self, x_amz_target: XAmzTargetGenerateDataKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GenerateDataKeyErrorBody]:
        """Returns a unique symmetric data key for use outside of KMS. This operation returns a plaintext copy of the
        data key and a copy that is encrypted under a symmetric encryption KMS key that you specify. The bytes in the
        plaintext key are random; they are not related to the caller or the KMS key. You can use the plaintext key to
        encrypt your data outside of KMS and store the encrypted data key with the encrypted data. To generate a data
        key, specify the symmetric encryption KMS key that will be used to encrypt the data key. You cannot use an
        asymmetric KMS key to encrypt data keys. To get the type of your KMS key, use the DescribeKey operation. You
        must also specify the length of the data key. Use either the KeySpec or NumberOfBytes parameters (but not both).
        For 128-bit and 256-bit data keys, use the KeySpec parameter. To generate a 128-bit SM4 data key (China Regions
        only), specify a KeySpec value of AES_128 or a NumberOfBytes value of 16. The symmetric encryption key used in
        China Regions to encrypt your data key is an SM4 encryption key. To get only an encrypted copy of the data key,
        use GenerateDataKeyWithoutPlaintext. To generate an asymmetric data key pair, use the GenerateDataK

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateDataKey"),
            headers=[
                param[XAmzTargetGenerateDataKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=generate_data_key_error_mapper,
            request_options=request_options,
        )

    def re_encrypt(
        self, x_amz_target: XAmzTargetReEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReEncryptErrorBody]:
        """Decrypts ciphertext and then reencrypts it entirely within KMS. You can use this operation to change the KMS
        key under which data is encrypted, such as when you manually rotate a KMS key or change the KMS key that
        protects a ciphertext. You can also use it to reencrypt ciphertext under the same KMS key, such as to change the
        encryption context of a ciphertext. The ReEncrypt operation can decrypt ciphertext that was encrypted by using a
        KMS key in an KMS operation, such as Encrypt or GenerateDataKey. It can also decrypt ciphertext that was
        encrypted by using the public key of an asymmetric KMS key outside of KMS. However, it cannot decrypt ciphertext
        produced by other libraries, such as the Amazon Web Services Encryption SDK or Amazon S3 client-side encryption.
        These libraries return a ciphertext format that is incompatible with KMS. When you use the ReEncrypt operation,
        you need to provide information for the decrypt operation and the subsequent encrypt operation. If your
        ciphertext was encrypted under an asymmetric KMS key, you must use the SourceKeyId parameter to identify the KMS
        key that encrypted the ciphertext. You must also supply the encryption algorithm that was used. This

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReEncrypt"),
            headers=[
                param[XAmzTargetReEncryptOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=re_encrypt_error_mapper,
            request_options=request_options,
        )

    def sign(
        self, x_amz_target: XAmzTargetSignOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SignErrorBody]:
        """Creates a digital signature for a message or message digest by using the private key in an asymmetric signing
        KMS key. To verify the signature, use the Verify operation, or use the public key in the same asymmetric KMS key
        outside of KMS. For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service
        Developer Guide. Digital signatures are generated and verified by using asymmetric key pair, such as an RSA,
        ECC, or ML-DSA pair that is represented by an asymmetric KMS key. The key owner (or an authorized user) uses
        their private key to sign a message. Anyone with the public key can verify that the message was signed with that
        particular private key and that the message hasn't changed since it was signed. To use the Sign operation,
        provide the following information: Use the KeyId parameter to identify an asymmetric KMS key with a KeyUsage
        value of SIGN_VERIFY. To get the KeyUsage value of a KMS key, use the DescribeKey operation. The caller must
        have kms:Sign permission on the KMS key. Use the Message parameter to specify the message or message digest to
        sign. You can submit messages of up to 4096 bytes. To sign a larger message, generate a hash dige

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Sign"),
            headers=[param[XAmzTargetSignOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=sign_error_mapper,
            request_options=request_options,
        )

    def verify(
        self, x_amz_target: XAmzTargetVerifyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifyErrorBody]:
        """Verifies a digital signature that was generated by the Sign operation. Verification confirms that an
        authorized user signed the message with the specified KMS key and signing algorithm, and the message hasn't
        changed since it was signed. If the signature is verified, the value of the SignatureValid field in the response
        is True. If the signature verification fails, the Verify operation fails with an KMSInvalidSignatureException
        exception. A digital signature is generated by using the private key in an asymmetric KMS key. The signature is
        verified by using the public key in the same asymmetric KMS key. For information about asymmetric KMS keys, see
        Asymmetric KMS keys in the Key Management Service Developer Guide. To use the Verify operation, specify the same
        asymmetric KMS key, message, and signing algorithm that were used to produce the signature. The message type
        does not need to be the same as the one used for signing, but it must indicate whether the value of the Message
        parameter should be hashed as part of the verification process. You can also verify the digital signature by
        using the public key of the KMS key outside of KMS. Use the GetPublicKey operation to download the pu

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Verify"),
            headers=[
                param[XAmzTargetVerifyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=verify_error_mapper,
            request_options=request_options,
        )

    def verify_mac(
        self, x_amz_target: XAmzTargetVerifyMacOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifyMacErrorBody]:
        """Verifies the hash-based message authentication code (HMAC) for a specified message, HMAC KMS key, and MAC
        algorithm. To verify the HMAC, VerifyMac computes an HMAC using the message, HMAC KMS key, and MAC algorithm
        that you specify, and compares the computed HMAC to the HMAC that you specify. If the HMACs are identical, the
        verification succeeds; otherwise, it fails. Verification indicates that the message hasn't changed since the
        HMAC was calculated, and the specified key was used to generate and verify the HMAC. HMAC KMS keys and the HMAC
        algorithms that KMS uses conform to industry standards defined in RFC 2104. This operation is part of KMS
        support for HMAC KMS keys. For details, see HMAC keys in KMS in the Key Management Service Developer Guide. The
        KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS
        keys in the Key Management Service Developer Guide. Cross-account use: Yes. To perform this operation with a KMS
        key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the KeyId
        parameter. Required permissions: kms:VerifyMac (key policy) Related operations: GenerateMac Eventual cons

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#VerifyMac"),
            headers=[
                param[XAmzTargetVerifyMacOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=verify_mac_error_mapper,
            request_options=request_options,
        )


class AsyncCryptographicOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def decapsulate(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DecapsulateErrorBody]:
        """Recovers the shared secret that was encapsulated with the public key of an ML-KEM KMS key.
        Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in FIPS 203 on the NIST website, is a
        post-quantum algorithm for establishing a shared secret between two parties. For an example of how two parties
        establish a shared secret over an insecure channel using ML-KEM, see ML-KEM keys in KMS in the Key Management
        Service Developer Guide. The Decapsulate operation is not available in China Regions. Decapsulate returns the
        shared secret as a 32-byte value. You can use it directly as key material, or run it through a key derivation
        function to derive multiple keys and nonces. Decapsulate returns an InvalidCiphertextException when the length
        of the SharedSecretCiphertextBlob is inconsistent with the ML-KEM key spec. In all other cases, Decapsulate
        returns a 32-byte pseudo-random value. This is true even when the SharedSecretCiphertextBlob was created using a
        different ML-KEM key or altered from its original value. This behavior is a security feature called implicit
        rejection that helps protect against chosen-ciphertext attacks. Because a response does not indicate that the
        ciphertext

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Decapsulate"),
            headers=[
                param[XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=decapsulate_error_mapper,
            request_options=request_options,
        )

    async def decrypt(
        self, x_amz_target: XAmzTargetDecryptOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DecryptErrorBody]:
        """Decrypts ciphertext that was encrypted by a KMS key using any of the following operations: Encrypt
        GenerateDataKey GenerateDataKeyPair GenerateDataKeyWithoutPlaintext GenerateDataKeyPairWithoutPlaintext You can
        use this operation to decrypt ciphertext that was encrypted under a symmetric encryption KMS key or an
        asymmetric encryption KMS key. When the KMS key is asymmetric, you must specify the KMS key and the encryption
        algorithm that was used to encrypt the ciphertext. For information about asymmetric KMS keys, see Asymmetric KMS
        keys in the Key Management Service Developer Guide. The Decrypt operation also decrypts ciphertext that was
        encrypted outside of KMS by the public key in an KMS asymmetric KMS key. However, it cannot decrypt symmetric
        ciphertext produced by other libraries, such as the Amazon Web Services Encryption SDK or Amazon S3 client-side
        encryption. These libraries return a ciphertext format that is incompatible with KMS. If the ciphertext was
        encrypted under a symmetric encryption KMS key, the KeyId parameter is optional. KMS can get this information
        from metadata that it adds to the symmetric ciphertext blob. This feature adds durability to your implementation
        b

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Decrypt"),
            headers=[
                param[XAmzTargetDecryptOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=decrypt_error_mapper,
            request_options=request_options,
        )

    async def derive_shared_secret(
        self,
        x_amz_target: XAmzTargetDeriveSharedSecretOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeriveSharedSecretErrorBody]:
        """Derives a shared secret using a key agreement algorithm. You must use an asymmetric NIST-standard elliptic
        curve (ECC) or SM2 (China Regions only) KMS key pair with a KeyUsage value of KEY_AGREEMENT to call
        DeriveSharedSecret. DeriveSharedSecret uses the Elliptic Curve Cryptography Cofactor Diffie-Hellman Primitive
        (ECDH) to establish a key agreement between two peers by deriving a shared secret from their elliptic curve
        public-private key pairs. You can use the raw shared secret that DeriveSharedSecret returns to derive a
        symmetric key that can encrypt and decrypt data that is sent between the two peers, or that can generate and
        verify HMACs. KMS recommends that you follow NIST recommendations for key derivation when using the raw shared
        secret to derive a symmetric key. The following workflow demonstrates how to establish key agreement over an
        insecure communication channel using DeriveSharedSecret. Alice calls CreateKey to create an asymmetric KMS key
        pair with a KeyUsage value of KEY_AGREEMENT. The asymmetric KMS key must use a NIST-standard elliptic curve
        (ECC) or SM2 (China Regions only) key spec. Bob creates an elliptic curve key pair. Bob can call CreateKey to
        create an asy

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeriveSharedSecret"),
            headers=[
                param[XAmzTargetDeriveSharedSecretOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=derive_shared_secret_error_mapper,
            request_options=request_options,
        )

    async def encapsulate(
        self, x_amz_target: XAmzTargetEncapsulateOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, EncapsulateErrorBody]:
        """Generates a shared secret and its encapsulated (ciphertext) form using the public key of an ML-KEM KMS key
        pair. Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in FIPS 203 on the NIST website, is a
        post-quantum algorithm for establishing a shared secret between two parties. For an example of how two parties
        establish a shared secret over an insecure channel using ML-KEM, see ML-KEM keys in KMS in the Key Management
        Service Developer Guide. The Encapsulate operation is not available in China Regions. The KMS key that you use
        for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key
        Management Service Developer Guide. Cross-account use: Yes. To perform this operation with a KMS key in a
        different Amazon Web Services account, specify the key ARN or alias ARN in the value of the KeyId parameter.
        Required permissions: kms:Encapsulate (key policy) Related operations: Decapsulate DeriveSharedSecret CreateKey
        GetPublicKey DescribeKey Eventual consistency: The KMS API follows an eventual consistency model. For more
        information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Encapsulate"),
            headers=[
                param[XAmzTargetEncapsulateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=encapsulate_error_mapper,
            request_options=request_options,
        )

    async def encrypt(
        self, x_amz_target: XAmzTargetEncryptOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, EncryptErrorBody]:
        """Encrypts plaintext of up to 4,096 bytes using a KMS key. You can use a symmetric or asymmetric KMS key with a
        KeyUsage of ENCRYPT_DECRYPT. You can use this operation to encrypt small amounts of arbitrary data, such as a
        personal identifier or database password, or other sensitive information. You don't need to use the Encrypt
        operation to encrypt a data key. The GenerateDataKey and GenerateDataKeyPair operations return a plaintext data
        key and an encrypted copy of that data key. If you use a symmetric encryption KMS key, you can use an encryption
        context to add additional security to your encryption operation. If you specify an EncryptionContext when
        encrypting data, you must specify the same encryption context (a case-sensitive exact match) when decrypting the
        data. Otherwise, the request to decrypt fails with an InvalidCiphertextException. For more information, see
        Encryption Context in the Key Management Service Developer Guide. If you specify an asymmetric KMS key, you must
        also specify the encryption algorithm. The algorithm must be compatible with the KMS key spec. When you use an
        asymmetric KMS key to encrypt or reencrypt data, be sure to record the KMS key and encryption al

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Encrypt"),
            headers=[
                param[XAmzTargetEncryptOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=encrypt_error_mapper,
            request_options=request_options,
        )

    async def generate_data_key(
        self, x_amz_target: XAmzTargetGenerateDataKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GenerateDataKeyErrorBody]:
        """Returns a unique symmetric data key for use outside of KMS. This operation returns a plaintext copy of the
        data key and a copy that is encrypted under a symmetric encryption KMS key that you specify. The bytes in the
        plaintext key are random; they are not related to the caller or the KMS key. You can use the plaintext key to
        encrypt your data outside of KMS and store the encrypted data key with the encrypted data. To generate a data
        key, specify the symmetric encryption KMS key that will be used to encrypt the data key. You cannot use an
        asymmetric KMS key to encrypt data keys. To get the type of your KMS key, use the DescribeKey operation. You
        must also specify the length of the data key. Use either the KeySpec or NumberOfBytes parameters (but not both).
        For 128-bit and 256-bit data keys, use the KeySpec parameter. To generate a 128-bit SM4 data key (China Regions
        only), specify a KeySpec value of AES_128 or a NumberOfBytes value of 16. The symmetric encryption key used in
        China Regions to encrypt your data key is an SM4 encryption key. To get only an encrypted copy of the data key,
        use GenerateDataKeyWithoutPlaintext. To generate an asymmetric data key pair, use the GenerateDataK

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateDataKey"),
            headers=[
                param[XAmzTargetGenerateDataKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=generate_data_key_error_mapper,
            request_options=request_options,
        )

    async def re_encrypt(
        self, x_amz_target: XAmzTargetReEncryptOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReEncryptErrorBody]:
        """Decrypts ciphertext and then reencrypts it entirely within KMS. You can use this operation to change the KMS
        key under which data is encrypted, such as when you manually rotate a KMS key or change the KMS key that
        protects a ciphertext. You can also use it to reencrypt ciphertext under the same KMS key, such as to change the
        encryption context of a ciphertext. The ReEncrypt operation can decrypt ciphertext that was encrypted by using a
        KMS key in an KMS operation, such as Encrypt or GenerateDataKey. It can also decrypt ciphertext that was
        encrypted by using the public key of an asymmetric KMS key outside of KMS. However, it cannot decrypt ciphertext
        produced by other libraries, such as the Amazon Web Services Encryption SDK or Amazon S3 client-side encryption.
        These libraries return a ciphertext format that is incompatible with KMS. When you use the ReEncrypt operation,
        you need to provide information for the decrypt operation and the subsequent encrypt operation. If your
        ciphertext was encrypted under an asymmetric KMS key, you must use the SourceKeyId parameter to identify the KMS
        key that encrypted the ciphertext. You must also supply the encryption algorithm that was used. This

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReEncrypt"),
            headers=[
                param[XAmzTargetReEncryptOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=re_encrypt_error_mapper,
            request_options=request_options,
        )

    async def sign(
        self, x_amz_target: XAmzTargetSignOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, SignErrorBody]:
        """Creates a digital signature for a message or message digest by using the private key in an asymmetric signing
        KMS key. To verify the signature, use the Verify operation, or use the public key in the same asymmetric KMS key
        outside of KMS. For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service
        Developer Guide. Digital signatures are generated and verified by using asymmetric key pair, such as an RSA,
        ECC, or ML-DSA pair that is represented by an asymmetric KMS key. The key owner (or an authorized user) uses
        their private key to sign a message. Anyone with the public key can verify that the message was signed with that
        particular private key and that the message hasn't changed since it was signed. To use the Sign operation,
        provide the following information: Use the KeyId parameter to identify an asymmetric KMS key with a KeyUsage
        value of SIGN_VERIFY. To get the KeyUsage value of a KMS key, use the DescribeKey operation. The caller must
        have kms:Sign permission on the KMS key. Use the Message parameter to specify the message or message digest to
        sign. You can submit messages of up to 4096 bytes. To sign a larger message, generate a hash dige

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Sign"),
            headers=[param[XAmzTargetSignOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=sign_error_mapper,
            request_options=request_options,
        )

    async def verify(
        self, x_amz_target: XAmzTargetVerifyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifyErrorBody]:
        """Verifies a digital signature that was generated by the Sign operation. Verification confirms that an
        authorized user signed the message with the specified KMS key and signing algorithm, and the message hasn't
        changed since it was signed. If the signature is verified, the value of the SignatureValid field in the response
        is True. If the signature verification fails, the Verify operation fails with an KMSInvalidSignatureException
        exception. A digital signature is generated by using the private key in an asymmetric KMS key. The signature is
        verified by using the public key in the same asymmetric KMS key. For information about asymmetric KMS keys, see
        Asymmetric KMS keys in the Key Management Service Developer Guide. To use the Verify operation, specify the same
        asymmetric KMS key, message, and signing algorithm that were used to produce the signature. The message type
        does not need to be the same as the one used for signing, but it must indicate whether the value of the Message
        parameter should be hashed as part of the verification process. You can also verify the digital signature by
        using the public key of the KMS key outside of KMS. Use the GetPublicKey operation to download the pu

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Verify"),
            headers=[
                param[XAmzTargetVerifyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=verify_error_mapper,
            request_options=request_options,
        )

    async def verify_mac(
        self, x_amz_target: XAmzTargetVerifyMacOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifyMacErrorBody]:
        """Verifies the hash-based message authentication code (HMAC) for a specified message, HMAC KMS key, and MAC
        algorithm. To verify the HMAC, VerifyMac computes an HMAC using the message, HMAC KMS key, and MAC algorithm
        that you specify, and compares the computed HMAC to the HMAC that you specify. If the HMACs are identical, the
        verification succeeds; otherwise, it fails. Verification indicates that the message hasn't changed since the
        HMAC was calculated, and the specified key was used to generate and verify the HMAC. HMAC KMS keys and the HMAC
        algorithms that KMS uses conform to industry standards defined in RFC 2104. This operation is part of KMS
        support for HMAC KMS keys. For details, see HMAC keys in KMS in the Key Management Service Developer Guide. The
        KMS key that you use for this operation must be in a compatible key state. For details, see Key states of KMS
        keys in the Key Management Service Developer Guide. Cross-account use: Yes. To perform this operation with a KMS
        key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the KeyId
        parameter. Required permissions: kms:VerifyMac (key policy) Related operations: GenerateMac Eventual cons

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#VerifyMac"),
            headers=[
                param[XAmzTargetVerifyMacOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=verify_mac_error_mapper,
            request_options=request_options,
        )
