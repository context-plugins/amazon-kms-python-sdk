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
from ..errors.cancel_key_deletion_error import CancelKeyDeletionErrorBody, cancel_key_deletion_error_mapper
from ..errors.decapsulate2_error import Decapsulate2ErrorBody, decapsulate2_error_mapper
from ..errors.decrypt2_error import Decrypt2ErrorBody, decrypt2_error_mapper
from ..errors.delete_imported_key_material_error import (
    DeleteImportedKeyMaterialErrorBody,
    delete_imported_key_material_error_mapper,
)
from ..errors.derive_shared_secret2_error import DeriveSharedSecret2ErrorBody, derive_shared_secret2_error_mapper
from ..errors.encapsulate2_error import Encapsulate2ErrorBody, encapsulate2_error_mapper
from ..errors.encrypt2_error import Encrypt2ErrorBody, encrypt2_error_mapper
from ..errors.generate_data_key2_error import GenerateDataKey2ErrorBody, generate_data_key2_error_mapper
from ..errors.generate_data_key_pair_error import GenerateDataKeyPairErrorBody, generate_data_key_pair_error_mapper
from ..errors.generate_data_key_pair_without_plaintext_error import (
    GenerateDataKeyPairWithoutPlaintextErrorBody,
    generate_data_key_pair_without_plaintext_error_mapper,
)
from ..errors.generate_data_key_without_plaintext_error import (
    GenerateDataKeyWithoutPlaintextErrorBody,
    generate_data_key_without_plaintext_error_mapper,
)
from ..errors.generate_mac_error import GenerateMacErrorBody, generate_mac_error_mapper
from ..errors.generate_random_error import GenerateRandomErrorBody, generate_random_error_mapper
from ..errors.get_key_last_usage_error import GetKeyLastUsageErrorBody, get_key_last_usage_error_mapper
from ..errors.get_key_rotation_status_error import GetKeyRotationStatusErrorBody, get_key_rotation_status_error_mapper
from ..errors.get_parameters_for_import_error import (
    GetParametersForImportErrorBody,
    get_parameters_for_import_error_mapper,
)
from ..errors.get_public_key_error import GetPublicKeyErrorBody, get_public_key_error_mapper
from ..errors.import_key_material_error import ImportKeyMaterialErrorBody, import_key_material_error_mapper
from ..errors.list_aliases_error import ListAliasesErrorBody, list_aliases_error_mapper
from ..errors.list_resource_tags_error import ListResourceTagsErrorBody, list_resource_tags_error_mapper
from ..errors.list_retirable_grants_error import ListRetirableGrantsErrorBody, list_retirable_grants_error_mapper
from ..errors.re_encrypt2_error import ReEncrypt2ErrorBody, re_encrypt2_error_mapper
from ..errors.schedule_key_deletion2_error import ScheduleKeyDeletion2ErrorBody, schedule_key_deletion2_error_mapper
from ..errors.sign2_error import Sign2ErrorBody, sign2_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_key_description_error import UpdateKeyDescriptionErrorBody, update_key_description_error_mapper
from ..errors.update_primary_region_error import UpdatePrimaryRegionErrorBody, update_primary_region_error_mapper
from ..errors.verify2_error import Verify2ErrorBody, verify2_error_mapper
from ..errors.verify_mac2_error import VerifyMac2ErrorBody, verify_mac2_error_mapper
from ..models.enums.x_amz_target_aws_key_management_service_cryptographic_operations_api import (
    XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr,
)
from ..models.enums.x_amz_target_cancel_key_deletion import XAmzTargetCancelKeyDeletionOrStr
from ..models.enums.x_amz_target_decrypt import XAmzTargetDecryptOrStr
from ..models.enums.x_amz_target_delete_imported_key_material import XAmzTargetDeleteImportedKeyMaterialOrStr
from ..models.enums.x_amz_target_derive_shared_secret import XAmzTargetDeriveSharedSecretOrStr
from ..models.enums.x_amz_target_encapsulate import XAmzTargetEncapsulateOrStr
from ..models.enums.x_amz_target_encrypt import XAmzTargetEncryptOrStr
from ..models.enums.x_amz_target_generate_data_key import XAmzTargetGenerateDataKeyOrStr
from ..models.enums.x_amz_target_generate_data_key_pair import XAmzTargetGenerateDataKeyPairOrStr
from ..models.enums.x_amz_target_generate_data_key_pair_without_plaintext import (
    XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr,
)
from ..models.enums.x_amz_target_generate_data_key_without_plaintext import (
    XAmzTargetGenerateDataKeyWithoutPlaintextOrStr,
)
from ..models.enums.x_amz_target_generate_mac import XAmzTargetGenerateMacOrStr
from ..models.enums.x_amz_target_generate_random import XAmzTargetGenerateRandomOrStr
from ..models.enums.x_amz_target_get_key_last_usage import XAmzTargetGetKeyLastUsageOrStr
from ..models.enums.x_amz_target_get_key_rotation_status import XAmzTargetGetKeyRotationStatusOrStr
from ..models.enums.x_amz_target_get_parameters_for_import import XAmzTargetGetParametersForImportOrStr
from ..models.enums.x_amz_target_get_public_key import XAmzTargetGetPublicKeyOrStr
from ..models.enums.x_amz_target_import_key_material import XAmzTargetImportKeyMaterialOrStr
from ..models.enums.x_amz_target_list_aliases import XAmzTargetListAliasesOrStr
from ..models.enums.x_amz_target_list_resource_tags import XAmzTargetListResourceTagsOrStr
from ..models.enums.x_amz_target_list_retirable_grants import XAmzTargetListRetirableGrantsOrStr
from ..models.enums.x_amz_target_re_encrypt import XAmzTargetReEncryptOrStr
from ..models.enums.x_amz_target_schedule_key_deletion import XAmzTargetScheduleKeyDeletionOrStr
from ..models.enums.x_amz_target_sign import XAmzTargetSignOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_key_description import XAmzTargetUpdateKeyDescriptionOrStr
from ..models.enums.x_amz_target_update_primary_region import XAmzTargetUpdatePrimaryRegionOrStr
from ..models.enums.x_amz_target_verify import XAmzTargetVerifyOrStr
from ..models.enums.x_amz_target_verify_mac import XAmzTargetVerifyMacOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def cancel_key_deletion(
        self, x_amz_target: XAmzTargetCancelKeyDeletionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Cancels the deletion of a KMS key. When this operation succeeds, the key state of the KMS key is Disabled. To
        enable the KMS key, use EnableKey. For more information about scheduling and canceling deletion of a KMS key,
        see Deleting KMS keys in the Key Management Service Developer Guide. The KMS key that you use for this operation
        must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service
        Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web
        Services account. Required permissions: kms:CancelKeyDeletion (key policy) Related operations:
        ScheduleKeyDeletion Eventual consistency: The KMS API follows an eventual consistency model. For more
        information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_key_deletion(x_amz_target, request_options=request_options))

    def decapsulate2(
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
        return unwrap(self._with_raw_response.decapsulate2(x_amz_target, request_options=request_options))

    def decrypt2(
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
        return unwrap(self._with_raw_response.decrypt2(x_amz_target, request_options=request_options))

    def delete_imported_key_material(
        self,
        x_amz_target: XAmzTargetDeleteImportedKeyMaterialOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes key material that was previously imported. This operation makes the specified KMS key temporarily
        unusable. To restore the usability of the KMS key, reimport the same key material. For more information about
        importing key material into KMS, see Importing Key Material in the Key Management Service Developer Guide. When
        the specified KMS key is in the PendingDeletion state, this operation does not change the KMS key's state.
        Otherwise, it changes the KMS key's state to PendingImport. Considerations for multi-Region symmetric encryption
        keys When you delete the key material of a primary Region key that is in PENDING_ROTATION or
        PENDING_MULTI_REGION_IMPORT_AND_ROTATIONstate, you'll also be deleting the key materials for the replica Region
        keys. If you delete any key material of a replica Region key, the primary Region key and other replica Region
        keys remain unchanged. The KMS key that you use for this operation must be in a compatible key state. For
        details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You
        cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions:
        kms:DeleteIm

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; UnsupportedOperationException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_imported_key_material(x_amz_target, request_options=request_options)
        )

    def derive_shared_secret2(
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
        return unwrap(self._with_raw_response.derive_shared_secret2(x_amz_target, request_options=request_options))

    def encapsulate2(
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
        return unwrap(self._with_raw_response.encapsulate2(x_amz_target, request_options=request_options))

    def encrypt2(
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
        return unwrap(self._with_raw_response.encrypt2(x_amz_target, request_options=request_options))

    def generate_data_key2(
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
        return unwrap(self._with_raw_response.generate_data_key2(x_amz_target, request_options=request_options))

    def generate_data_key_pair(
        self, x_amz_target: XAmzTargetGenerateDataKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a unique asymmetric data key pair for use outside of KMS. This operation returns a plaintext public
        key, a plaintext private key, and a copy of the private key that is encrypted under the symmetric encryption KMS
        key you specify. You can use the data key pair to perform asymmetric cryptography and implement digital
        signatures outside of KMS. The bytes in the keys are random; they are not related to the caller or to the KMS
        key that is used to encrypt the private key. You can use the public key that GenerateDataKeyPair returns to
        encrypt data or verify a signature outside of KMS. Then, store the encrypted private key with the data. When you
        are ready to decrypt data or sign a message, you can use the Decrypt operation to decrypt the encrypted private
        key. To generate a data key pair, you must specify a symmetric encryption KMS key to encrypt the private key in
        a data key pair. You cannot use an asymmetric KMS key or a KMS key in a custom key store. To get the type and
        origin of your KMS key, use the DescribeKey operation. Use the KeyPairSpec parameter to choose an RSA or
        Elliptic Curve (ECC) data key pair. In China Regions, you can also choose an SM2 data key pair. KMS recom

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException; UnsupportedOperationException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.generate_data_key_pair(x_amz_target, request_options=request_options))

    def generate_data_key_pair_without_plaintext(
        self,
        x_amz_target: XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a unique asymmetric data key pair for use outside of KMS. This operation returns a plaintext public
        key and a copy of the private key that is encrypted under the symmetric encryption KMS key you specify. Unlike
        GenerateDataKeyPair, this operation does not return a plaintext private key. The bytes in the keys are random;
        they are not related to the caller or to the KMS key that is used to encrypt the private key. You can use the
        public key that GenerateDataKeyPairWithoutPlaintext returns to encrypt data or verify a signature outside of
        KMS. Then, store the encrypted private key with the data. When you are ready to decrypt data or sign a message,
        you can use the Decrypt operation to decrypt the encrypted private key. To generate a data key pair, you must
        specify a symmetric encryption KMS key to encrypt the private key in a data key pair. You cannot use an
        asymmetric KMS key or a KMS key in a custom key store. To get the type and origin of your KMS key, use the
        DescribeKey operation. Use the KeyPairSpec parameter to choose an RSA or Elliptic Curve (ECC) data key pair. In
        China Regions, you can also choose an SM2 data key pair. KMS recommends that you use ECC key pairs for sig

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException; UnsupportedOperationException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.generate_data_key_pair_without_plaintext(
                x_amz_target, request_options=request_options
            ),
        )

    def generate_data_key_without_plaintext(
        self,
        x_amz_target: XAmzTargetGenerateDataKeyWithoutPlaintextOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a unique symmetric data key for use outside of KMS. This operation returns a data key that is
        encrypted under a symmetric encryption KMS key that you specify. The bytes in the key are random; they are not
        related to the caller or to the KMS key. GenerateDataKeyWithoutPlaintext is identical to the GenerateDataKey
        operation except that it does not return a plaintext copy of the data key. This operation is useful for systems
        that need to encrypt data at some point, but not immediately. When you need to encrypt the data, you call the
        Decrypt operation on the encrypted copy of the key. It's also useful in distributed systems with different
        levels of trust. For example, you might store encrypted data in containers. One component of your system creates
        new containers and stores an encrypted data key with each container. Then, a different component puts the data
        into the containers. That component first decrypts the data key, uses the plaintext data key to encrypt data,
        puts the encrypted data into the container, and then destroys the plaintext data key. In this system, the
        component that creates the containers never sees the plaintext data key. To request an asymmetric data key pa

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
        return unwrap(
            self._with_raw_response.generate_data_key_without_plaintext(x_amz_target, request_options=request_options)
        )

    def generate_mac(
        self, x_amz_target: XAmzTargetGenerateMacOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Generates a hash-based message authentication code (HMAC) for a message using an HMAC KMS key and a MAC
        algorithm that the key supports. HMAC KMS keys and the HMAC algorithms that KMS uses conform to industry
        standards defined in RFC 2104. You can use value that GenerateMac returns in the VerifyMac operation to
        demonstrate that the original message has not changed. Also, because a secret key is used to create the hash,
        you can verify that the party that generated the hash has the required secret key. You can also use the raw
        result to implement HMAC-based algorithms such as key derivation functions. This operation is part of KMS
        support for HMAC KMS keys. For details, see HMAC keys in KMS in the Key Management Service Developer Guide .
        Best practices recommend that you limit the time during which any signing mechanism, including an HMAC, is
        effective. This deters an attack where the actor uses a signed message to establish validity repeatedly or long
        after the message is superseded. HMAC tags do not include a timestamp, but you can include a timestamp in the
        token or message to help you detect when its time to refresh the HMAC. The KMS key that you use for this
        operation must be in

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledException; KMSInvalidStateException DryRunOperationException InvalidGrantTokenException;
                InvalidKeyUsageException KeyUnavailableException; KMSInternalException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.generate_mac(x_amz_target, request_options=request_options))

    def generate_random(
        self, x_amz_target: XAmzTargetGenerateRandomOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a random byte string that is cryptographically secure. You must use the NumberOfBytes parameter to
        specify the length of the random byte string. There is no default value for string length. By default, the
        random byte string is generated in KMS. To generate the byte string in the CloudHSM cluster associated with an
        CloudHSM key store, use the CustomKeyStoreId parameter. GenerateRandom also supports Amazon Web Services Nitro
        Enclaves, which provide an isolated compute environment in Amazon EC2. To call GenerateRandom for a Nitro
        enclave or NitroTPM, use the Amazon Web Services Nitro Enclaves SDK or any Amazon Web Services SDK. Use the
        Recipient parameter to provide the attestation document for the attested environment. Instead of plaintext
        bytes, the response includes the plaintext bytes encrypted under the public key from the attestation document
        (CiphertextForRecipient). For information about the interaction between KMS and Amazon Web Services Nitro
        Enclaves or Amazon Web Services NitroTPM, see Cryptographic attestation support in KMS in the Key Management
        Service Developer Guide. For more information about entropy and random number generation, see Entropy and random
        numbe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CustomKeyStoreInvalidStateException; CustomKeyStoreNotFoundException;
                UnsupportedOperationException DependencyTimeoutException KMSInternalException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.generate_random(x_amz_target, request_options=request_options))

    def get_key_last_usage(
        self, x_amz_target: XAmzTargetGetKeyLastUsageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns usage information about the last successful cryptographic operation performed with a specified KMS
        key, including the operation type, timestamp, and associated CloudTrail event ID. The TrackingStartDate in the
        GetKeyLastUsage response indicates the date from which KMS began recording cryptographic activity for a given
        key. Use this value together with KeyCreationDate to understand the key's usage history: If the KeyLastUsage
        response element is present, the key has been used for a successful cryptographic operation since the
        TrackingStartDate. The response includes the operation type, timestamp, and associated CloudTrail event ID. If
        the KeyLastUsage response element is empty and KeyCreationDate is on or after TrackingStartDate, the key has not
        been used for a successful cryptographic operation since it was created. If the KeyLastUsage response element is
        empty and KeyCreationDate is before TrackingStartDate, there is no record of the key being used for a successful
        cryptographic operation since the TrackingStartDate. However, the key may have been used before tracking began.
        To determine whether the key was used before the TrackingStartDate, examine your past CloudTrail lo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_key_last_usage(x_amz_target, request_options=request_options))

    def get_key_rotation_status(
        self, x_amz_target: XAmzTargetGetKeyRotationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides detailed information about the rotation status for a KMS key, including whether automatic rotation
        of the key material is enabled for the specified KMS key, the rotation period, and the next scheduled rotation
        date. Automatic key rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic
        rotation of asymmetric KMS keys, HMAC KMS keys, KMS keys with imported key material, or KMS keys in a custom key
        store. To enable or disable automatic rotation of a set of related multi-Region keys, set the property on the
        primary key. You can enable (EnableKeyRotation) and disable automatic rotation (DisableKeyRotation) of the key
        material in customer managed KMS keys. Key material rotation of Amazon Web Services managed KMS keys is not
        configurable. KMS always rotates the key material in Amazon Web Services managed KMS keys every year. The key
        rotation status for Amazon Web Services managed KMS keys is always true. You can perform on-demand
        (RotateKeyOnDemand) rotation of the key material in customer managed KMS keys, regardless of whether or not
        automatic key rotation is enabled. You can use GetKeyRotationStatus to identify the date and time that an in
        prog

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; UnsupportedOperationException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_key_rotation_status(x_amz_target, request_options=request_options))

    def get_parameters_for_import(
        self,
        x_amz_target: XAmzTargetGetParametersForImportOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the public key and an import token you need to import or reimport key material for a KMS key. By
        default, KMS keys are created with key material that KMS generates. This operation supports Importing key
        material, an advanced feature that lets you generate and import the cryptographic key material for a KMS key.
        Before calling GetParametersForImport, use the CreateKey operation with an Origin value of EXTERNAL to create a
        KMS key with no key material. You can import key material for a symmetric encryption KMS key, HMAC KMS key,
        asymmetric encryption KMS key, or asymmetric signing KMS key. You can also import key material into a
        multi-Region key of any supported type. However, you can't import key material into a KMS key in a custom key
        store. You can also use GetParametersForImport to get a public key and import token to reimport the original key
        material into a KMS key whose key material expired or was deleted. GetParametersForImport returns the items that
        you need to import your key material. The public key (or "wrapping key") of an RSA key pair that KMS generates.
        You will use this public key to encrypt ("wrap") your key material while it's in transit to KMS. A import tok

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; UnsupportedOperationException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_parameters_for_import(x_amz_target, request_options=request_options))

    def get_public_key(
        self, x_amz_target: XAmzTargetGetPublicKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the public key of an asymmetric KMS key. Unlike the private key of a asymmetric KMS key, which never
        leaves KMS unencrypted, callers with kms:GetPublicKey permission can download the public key of an asymmetric
        KMS key. You can share the public key to allow others to encrypt messages and verify signatures outside of KMS.
        For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service Developer
        Guide. You do not need to download the public key. Instead, you can use the public key within KMS by calling the
        Encrypt, ReEncrypt, or Verify operations with the identifier of an asymmetric KMS key. When you use the public
        key within KMS, you benefit from the authentication, authorization, and logging that are part of every KMS
        operation. You also reduce of risk of encrypting data that cannot be decrypted. These features are not effective
        outside of KMS. To help you use the public key safely outside of KMS, GetPublicKey returns important information
        about the public key in the response, including: KeySpec: The type of key material in the public key, such as
        RSA_4096 or ECC_NIST_P521. KeyUsage: Whether the key is used for encryption, signing, or derivi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException InvalidArnException;
                InvalidGrantTokenException; InvalidKeyUsageException; UnsupportedOperationException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_public_key(x_amz_target, request_options=request_options))

    def import_key_material(
        self, x_amz_target: XAmzTargetImportKeyMaterialOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Imports or reimports key material into an existing KMS key that was created without key material. You can
        also use this operation to set or update the expiration model and expiration date of the imported key material.
        By default, KMS creates KMS keys with key material that it generates. You can also generate and import your own
        key material. For more information about importing key material, see Importing key material. For asymmetric and
        HMAC keys, you cannot change the key material after the initial import. You can import multiple key materials
        into symmetric encryption keys and rotate the key material on demand using RotateKeyOnDemand. You can import new
        key materials into multi-Region symmetric encryption keys. To do so, you must import the new key material into
        the primary Region key. Then you can import the same key materials into the replica Region keys. You cannot
        directly import new key material into the replica Region keys. To import new key material for a multi-Region
        symmetric key, you’ll need to complete the following: Call ImportKeyMaterial on the primary Region key with the
        ImportTypeset to NEW_KEY_MATERIAL. Call ImportKeyMaterial on the replica Region key with the Im

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException ExpiredImportTokenException; IncorrectKeyMaterialException;
                InvalidArnException; InvalidCiphertextException; InvalidImportTokenException;
                UnsupportedOperationException KMSInternalException KMSInvalidStateException NotFoundException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.import_key_material(x_amz_target, request_options=request_options))

    def list_aliases(
        self, x_amz_target: XAmzTargetListAliasesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of aliases in the caller's Amazon Web Services account and region. For more information about
        aliases, see CreateAlias. By default, the ListAliases operation returns all aliases in the account and region.
        To get only the aliases associated with a particular KMS key, use the KeyId parameter. The ListAliases response
        can include aliases that you created and associated with your customer managed keys, and aliases that Amazon Web
        Services created and associated with Amazon Web Services managed keys in your account. You can recognize Amazon
        Web Services aliases because their names have the format aws/, such as aws/dynamodb. The response might also
        include aliases that have no TargetKeyId field. These are predefined aliases that Amazon Web Services has
        created but has not yet associated with a KMS key. Aliases that Amazon Web Services creates in your account,
        including predefined aliases, do not count against your KMS aliases quota. Cross-account use: No. ListAliases
        does not return aliases in other Amazon Web Services accounts. Required permissions: kms:ListAliases (IAM
        policy) For details, see Controlling access to aliases in the Key Management Service Developer Guide. Rela

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; InvalidMarkerException KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_aliases(x_amz_target, request_options=request_options))

    def list_resource_tags(
        self, x_amz_target: XAmzTargetListResourceTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns all tags on the specified KMS key. For general information about tags, including the format and
        syntax, see Tagging Amazon Web Services resources in the Amazon Web Services General Reference. For information
        about using tags in KMS, see Tags in KMS. Cross-account use: No. You cannot perform this operation on a KMS key
        in a different Amazon Web Services account. Required permissions: kms:ListResourceTags (key policy) Related
        operations: CreateKey ReplicateKey TagResource UntagResource Eventual consistency: The KMS API follows an
        eventual consistency model. For more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArnException; InvalidMarkerException KMSInternalException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_resource_tags(x_amz_target, request_options=request_options))

    def list_retirable_grants(
        self, x_amz_target: XAmzTargetListRetirableGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about all grants in the Amazon Web Services account and Region that have the specified
        retiring principal or retiring service principal. You can specify any principal in your Amazon Web Services
        account. The grants that are returned include grants for KMS keys in your Amazon Web Services account and other
        Amazon Web Services accounts. You might use this operation to determine which grants you may retire. To retire a
        grant, use the RetireGrant operation. For detailed information about grants, including grant terminology, see
        Grants in KMS in the Key Management Service Developer Guide . For examples of creating grants in several
        programming languages, see Use CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: You must
        specify a principal in your Amazon Web Services account. This operation returns a list of grants where the
        retiring principal specified in the ListRetirableGrants request is the same retiring principal on the grant.
        This can include grants on KMS keys owned by other Amazon Web Services accounts, but you do not need
        kms:ListRetirableGrants permission (or any other additional permission) in any Amazon Web Services account other
        than

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; InvalidMarkerException KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_retirable_grants(x_amz_target, request_options=request_options))

    def re_encrypt2(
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
        return unwrap(self._with_raw_response.re_encrypt2(x_amz_target, request_options=request_options))

    def schedule_key_deletion2(
        self, x_amz_target: XAmzTargetScheduleKeyDeletionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Schedules the deletion of a KMS key. By default, KMS applies a waiting period of 30 days, but you can specify
        a waiting period of 7-30 days. When this operation is successful, the key state of the KMS key changes to
        PendingDeletion and the key can't be used in any cryptographic operations. It remains in this state for the
        duration of the waiting period. Before the waiting period ends, you can use CancelKeyDeletion to cancel the
        deletion of the KMS key. After the waiting period ends, KMS deletes the KMS key, its key material, and all KMS
        data associated with it, including all aliases that refer to it. Deleting a KMS key is a destructive and
        potentially dangerous operation. When a KMS key is deleted, all data that was encrypted under the KMS key is
        unrecoverable. (The only exception is a multi-Region replica key, or an asymmetric or HMAC KMS key with imported
        key material.) To prevent the use of a KMS key without deleting it, use DisableKey. You can schedule the
        deletion of a multi-Region primary key and its replica keys at any time. However, KMS will not delete a
        multi-Region primary key with existing replica keys. If you schedule the deletion of a primary key with
        replicas, its key

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.schedule_key_deletion2(x_amz_target, request_options=request_options))

    def sign2(self, x_amz_target: XAmzTargetSignOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None:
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
        return unwrap(self._with_raw_response.sign2(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds or edits tags on a customer managed key. Tagging or untagging a KMS key can allow or deny permission to
        the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide. Each tag consists of a
        tag key and a tag value, both of which are case-sensitive strings. The tag value can be an empty (null) string.
        To add a tag, specify a new tag key and a tag value. To edit a tag, specify an existing tag key and a new tag
        value. You can use this operation to tag a customer managed key, but you cannot tag an Amazon Web Services
        managed key, an Amazon Web Services owned key, a custom key store, or an alias. You can also add tags to a KMS
        key while creating it (CreateKey) or replicating it (ReplicateKey). For information about using tags in KMS, see
        Tagging keys. For general information about tags, including the format and syntax, see Tagging Amazon Web
        Services resources in the Amazon Web Services General Reference. The KMS key that you use for this operation
        must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service
        Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Ama

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArnException; LimitExceededException; TagException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes tags from a customer managed key. To delete a tag, specify the tag key and the KMS key. Tagging or
        untagging a KMS key can allow or deny permission to the KMS key. For details, see ABAC for KMS in the Key
        Management Service Developer Guide. When it succeeds, the UntagResource operation doesn't return any output.
        Also, if the specified tag key isn't found on the KMS key, it doesn't throw an exception or return a response.
        To confirm that the operation worked, use the ListResourceTags operation. For information about using tags in
        KMS, see Tagging keys. For general information about tags, including the format and syntax, see Tagging Amazon
        Web Services resources in the Amazon Web Services General Reference. The KMS key that you use for this operation
        must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service
        Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web
        Services account. Required permissions: kms:UntagResource (key policy) Related operations CreateKey
        ListResourceTags ReplicateKey TagResource Eventual consistency: The KMS API follows an eventual consistency
        model.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArnException; TagException KMSInternalException KMSInvalidStateException NotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_key_description(
        self, x_amz_target: XAmzTargetUpdateKeyDescriptionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the description of a KMS key. To see the description of a KMS key, use DescribeKey. The KMS key that
        you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key
        Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a
        different Amazon Web Services account. Required permissions: kms:UpdateKeyDescription (key policy) Related
        operations CreateKey DescribeKey Eventual consistency: The KMS API follows an eventual consistency model. For
        more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_key_description(x_amz_target, request_options=request_options))

    def update_primary_region(
        self, x_amz_target: XAmzTargetUpdatePrimaryRegionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Changes the primary key of a multi-Region key. This operation changes the replica key in the specified Region
        to a primary key and changes the former primary key to a replica key. For example, suppose you have a primary
        key in us-east-1 and a replica key in eu-west-2. If you run UpdatePrimaryRegion with a PrimaryRegion value of
        eu-west-2, the primary key is now the key in eu-west-2, and the key in us-east-1 becomes a replica key. For
        details, see Change the primary key in a set of multi-Region keys in the Key Management Service Developer Guide.
        This operation supports multi-Region keys, an KMS feature that lets you create multiple interoperable KMS keys
        in different Amazon Web Services Regions. Because these KMS keys have the same key ID, key material, and other
        metadata, you can use them interchangeably to encrypt data in one Amazon Web Services Region and decrypt it in a
        different Amazon Web Services Region without re-encrypting the data or making a cross-Region call. For more
        information about multi-Region keys, see Multi-Region keys in KMS in the Key Management Service Developer Guide.
        The primary key of a multi-Region key is the source for properties that are always shared by

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledException; KMSInvalidStateException InvalidArnException; UnsupportedOperationException
                KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_primary_region(x_amz_target, request_options=request_options))

    def verify2(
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
        return unwrap(self._with_raw_response.verify2(x_amz_target, request_options=request_options))

    def verify_mac2(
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
        return unwrap(self._with_raw_response.verify_mac2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def cancel_key_deletion(
        self,
        x_amz_target: XAmzTargetCancelKeyDeletionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the deletion of a KMS key. When this operation succeeds, the key state of the KMS key is Disabled. To
        enable the KMS key, use EnableKey. For more information about scheduling and canceling deletion of a KMS key,
        see Deleting KMS keys in the Key Management Service Developer Guide. The KMS key that you use for this operation
        must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service
        Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web
        Services account. Required permissions: kms:CancelKeyDeletion (key policy) Related operations:
        ScheduleKeyDeletion Eventual consistency: The KMS API follows an eventual consistency model. For more
        information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.cancel_key_deletion(x_amz_target, request_options=request_options))

    async def decapsulate2(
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
        return unwrap(await self._with_raw_response.decapsulate2(x_amz_target, request_options=request_options))

    async def decrypt2(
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
        return unwrap(await self._with_raw_response.decrypt2(x_amz_target, request_options=request_options))

    async def delete_imported_key_material(
        self,
        x_amz_target: XAmzTargetDeleteImportedKeyMaterialOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes key material that was previously imported. This operation makes the specified KMS key temporarily
        unusable. To restore the usability of the KMS key, reimport the same key material. For more information about
        importing key material into KMS, see Importing Key Material in the Key Management Service Developer Guide. When
        the specified KMS key is in the PendingDeletion state, this operation does not change the KMS key's state.
        Otherwise, it changes the KMS key's state to PendingImport. Considerations for multi-Region symmetric encryption
        keys When you delete the key material of a primary Region key that is in PENDING_ROTATION or
        PENDING_MULTI_REGION_IMPORT_AND_ROTATIONstate, you'll also be deleting the key materials for the replica Region
        keys. If you delete any key material of a replica Region key, the primary Region key and other replica Region
        keys remain unchanged. The KMS key that you use for this operation must be in a compatible key state. For
        details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You
        cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions:
        kms:DeleteIm

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; UnsupportedOperationException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_imported_key_material(x_amz_target, request_options=request_options)
        )

    async def derive_shared_secret2(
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
        return unwrap(
            await self._with_raw_response.derive_shared_secret2(x_amz_target, request_options=request_options)
        )

    async def encapsulate2(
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
        return unwrap(await self._with_raw_response.encapsulate2(x_amz_target, request_options=request_options))

    async def encrypt2(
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
        return unwrap(await self._with_raw_response.encrypt2(x_amz_target, request_options=request_options))

    async def generate_data_key2(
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
        return unwrap(await self._with_raw_response.generate_data_key2(x_amz_target, request_options=request_options))

    async def generate_data_key_pair(
        self,
        x_amz_target: XAmzTargetGenerateDataKeyPairOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a unique asymmetric data key pair for use outside of KMS. This operation returns a plaintext public
        key, a plaintext private key, and a copy of the private key that is encrypted under the symmetric encryption KMS
        key you specify. You can use the data key pair to perform asymmetric cryptography and implement digital
        signatures outside of KMS. The bytes in the keys are random; they are not related to the caller or to the KMS
        key that is used to encrypt the private key. You can use the public key that GenerateDataKeyPair returns to
        encrypt data or verify a signature outside of KMS. Then, store the encrypted private key with the data. When you
        are ready to decrypt data or sign a message, you can use the Decrypt operation to decrypt the encrypted private
        key. To generate a data key pair, you must specify a symmetric encryption KMS key to encrypt the private key in
        a data key pair. You cannot use an asymmetric KMS key or a KMS key in a custom key store. To get the type and
        origin of your KMS key, use the DescribeKey operation. Use the KeyPairSpec parameter to choose an RSA or
        Elliptic Curve (ECC) data key pair. In China Regions, you can also choose an SM2 data key pair. KMS recom

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException; UnsupportedOperationException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.generate_data_key_pair(x_amz_target, request_options=request_options)
        )

    async def generate_data_key_pair_without_plaintext(
        self,
        x_amz_target: XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a unique asymmetric data key pair for use outside of KMS. This operation returns a plaintext public
        key and a copy of the private key that is encrypted under the symmetric encryption KMS key you specify. Unlike
        GenerateDataKeyPair, this operation does not return a plaintext private key. The bytes in the keys are random;
        they are not related to the caller or to the KMS key that is used to encrypt the private key. You can use the
        public key that GenerateDataKeyPairWithoutPlaintext returns to encrypt data or verify a signature outside of
        KMS. Then, store the encrypted private key with the data. When you are ready to decrypt data or sign a message,
        you can use the Decrypt operation to decrypt the encrypted private key. To generate a data key pair, you must
        specify a symmetric encryption KMS key to encrypt the private key in a data key pair. You cannot use an
        asymmetric KMS key or a KMS key in a custom key store. To get the type and origin of your KMS key, use the
        DescribeKey operation. Use the KeyPairSpec parameter to choose an RSA or Elliptic Curve (ECC) data key pair. In
        China Regions, you can also choose an SM2 data key pair. KMS recommends that you use ECC key pairs for sig

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidGrantTokenException; InvalidKeyUsageException; UnsupportedOperationException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.generate_data_key_pair_without_plaintext(
                x_amz_target, request_options=request_options
            ),
        )

    async def generate_data_key_without_plaintext(
        self,
        x_amz_target: XAmzTargetGenerateDataKeyWithoutPlaintextOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a unique symmetric data key for use outside of KMS. This operation returns a data key that is
        encrypted under a symmetric encryption KMS key that you specify. The bytes in the key are random; they are not
        related to the caller or to the KMS key. GenerateDataKeyWithoutPlaintext is identical to the GenerateDataKey
        operation except that it does not return a plaintext copy of the data key. This operation is useful for systems
        that need to encrypt data at some point, but not immediately. When you need to encrypt the data, you call the
        Decrypt operation on the encrypted copy of the key. It's also useful in distributed systems with different
        levels of trust. For example, you might store encrypted data in containers. One component of your system creates
        new containers and stores an encrypted data key with each container. Then, a different component puts the data
        into the containers. That component first decrypts the data key, uses the plaintext data key to encrypt data,
        puts the encrypted data into the container, and then destroys the plaintext data key. In this system, the
        component that creates the containers never sees the plaintext data key. To request an asymmetric data key pa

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
        return unwrap(
            await self._with_raw_response.generate_data_key_without_plaintext(
                x_amz_target, request_options=request_options
            ),
        )

    async def generate_mac(
        self, x_amz_target: XAmzTargetGenerateMacOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Generates a hash-based message authentication code (HMAC) for a message using an HMAC KMS key and a MAC
        algorithm that the key supports. HMAC KMS keys and the HMAC algorithms that KMS uses conform to industry
        standards defined in RFC 2104. You can use value that GenerateMac returns in the VerifyMac operation to
        demonstrate that the original message has not changed. Also, because a secret key is used to create the hash,
        you can verify that the party that generated the hash has the required secret key. You can also use the raw
        result to implement HMAC-based algorithms such as key derivation functions. This operation is part of KMS
        support for HMAC KMS keys. For details, see HMAC keys in KMS in the Key Management Service Developer Guide .
        Best practices recommend that you limit the time during which any signing mechanism, including an HMAC, is
        effective. This deters an attack where the actor uses a signed message to establish validity repeatedly or long
        after the message is superseded. HMAC tags do not include a timestamp, but you can include a timestamp in the
        token or message to help you detect when its time to refresh the HMAC. The KMS key that you use for this
        operation must be in

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledException; KMSInvalidStateException DryRunOperationException InvalidGrantTokenException;
                InvalidKeyUsageException KeyUnavailableException; KMSInternalException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.generate_mac(x_amz_target, request_options=request_options))

    async def generate_random(
        self, x_amz_target: XAmzTargetGenerateRandomOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a random byte string that is cryptographically secure. You must use the NumberOfBytes parameter to
        specify the length of the random byte string. There is no default value for string length. By default, the
        random byte string is generated in KMS. To generate the byte string in the CloudHSM cluster associated with an
        CloudHSM key store, use the CustomKeyStoreId parameter. GenerateRandom also supports Amazon Web Services Nitro
        Enclaves, which provide an isolated compute environment in Amazon EC2. To call GenerateRandom for a Nitro
        enclave or NitroTPM, use the Amazon Web Services Nitro Enclaves SDK or any Amazon Web Services SDK. Use the
        Recipient parameter to provide the attestation document for the attested environment. Instead of plaintext
        bytes, the response includes the plaintext bytes encrypted under the public key from the attestation document
        (CiphertextForRecipient). For information about the interaction between KMS and Amazon Web Services Nitro
        Enclaves or Amazon Web Services NitroTPM, see Cryptographic attestation support in KMS in the Key Management
        Service Developer Guide. For more information about entropy and random number generation, see Entropy and random
        numbe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CustomKeyStoreInvalidStateException; CustomKeyStoreNotFoundException;
                UnsupportedOperationException DependencyTimeoutException KMSInternalException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.generate_random(x_amz_target, request_options=request_options))

    async def get_key_last_usage(
        self, x_amz_target: XAmzTargetGetKeyLastUsageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns usage information about the last successful cryptographic operation performed with a specified KMS
        key, including the operation type, timestamp, and associated CloudTrail event ID. The TrackingStartDate in the
        GetKeyLastUsage response indicates the date from which KMS began recording cryptographic activity for a given
        key. Use this value together with KeyCreationDate to understand the key's usage history: If the KeyLastUsage
        response element is present, the key has been used for a successful cryptographic operation since the
        TrackingStartDate. The response includes the operation type, timestamp, and associated CloudTrail event ID. If
        the KeyLastUsage response element is empty and KeyCreationDate is on or after TrackingStartDate, the key has not
        been used for a successful cryptographic operation since it was created. If the KeyLastUsage response element is
        empty and KeyCreationDate is before TrackingStartDate, there is no record of the key being used for a successful
        cryptographic operation since the TrackingStartDate. However, the key may have been used before tracking began.
        To determine whether the key was used before the TrackingStartDate, examine your past CloudTrail lo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_key_last_usage(x_amz_target, request_options=request_options))

    async def get_key_rotation_status(
        self,
        x_amz_target: XAmzTargetGetKeyRotationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides detailed information about the rotation status for a KMS key, including whether automatic rotation
        of the key material is enabled for the specified KMS key, the rotation period, and the next scheduled rotation
        date. Automatic key rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic
        rotation of asymmetric KMS keys, HMAC KMS keys, KMS keys with imported key material, or KMS keys in a custom key
        store. To enable or disable automatic rotation of a set of related multi-Region keys, set the property on the
        primary key. You can enable (EnableKeyRotation) and disable automatic rotation (DisableKeyRotation) of the key
        material in customer managed KMS keys. Key material rotation of Amazon Web Services managed KMS keys is not
        configurable. KMS always rotates the key material in Amazon Web Services managed KMS keys every year. The key
        rotation status for Amazon Web Services managed KMS keys is always true. You can perform on-demand
        (RotateKeyOnDemand) rotation of the key material in customer managed KMS keys, regardless of whether or not
        automatic key rotation is enabled. You can use GetKeyRotationStatus to identify the date and time that an in
        prog

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; UnsupportedOperationException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_key_rotation_status(x_amz_target, request_options=request_options)
        )

    async def get_parameters_for_import(
        self,
        x_amz_target: XAmzTargetGetParametersForImportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the public key and an import token you need to import or reimport key material for a KMS key. By
        default, KMS keys are created with key material that KMS generates. This operation supports Importing key
        material, an advanced feature that lets you generate and import the cryptographic key material for a KMS key.
        Before calling GetParametersForImport, use the CreateKey operation with an Origin value of EXTERNAL to create a
        KMS key with no key material. You can import key material for a symmetric encryption KMS key, HMAC KMS key,
        asymmetric encryption KMS key, or asymmetric signing KMS key. You can also import key material into a
        multi-Region key of any supported type. However, you can't import key material into a KMS key in a custom key
        store. You can also use GetParametersForImport to get a public key and import token to reimport the original key
        material into a KMS key whose key material expired or was deleted. GetParametersForImport returns the items that
        you need to import your key material. The public key (or "wrapping key") of an RSA key pair that KMS generates.
        You will use this public key to encrypt ("wrap") your key material while it's in transit to KMS. A import tok

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; UnsupportedOperationException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_parameters_for_import(x_amz_target, request_options=request_options)
        )

    async def get_public_key(
        self, x_amz_target: XAmzTargetGetPublicKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the public key of an asymmetric KMS key. Unlike the private key of a asymmetric KMS key, which never
        leaves KMS unencrypted, callers with kms:GetPublicKey permission can download the public key of an asymmetric
        KMS key. You can share the public key to allow others to encrypt messages and verify signatures outside of KMS.
        For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service Developer
        Guide. You do not need to download the public key. Instead, you can use the public key within KMS by calling the
        Encrypt, ReEncrypt, or Verify operations with the identifier of an asymmetric KMS key. When you use the public
        key within KMS, you benefit from the authentication, authorization, and logging that are part of every KMS
        operation. You also reduce of risk of encrypting data that cannot be decrypted. These features are not effective
        outside of KMS. To help you use the public key safely outside of KMS, GetPublicKey returns important information
        about the public key in the response, including: KeySpec: The type of key material in the public key, such as
        RSA_4096 or ECC_NIST_P521. KeyUsage: Whether the key is used for encryption, signing, or derivi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException InvalidArnException;
                InvalidGrantTokenException; InvalidKeyUsageException; UnsupportedOperationException
                KeyUnavailableException; KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_public_key(x_amz_target, request_options=request_options))

    async def import_key_material(
        self,
        x_amz_target: XAmzTargetImportKeyMaterialOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Imports or reimports key material into an existing KMS key that was created without key material. You can
        also use this operation to set or update the expiration model and expiration date of the imported key material.
        By default, KMS creates KMS keys with key material that it generates. You can also generate and import your own
        key material. For more information about importing key material, see Importing key material. For asymmetric and
        HMAC keys, you cannot change the key material after the initial import. You can import multiple key materials
        into symmetric encryption keys and rotate the key material on demand using RotateKeyOnDemand. You can import new
        key materials into multi-Region symmetric encryption keys. To do so, you must import the new key material into
        the primary Region key. Then you can import the same key materials into the replica Region keys. You cannot
        directly import new key material into the replica Region keys. To import new key material for a multi-Region
        symmetric key, you’ll need to complete the following: Call ImportKeyMaterial on the primary Region key with the
        ImportTypeset to NEW_KEY_MATERIAL. Call ImportKeyMaterial on the replica Region key with the Im

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException ExpiredImportTokenException; IncorrectKeyMaterialException;
                InvalidArnException; InvalidCiphertextException; InvalidImportTokenException;
                UnsupportedOperationException KMSInternalException KMSInvalidStateException NotFoundException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.import_key_material(x_amz_target, request_options=request_options))

    async def list_aliases(
        self, x_amz_target: XAmzTargetListAliasesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of aliases in the caller's Amazon Web Services account and region. For more information about
        aliases, see CreateAlias. By default, the ListAliases operation returns all aliases in the account and region.
        To get only the aliases associated with a particular KMS key, use the KeyId parameter. The ListAliases response
        can include aliases that you created and associated with your customer managed keys, and aliases that Amazon Web
        Services created and associated with Amazon Web Services managed keys in your account. You can recognize Amazon
        Web Services aliases because their names have the format aws/, such as aws/dynamodb. The response might also
        include aliases that have no TargetKeyId field. These are predefined aliases that Amazon Web Services has
        created but has not yet associated with a KMS key. Aliases that Amazon Web Services creates in your account,
        including predefined aliases, do not count against your KMS aliases quota. Cross-account use: No. ListAliases
        does not return aliases in other Amazon Web Services accounts. Required permissions: kms:ListAliases (IAM
        policy) For details, see Controlling access to aliases in the Key Management Service Developer Guide. Rela

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; InvalidMarkerException KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_aliases(x_amz_target, request_options=request_options))

    async def list_resource_tags(
        self, x_amz_target: XAmzTargetListResourceTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns all tags on the specified KMS key. For general information about tags, including the format and
        syntax, see Tagging Amazon Web Services resources in the Amazon Web Services General Reference. For information
        about using tags in KMS, see Tags in KMS. Cross-account use: No. You cannot perform this operation on a KMS key
        in a different Amazon Web Services account. Required permissions: kms:ListResourceTags (key policy) Related
        operations: CreateKey ReplicateKey TagResource UntagResource Eventual consistency: The KMS API follows an
        eventual consistency model. For more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArnException; InvalidMarkerException KMSInternalException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_resource_tags(x_amz_target, request_options=request_options))

    async def list_retirable_grants(
        self,
        x_amz_target: XAmzTargetListRetirableGrantsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about all grants in the Amazon Web Services account and Region that have the specified
        retiring principal or retiring service principal. You can specify any principal in your Amazon Web Services
        account. The grants that are returned include grants for KMS keys in your Amazon Web Services account and other
        Amazon Web Services accounts. You might use this operation to determine which grants you may retire. To retire a
        grant, use the RetireGrant operation. For detailed information about grants, including grant terminology, see
        Grants in KMS in the Key Management Service Developer Guide . For examples of creating grants in several
        programming languages, see Use CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: You must
        specify a principal in your Amazon Web Services account. This operation returns a list of grants where the
        retiring principal specified in the ListRetirableGrants request is the same retiring principal on the grant.
        This can include grants on KMS keys owned by other Amazon Web Services accounts, but you do not need
        kms:ListRetirableGrants permission (or any other additional permission) in any Amazon Web Services account other
        than

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; InvalidMarkerException KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_retirable_grants(x_amz_target, request_options=request_options)
        )

    async def re_encrypt2(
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
        return unwrap(await self._with_raw_response.re_encrypt2(x_amz_target, request_options=request_options))

    async def schedule_key_deletion2(
        self,
        x_amz_target: XAmzTargetScheduleKeyDeletionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Schedules the deletion of a KMS key. By default, KMS applies a waiting period of 30 days, but you can specify
        a waiting period of 7-30 days. When this operation is successful, the key state of the KMS key changes to
        PendingDeletion and the key can't be used in any cryptographic operations. It remains in this state for the
        duration of the waiting period. Before the waiting period ends, you can use CancelKeyDeletion to cancel the
        deletion of the KMS key. After the waiting period ends, KMS deletes the KMS key, its key material, and all KMS
        data associated with it, including all aliases that refer to it. Deleting a KMS key is a destructive and
        potentially dangerous operation. When a KMS key is deleted, all data that was encrypted under the KMS key is
        unrecoverable. (The only exception is a multi-Region replica key, or an asymmetric or HMAC KMS key with imported
        key material.) To prevent the use of a KMS key without deleting it, use DisableKey. You can schedule the
        deletion of a multi-Region primary key and its replica keys at any time. However, KMS will not delete a
        multi-Region primary key with existing replica keys. If you schedule the deletion of a primary key with
        replicas, its key

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.schedule_key_deletion2(x_amz_target, request_options=request_options)
        )

    async def sign2(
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
        return unwrap(await self._with_raw_response.sign2(x_amz_target, request_options=request_options))

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds or edits tags on a customer managed key. Tagging or untagging a KMS key can allow or deny permission to
        the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide. Each tag consists of a
        tag key and a tag value, both of which are case-sensitive strings. The tag value can be an empty (null) string.
        To add a tag, specify a new tag key and a tag value. To edit a tag, specify an existing tag key and a new tag
        value. You can use this operation to tag a customer managed key, but you cannot tag an Amazon Web Services
        managed key, an Amazon Web Services owned key, a custom key store, or an alias. You can also add tags to a KMS
        key while creating it (CreateKey) or replicating it (ReplicateKey). For information about using tags in KMS, see
        Tagging keys. For general information about tags, including the format and syntax, see Tagging Amazon Web
        Services resources in the Amazon Web Services General Reference. The KMS key that you use for this operation
        must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service
        Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Ama

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArnException; LimitExceededException; TagException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes tags from a customer managed key. To delete a tag, specify the tag key and the KMS key. Tagging or
        untagging a KMS key can allow or deny permission to the KMS key. For details, see ABAC for KMS in the Key
        Management Service Developer Guide. When it succeeds, the UntagResource operation doesn't return any output.
        Also, if the specified tag key isn't found on the KMS key, it doesn't throw an exception or return a response.
        To confirm that the operation worked, use the ListResourceTags operation. For information about using tags in
        KMS, see Tagging keys. For general information about tags, including the format and syntax, see Tagging Amazon
        Web Services resources in the Amazon Web Services General Reference. The KMS key that you use for this operation
        must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service
        Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web
        Services account. Required permissions: kms:UntagResource (key policy) Related operations CreateKey
        ListResourceTags ReplicateKey TagResource Eventual consistency: The KMS API follows an eventual consistency
        model.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArnException; TagException KMSInternalException KMSInvalidStateException NotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_key_description(
        self,
        x_amz_target: XAmzTargetUpdateKeyDescriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the description of a KMS key. To see the description of a KMS key, use DescribeKey. The KMS key that
        you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key
        Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a
        different Amazon Web Services account. Required permissions: kms:UpdateKeyDescription (key policy) Related
        operations CreateKey DescribeKey Eventual consistency: The KMS API follows an eventual consistency model. For
        more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_key_description(x_amz_target, request_options=request_options)
        )

    async def update_primary_region(
        self,
        x_amz_target: XAmzTargetUpdatePrimaryRegionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the primary key of a multi-Region key. This operation changes the replica key in the specified Region
        to a primary key and changes the former primary key to a replica key. For example, suppose you have a primary
        key in us-east-1 and a replica key in eu-west-2. If you run UpdatePrimaryRegion with a PrimaryRegion value of
        eu-west-2, the primary key is now the key in eu-west-2, and the key in us-east-1 becomes a replica key. For
        details, see Change the primary key in a set of multi-Region keys in the Key Management Service Developer Guide.
        This operation supports multi-Region keys, an KMS feature that lets you create multiple interoperable KMS keys
        in different Amazon Web Services Regions. Because these KMS keys have the same key ID, key material, and other
        metadata, you can use them interchangeably to encrypt data in one Amazon Web Services Region and decrypt it in a
        different Amazon Web Services Region without re-encrypting the data or making a cross-Region call. For more
        information about multi-Region keys, see Multi-Region keys in KMS in the Key Management Service Developer Guide.
        The primary key of a multi-Region key is the source for properties that are always shared by

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledException; KMSInvalidStateException InvalidArnException; UnsupportedOperationException
                KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_primary_region(x_amz_target, request_options=request_options)
        )

    async def verify2(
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
        return unwrap(await self._with_raw_response.verify2(x_amz_target, request_options=request_options))

    async def verify_mac2(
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
        return unwrap(await self._with_raw_response.verify_mac2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_key_deletion(
        self, x_amz_target: XAmzTargetCancelKeyDeletionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CancelKeyDeletionErrorBody]:
        """Cancels the deletion of a KMS key. When this operation succeeds, the key state of the KMS key is Disabled. To
        enable the KMS key, use EnableKey. For more information about scheduling and canceling deletion of a KMS key,
        see Deleting KMS keys in the Key Management Service Developer Guide. The KMS key that you use for this operation
        must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service
        Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web
        Services account. Required permissions: kms:CancelKeyDeletion (key policy) Related operations:
        ScheduleKeyDeletion Eventual consistency: The KMS API follows an eventual consistency model. For more
        information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelKeyDeletion"),
            headers=[
                param[XAmzTargetCancelKeyDeletionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_key_deletion_error_mapper,
            request_options=request_options,
        )

    def decapsulate2(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, Decapsulate2ErrorBody]:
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
            error_mapper=decapsulate2_error_mapper,
            request_options=request_options,
        )

    def decrypt2(
        self, x_amz_target: XAmzTargetDecryptOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, Decrypt2ErrorBody]:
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
            error_mapper=decrypt2_error_mapper,
            request_options=request_options,
        )

    def delete_imported_key_material(
        self,
        x_amz_target: XAmzTargetDeleteImportedKeyMaterialOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteImportedKeyMaterialErrorBody]:
        """Deletes key material that was previously imported. This operation makes the specified KMS key temporarily
        unusable. To restore the usability of the KMS key, reimport the same key material. For more information about
        importing key material into KMS, see Importing Key Material in the Key Management Service Developer Guide. When
        the specified KMS key is in the PendingDeletion state, this operation does not change the KMS key's state.
        Otherwise, it changes the KMS key's state to PendingImport. Considerations for multi-Region symmetric encryption
        keys When you delete the key material of a primary Region key that is in PENDING_ROTATION or
        PENDING_MULTI_REGION_IMPORT_AND_ROTATIONstate, you'll also be deleting the key materials for the replica Region
        keys. If you delete any key material of a replica Region key, the primary Region key and other replica Region
        keys remain unchanged. The KMS key that you use for this operation must be in a compatible key state. For
        details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You
        cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions:
        kms:DeleteIm

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteImportedKeyMaterial"),
            headers=[
                param[XAmzTargetDeleteImportedKeyMaterialOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_imported_key_material_error_mapper,
            request_options=request_options,
        )

    def derive_shared_secret2(
        self, x_amz_target: XAmzTargetDeriveSharedSecretOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeriveSharedSecret2ErrorBody]:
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
            error_mapper=derive_shared_secret2_error_mapper,
            request_options=request_options,
        )

    def encapsulate2(
        self, x_amz_target: XAmzTargetEncapsulateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, Encapsulate2ErrorBody]:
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
            error_mapper=encapsulate2_error_mapper,
            request_options=request_options,
        )

    def encrypt2(
        self, x_amz_target: XAmzTargetEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, Encrypt2ErrorBody]:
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
            error_mapper=encrypt2_error_mapper,
            request_options=request_options,
        )

    def generate_data_key2(
        self, x_amz_target: XAmzTargetGenerateDataKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GenerateDataKey2ErrorBody]:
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
            error_mapper=generate_data_key2_error_mapper,
            request_options=request_options,
        )

    def generate_data_key_pair(
        self, x_amz_target: XAmzTargetGenerateDataKeyPairOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GenerateDataKeyPairErrorBody]:
        """Returns a unique asymmetric data key pair for use outside of KMS. This operation returns a plaintext public
        key, a plaintext private key, and a copy of the private key that is encrypted under the symmetric encryption KMS
        key you specify. You can use the data key pair to perform asymmetric cryptography and implement digital
        signatures outside of KMS. The bytes in the keys are random; they are not related to the caller or to the KMS
        key that is used to encrypt the private key. You can use the public key that GenerateDataKeyPair returns to
        encrypt data or verify a signature outside of KMS. Then, store the encrypted private key with the data. When you
        are ready to decrypt data or sign a message, you can use the Decrypt operation to decrypt the encrypted private
        key. To generate a data key pair, you must specify a symmetric encryption KMS key to encrypt the private key in
        a data key pair. You cannot use an asymmetric KMS key or a KMS key in a custom key store. To get the type and
        origin of your KMS key, use the DescribeKey operation. Use the KeyPairSpec parameter to choose an RSA or
        Elliptic Curve (ECC) data key pair. In China Regions, you can also choose an SM2 data key pair. KMS recom

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateDataKeyPair"),
            headers=[
                param[XAmzTargetGenerateDataKeyPairOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=generate_data_key_pair_error_mapper,
            request_options=request_options,
        )

    def generate_data_key_pair_without_plaintext(
        self,
        x_amz_target: XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GenerateDataKeyPairWithoutPlaintextErrorBody]:
        """Returns a unique asymmetric data key pair for use outside of KMS. This operation returns a plaintext public
        key and a copy of the private key that is encrypted under the symmetric encryption KMS key you specify. Unlike
        GenerateDataKeyPair, this operation does not return a plaintext private key. The bytes in the keys are random;
        they are not related to the caller or to the KMS key that is used to encrypt the private key. You can use the
        public key that GenerateDataKeyPairWithoutPlaintext returns to encrypt data or verify a signature outside of
        KMS. Then, store the encrypted private key with the data. When you are ready to decrypt data or sign a message,
        you can use the Decrypt operation to decrypt the encrypted private key. To generate a data key pair, you must
        specify a symmetric encryption KMS key to encrypt the private key in a data key pair. You cannot use an
        asymmetric KMS key or a KMS key in a custom key store. To get the type and origin of your KMS key, use the
        DescribeKey operation. Use the KeyPairSpec parameter to choose an RSA or Elliptic Curve (ECC) data key pair. In
        China Regions, you can also choose an SM2 data key pair. KMS recommends that you use ECC key pairs for sig

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateDataKeyPairWithoutPlaintext"),
            headers=[
                param[XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=generate_data_key_pair_without_plaintext_error_mapper,
            request_options=request_options,
        )

    def generate_data_key_without_plaintext(
        self,
        x_amz_target: XAmzTargetGenerateDataKeyWithoutPlaintextOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GenerateDataKeyWithoutPlaintextErrorBody]:
        """Returns a unique symmetric data key for use outside of KMS. This operation returns a data key that is
        encrypted under a symmetric encryption KMS key that you specify. The bytes in the key are random; they are not
        related to the caller or to the KMS key. GenerateDataKeyWithoutPlaintext is identical to the GenerateDataKey
        operation except that it does not return a plaintext copy of the data key. This operation is useful for systems
        that need to encrypt data at some point, but not immediately. When you need to encrypt the data, you call the
        Decrypt operation on the encrypted copy of the key. It's also useful in distributed systems with different
        levels of trust. For example, you might store encrypted data in containers. One component of your system creates
        new containers and stores an encrypted data key with each container. Then, a different component puts the data
        into the containers. That component first decrypts the data key, uses the plaintext data key to encrypt data,
        puts the encrypted data into the container, and then destroys the plaintext data key. In this system, the
        component that creates the containers never sees the plaintext data key. To request an asymmetric data key pa

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateDataKeyWithoutPlaintext"),
            headers=[
                param[XAmzTargetGenerateDataKeyWithoutPlaintextOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=generate_data_key_without_plaintext_error_mapper,
            request_options=request_options,
        )

    def generate_mac(
        self, x_amz_target: XAmzTargetGenerateMacOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GenerateMacErrorBody]:
        """Generates a hash-based message authentication code (HMAC) for a message using an HMAC KMS key and a MAC
        algorithm that the key supports. HMAC KMS keys and the HMAC algorithms that KMS uses conform to industry
        standards defined in RFC 2104. You can use value that GenerateMac returns in the VerifyMac operation to
        demonstrate that the original message has not changed. Also, because a secret key is used to create the hash,
        you can verify that the party that generated the hash has the required secret key. You can also use the raw
        result to implement HMAC-based algorithms such as key derivation functions. This operation is part of KMS
        support for HMAC KMS keys. For details, see HMAC keys in KMS in the Key Management Service Developer Guide .
        Best practices recommend that you limit the time during which any signing mechanism, including an HMAC, is
        effective. This deters an attack where the actor uses a signed message to establish validity repeatedly or long
        after the message is superseded. HMAC tags do not include a timestamp, but you can include a timestamp in the
        token or message to help you detect when its time to refresh the HMAC. The KMS key that you use for this
        operation must be in

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateMac"),
            headers=[
                param[XAmzTargetGenerateMacOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=generate_mac_error_mapper,
            request_options=request_options,
        )

    def generate_random(
        self, x_amz_target: XAmzTargetGenerateRandomOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GenerateRandomErrorBody]:
        """Returns a random byte string that is cryptographically secure. You must use the NumberOfBytes parameter to
        specify the length of the random byte string. There is no default value for string length. By default, the
        random byte string is generated in KMS. To generate the byte string in the CloudHSM cluster associated with an
        CloudHSM key store, use the CustomKeyStoreId parameter. GenerateRandom also supports Amazon Web Services Nitro
        Enclaves, which provide an isolated compute environment in Amazon EC2. To call GenerateRandom for a Nitro
        enclave or NitroTPM, use the Amazon Web Services Nitro Enclaves SDK or any Amazon Web Services SDK. Use the
        Recipient parameter to provide the attestation document for the attested environment. Instead of plaintext
        bytes, the response includes the plaintext bytes encrypted under the public key from the attestation document
        (CiphertextForRecipient). For information about the interaction between KMS and Amazon Web Services Nitro
        Enclaves or Amazon Web Services NitroTPM, see Cryptographic attestation support in KMS in the Key Management
        Service Developer Guide. For more information about entropy and random number generation, see Entropy and random
        numbe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateRandom"),
            headers=[
                param[XAmzTargetGenerateRandomOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=generate_random_error_mapper,
            request_options=request_options,
        )

    def get_key_last_usage(
        self, x_amz_target: XAmzTargetGetKeyLastUsageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetKeyLastUsageErrorBody]:
        """Returns usage information about the last successful cryptographic operation performed with a specified KMS
        key, including the operation type, timestamp, and associated CloudTrail event ID. The TrackingStartDate in the
        GetKeyLastUsage response indicates the date from which KMS began recording cryptographic activity for a given
        key. Use this value together with KeyCreationDate to understand the key's usage history: If the KeyLastUsage
        response element is present, the key has been used for a successful cryptographic operation since the
        TrackingStartDate. The response includes the operation type, timestamp, and associated CloudTrail event ID. If
        the KeyLastUsage response element is empty and KeyCreationDate is on or after TrackingStartDate, the key has not
        been used for a successful cryptographic operation since it was created. If the KeyLastUsage response element is
        empty and KeyCreationDate is before TrackingStartDate, there is no record of the key being used for a successful
        cryptographic operation since the TrackingStartDate. However, the key may have been used before tracking began.
        To determine whether the key was used before the TrackingStartDate, examine your past CloudTrail lo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKeyLastUsage"),
            headers=[
                param[XAmzTargetGetKeyLastUsageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_key_last_usage_error_mapper,
            request_options=request_options,
        )

    def get_key_rotation_status(
        self, x_amz_target: XAmzTargetGetKeyRotationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetKeyRotationStatusErrorBody]:
        """Provides detailed information about the rotation status for a KMS key, including whether automatic rotation
        of the key material is enabled for the specified KMS key, the rotation period, and the next scheduled rotation
        date. Automatic key rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic
        rotation of asymmetric KMS keys, HMAC KMS keys, KMS keys with imported key material, or KMS keys in a custom key
        store. To enable or disable automatic rotation of a set of related multi-Region keys, set the property on the
        primary key. You can enable (EnableKeyRotation) and disable automatic rotation (DisableKeyRotation) of the key
        material in customer managed KMS keys. Key material rotation of Amazon Web Services managed KMS keys is not
        configurable. KMS always rotates the key material in Amazon Web Services managed KMS keys every year. The key
        rotation status for Amazon Web Services managed KMS keys is always true. You can perform on-demand
        (RotateKeyOnDemand) rotation of the key material in customer managed KMS keys, regardless of whether or not
        automatic key rotation is enabled. You can use GetKeyRotationStatus to identify the date and time that an in
        prog

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKeyRotationStatus"),
            headers=[
                param[XAmzTargetGetKeyRotationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_key_rotation_status_error_mapper,
            request_options=request_options,
        )

    def get_parameters_for_import(
        self,
        x_amz_target: XAmzTargetGetParametersForImportOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetParametersForImportErrorBody]:
        """Returns the public key and an import token you need to import or reimport key material for a KMS key. By
        default, KMS keys are created with key material that KMS generates. This operation supports Importing key
        material, an advanced feature that lets you generate and import the cryptographic key material for a KMS key.
        Before calling GetParametersForImport, use the CreateKey operation with an Origin value of EXTERNAL to create a
        KMS key with no key material. You can import key material for a symmetric encryption KMS key, HMAC KMS key,
        asymmetric encryption KMS key, or asymmetric signing KMS key. You can also import key material into a
        multi-Region key of any supported type. However, you can't import key material into a KMS key in a custom key
        store. You can also use GetParametersForImport to get a public key and import token to reimport the original key
        material into a KMS key whose key material expired or was deleted. GetParametersForImport returns the items that
        you need to import your key material. The public key (or "wrapping key") of an RSA key pair that KMS generates.
        You will use this public key to encrypt ("wrap") your key material while it's in transit to KMS. A import tok

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetParametersForImport"),
            headers=[
                param[XAmzTargetGetParametersForImportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_parameters_for_import_error_mapper,
            request_options=request_options,
        )

    def get_public_key(
        self, x_amz_target: XAmzTargetGetPublicKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPublicKeyErrorBody]:
        """Returns the public key of an asymmetric KMS key. Unlike the private key of a asymmetric KMS key, which never
        leaves KMS unencrypted, callers with kms:GetPublicKey permission can download the public key of an asymmetric
        KMS key. You can share the public key to allow others to encrypt messages and verify signatures outside of KMS.
        For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service Developer
        Guide. You do not need to download the public key. Instead, you can use the public key within KMS by calling the
        Encrypt, ReEncrypt, or Verify operations with the identifier of an asymmetric KMS key. When you use the public
        key within KMS, you benefit from the authentication, authorization, and logging that are part of every KMS
        operation. You also reduce of risk of encrypting data that cannot be decrypted. These features are not effective
        outside of KMS. To help you use the public key safely outside of KMS, GetPublicKey returns important information
        about the public key in the response, including: KeySpec: The type of key material in the public key, such as
        RSA_4096 or ECC_NIST_P521. KeyUsage: Whether the key is used for encryption, signing, or derivi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPublicKey"),
            headers=[
                param[XAmzTargetGetPublicKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_public_key_error_mapper,
            request_options=request_options,
        )

    def import_key_material(
        self, x_amz_target: XAmzTargetImportKeyMaterialOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ImportKeyMaterialErrorBody]:
        """Imports or reimports key material into an existing KMS key that was created without key material. You can
        also use this operation to set or update the expiration model and expiration date of the imported key material.
        By default, KMS creates KMS keys with key material that it generates. You can also generate and import your own
        key material. For more information about importing key material, see Importing key material. For asymmetric and
        HMAC keys, you cannot change the key material after the initial import. You can import multiple key materials
        into symmetric encryption keys and rotate the key material on demand using RotateKeyOnDemand. You can import new
        key materials into multi-Region symmetric encryption keys. To do so, you must import the new key material into
        the primary Region key. Then you can import the same key materials into the replica Region keys. You cannot
        directly import new key material into the replica Region keys. To import new key material for a multi-Region
        symmetric key, you’ll need to complete the following: Call ImportKeyMaterial on the primary Region key with the
        ImportTypeset to NEW_KEY_MATERIAL. Call ImportKeyMaterial on the replica Region key with the Im

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportKeyMaterial"),
            headers=[
                param[XAmzTargetImportKeyMaterialOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=import_key_material_error_mapper,
            request_options=request_options,
        )

    def list_aliases(
        self, x_amz_target: XAmzTargetListAliasesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAliasesErrorBody]:
        """Gets a list of aliases in the caller's Amazon Web Services account and region. For more information about
        aliases, see CreateAlias. By default, the ListAliases operation returns all aliases in the account and region.
        To get only the aliases associated with a particular KMS key, use the KeyId parameter. The ListAliases response
        can include aliases that you created and associated with your customer managed keys, and aliases that Amazon Web
        Services created and associated with Amazon Web Services managed keys in your account. You can recognize Amazon
        Web Services aliases because their names have the format aws/, such as aws/dynamodb. The response might also
        include aliases that have no TargetKeyId field. These are predefined aliases that Amazon Web Services has
        created but has not yet associated with a KMS key. Aliases that Amazon Web Services creates in your account,
        including predefined aliases, do not count against your KMS aliases quota. Cross-account use: No. ListAliases
        does not return aliases in other Amazon Web Services accounts. Required permissions: kms:ListAliases (IAM
        policy) For details, see Controlling access to aliases in the Key Management Service Developer Guide. Rela

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAliases"),
            headers=[
                param[XAmzTargetListAliasesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_aliases_error_mapper,
            request_options=request_options,
        )

    def list_resource_tags(
        self, x_amz_target: XAmzTargetListResourceTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListResourceTagsErrorBody]:
        """Returns all tags on the specified KMS key. For general information about tags, including the format and
        syntax, see Tagging Amazon Web Services resources in the Amazon Web Services General Reference. For information
        about using tags in KMS, see Tags in KMS. Cross-account use: No. You cannot perform this operation on a KMS key
        in a different Amazon Web Services account. Required permissions: kms:ListResourceTags (key policy) Related
        operations: CreateKey ReplicateKey TagResource UntagResource Eventual consistency: The KMS API follows an
        eventual consistency model. For more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListResourceTags"),
            headers=[
                param[XAmzTargetListResourceTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_resource_tags_error_mapper,
            request_options=request_options,
        )

    def list_retirable_grants(
        self, x_amz_target: XAmzTargetListRetirableGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRetirableGrantsErrorBody]:
        """Returns information about all grants in the Amazon Web Services account and Region that have the specified
        retiring principal or retiring service principal. You can specify any principal in your Amazon Web Services
        account. The grants that are returned include grants for KMS keys in your Amazon Web Services account and other
        Amazon Web Services accounts. You might use this operation to determine which grants you may retire. To retire a
        grant, use the RetireGrant operation. For detailed information about grants, including grant terminology, see
        Grants in KMS in the Key Management Service Developer Guide . For examples of creating grants in several
        programming languages, see Use CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: You must
        specify a principal in your Amazon Web Services account. This operation returns a list of grants where the
        retiring principal specified in the ListRetirableGrants request is the same retiring principal on the grant.
        This can include grants on KMS keys owned by other Amazon Web Services accounts, but you do not need
        kms:ListRetirableGrants permission (or any other additional permission) in any Amazon Web Services account other
        than

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRetirableGrants"),
            headers=[
                param[XAmzTargetListRetirableGrantsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_retirable_grants_error_mapper,
            request_options=request_options,
        )

    def re_encrypt2(
        self, x_amz_target: XAmzTargetReEncryptOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReEncrypt2ErrorBody]:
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
            error_mapper=re_encrypt2_error_mapper,
            request_options=request_options,
        )

    def schedule_key_deletion2(
        self, x_amz_target: XAmzTargetScheduleKeyDeletionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ScheduleKeyDeletion2ErrorBody]:
        """Schedules the deletion of a KMS key. By default, KMS applies a waiting period of 30 days, but you can specify
        a waiting period of 7-30 days. When this operation is successful, the key state of the KMS key changes to
        PendingDeletion and the key can't be used in any cryptographic operations. It remains in this state for the
        duration of the waiting period. Before the waiting period ends, you can use CancelKeyDeletion to cancel the
        deletion of the KMS key. After the waiting period ends, KMS deletes the KMS key, its key material, and all KMS
        data associated with it, including all aliases that refer to it. Deleting a KMS key is a destructive and
        potentially dangerous operation. When a KMS key is deleted, all data that was encrypted under the KMS key is
        unrecoverable. (The only exception is a multi-Region replica key, or an asymmetric or HMAC KMS key with imported
        key material.) To prevent the use of a KMS key without deleting it, use DisableKey. You can schedule the
        deletion of a multi-Region primary key and its replica keys at any time. However, KMS will not delete a
        multi-Region primary key with existing replica keys. If you schedule the deletion of a primary key with
        replicas, its key

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ScheduleKeyDeletion"),
            headers=[
                param[XAmzTargetScheduleKeyDeletionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=schedule_key_deletion2_error_mapper,
            request_options=request_options,
        )

    def sign2(
        self, x_amz_target: XAmzTargetSignOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, Sign2ErrorBody]:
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
            error_mapper=sign2_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds or edits tags on a customer managed key. Tagging or untagging a KMS key can allow or deny permission to
        the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide. Each tag consists of a
        tag key and a tag value, both of which are case-sensitive strings. The tag value can be an empty (null) string.
        To add a tag, specify a new tag key and a tag value. To edit a tag, specify an existing tag key and a new tag
        value. You can use this operation to tag a customer managed key, but you cannot tag an Amazon Web Services
        managed key, an Amazon Web Services owned key, a custom key store, or an alias. You can also add tags to a KMS
        key while creating it (CreateKey) or replicating it (ReplicateKey). For information about using tags in KMS, see
        Tagging keys. For general information about tags, including the format and syntax, see Tagging Amazon Web
        Services resources in the Amazon Web Services General Reference. The KMS key that you use for this operation
        must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service
        Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Ama

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Deletes tags from a customer managed key. To delete a tag, specify the tag key and the KMS key. Tagging or
        untagging a KMS key can allow or deny permission to the KMS key. For details, see ABAC for KMS in the Key
        Management Service Developer Guide. When it succeeds, the UntagResource operation doesn't return any output.
        Also, if the specified tag key isn't found on the KMS key, it doesn't throw an exception or return a response.
        To confirm that the operation worked, use the ListResourceTags operation. For information about using tags in
        KMS, see Tagging keys. For general information about tags, including the format and syntax, see Tagging Amazon
        Web Services resources in the Amazon Web Services General Reference. The KMS key that you use for this operation
        must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service
        Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web
        Services account. Required permissions: kms:UntagResource (key policy) Related operations CreateKey
        ListResourceTags ReplicateKey TagResource Eventual consistency: The KMS API follows an eventual consistency
        model.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_key_description(
        self, x_amz_target: XAmzTargetUpdateKeyDescriptionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateKeyDescriptionErrorBody]:
        """Updates the description of a KMS key. To see the description of a KMS key, use DescribeKey. The KMS key that
        you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key
        Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a
        different Amazon Web Services account. Required permissions: kms:UpdateKeyDescription (key policy) Related
        operations CreateKey DescribeKey Eventual consistency: The KMS API follows an eventual consistency model. For
        more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateKeyDescription"),
            headers=[
                param[XAmzTargetUpdateKeyDescriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_key_description_error_mapper,
            request_options=request_options,
        )

    def update_primary_region(
        self, x_amz_target: XAmzTargetUpdatePrimaryRegionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdatePrimaryRegionErrorBody]:
        """Changes the primary key of a multi-Region key. This operation changes the replica key in the specified Region
        to a primary key and changes the former primary key to a replica key. For example, suppose you have a primary
        key in us-east-1 and a replica key in eu-west-2. If you run UpdatePrimaryRegion with a PrimaryRegion value of
        eu-west-2, the primary key is now the key in eu-west-2, and the key in us-east-1 becomes a replica key. For
        details, see Change the primary key in a set of multi-Region keys in the Key Management Service Developer Guide.
        This operation supports multi-Region keys, an KMS feature that lets you create multiple interoperable KMS keys
        in different Amazon Web Services Regions. Because these KMS keys have the same key ID, key material, and other
        metadata, you can use them interchangeably to encrypt data in one Amazon Web Services Region and decrypt it in a
        different Amazon Web Services Region without re-encrypting the data or making a cross-Region call. For more
        information about multi-Region keys, see Multi-Region keys in KMS in the Key Management Service Developer Guide.
        The primary key of a multi-Region key is the source for properties that are always shared by

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePrimaryRegion"),
            headers=[
                param[XAmzTargetUpdatePrimaryRegionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_primary_region_error_mapper,
            request_options=request_options,
        )

    def verify2(
        self, x_amz_target: XAmzTargetVerifyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, Verify2ErrorBody]:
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
            error_mapper=verify2_error_mapper,
            request_options=request_options,
        )

    def verify_mac2(
        self, x_amz_target: XAmzTargetVerifyMacOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifyMac2ErrorBody]:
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
            error_mapper=verify_mac2_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_key_deletion(
        self,
        x_amz_target: XAmzTargetCancelKeyDeletionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelKeyDeletionErrorBody]:
        """Cancels the deletion of a KMS key. When this operation succeeds, the key state of the KMS key is Disabled. To
        enable the KMS key, use EnableKey. For more information about scheduling and canceling deletion of a KMS key,
        see Deleting KMS keys in the Key Management Service Developer Guide. The KMS key that you use for this operation
        must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service
        Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web
        Services account. Required permissions: kms:CancelKeyDeletion (key policy) Related operations:
        ScheduleKeyDeletion Eventual consistency: The KMS API follows an eventual consistency model. For more
        information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelKeyDeletion"),
            headers=[
                param[XAmzTargetCancelKeyDeletionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_key_deletion_error_mapper,
            request_options=request_options,
        )

    async def decapsulate2(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, Decapsulate2ErrorBody]:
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
            error_mapper=decapsulate2_error_mapper,
            request_options=request_options,
        )

    async def decrypt2(
        self, x_amz_target: XAmzTargetDecryptOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, Decrypt2ErrorBody]:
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
            error_mapper=decrypt2_error_mapper,
            request_options=request_options,
        )

    async def delete_imported_key_material(
        self,
        x_amz_target: XAmzTargetDeleteImportedKeyMaterialOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteImportedKeyMaterialErrorBody]:
        """Deletes key material that was previously imported. This operation makes the specified KMS key temporarily
        unusable. To restore the usability of the KMS key, reimport the same key material. For more information about
        importing key material into KMS, see Importing Key Material in the Key Management Service Developer Guide. When
        the specified KMS key is in the PendingDeletion state, this operation does not change the KMS key's state.
        Otherwise, it changes the KMS key's state to PendingImport. Considerations for multi-Region symmetric encryption
        keys When you delete the key material of a primary Region key that is in PENDING_ROTATION or
        PENDING_MULTI_REGION_IMPORT_AND_ROTATIONstate, you'll also be deleting the key materials for the replica Region
        keys. If you delete any key material of a replica Region key, the primary Region key and other replica Region
        keys remain unchanged. The KMS key that you use for this operation must be in a compatible key state. For
        details, see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You
        cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions:
        kms:DeleteIm

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteImportedKeyMaterial"),
            headers=[
                param[XAmzTargetDeleteImportedKeyMaterialOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_imported_key_material_error_mapper,
            request_options=request_options,
        )

    async def derive_shared_secret2(
        self,
        x_amz_target: XAmzTargetDeriveSharedSecretOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeriveSharedSecret2ErrorBody]:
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
            error_mapper=derive_shared_secret2_error_mapper,
            request_options=request_options,
        )

    async def encapsulate2(
        self, x_amz_target: XAmzTargetEncapsulateOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, Encapsulate2ErrorBody]:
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
            error_mapper=encapsulate2_error_mapper,
            request_options=request_options,
        )

    async def encrypt2(
        self, x_amz_target: XAmzTargetEncryptOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, Encrypt2ErrorBody]:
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
            error_mapper=encrypt2_error_mapper,
            request_options=request_options,
        )

    async def generate_data_key2(
        self, x_amz_target: XAmzTargetGenerateDataKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GenerateDataKey2ErrorBody]:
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
            error_mapper=generate_data_key2_error_mapper,
            request_options=request_options,
        )

    async def generate_data_key_pair(
        self,
        x_amz_target: XAmzTargetGenerateDataKeyPairOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GenerateDataKeyPairErrorBody]:
        """Returns a unique asymmetric data key pair for use outside of KMS. This operation returns a plaintext public
        key, a plaintext private key, and a copy of the private key that is encrypted under the symmetric encryption KMS
        key you specify. You can use the data key pair to perform asymmetric cryptography and implement digital
        signatures outside of KMS. The bytes in the keys are random; they are not related to the caller or to the KMS
        key that is used to encrypt the private key. You can use the public key that GenerateDataKeyPair returns to
        encrypt data or verify a signature outside of KMS. Then, store the encrypted private key with the data. When you
        are ready to decrypt data or sign a message, you can use the Decrypt operation to decrypt the encrypted private
        key. To generate a data key pair, you must specify a symmetric encryption KMS key to encrypt the private key in
        a data key pair. You cannot use an asymmetric KMS key or a KMS key in a custom key store. To get the type and
        origin of your KMS key, use the DescribeKey operation. Use the KeyPairSpec parameter to choose an RSA or
        Elliptic Curve (ECC) data key pair. In China Regions, you can also choose an SM2 data key pair. KMS recom

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateDataKeyPair"),
            headers=[
                param[XAmzTargetGenerateDataKeyPairOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=generate_data_key_pair_error_mapper,
            request_options=request_options,
        )

    async def generate_data_key_pair_without_plaintext(
        self,
        x_amz_target: XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GenerateDataKeyPairWithoutPlaintextErrorBody]:
        """Returns a unique asymmetric data key pair for use outside of KMS. This operation returns a plaintext public
        key and a copy of the private key that is encrypted under the symmetric encryption KMS key you specify. Unlike
        GenerateDataKeyPair, this operation does not return a plaintext private key. The bytes in the keys are random;
        they are not related to the caller or to the KMS key that is used to encrypt the private key. You can use the
        public key that GenerateDataKeyPairWithoutPlaintext returns to encrypt data or verify a signature outside of
        KMS. Then, store the encrypted private key with the data. When you are ready to decrypt data or sign a message,
        you can use the Decrypt operation to decrypt the encrypted private key. To generate a data key pair, you must
        specify a symmetric encryption KMS key to encrypt the private key in a data key pair. You cannot use an
        asymmetric KMS key or a KMS key in a custom key store. To get the type and origin of your KMS key, use the
        DescribeKey operation. Use the KeyPairSpec parameter to choose an RSA or Elliptic Curve (ECC) data key pair. In
        China Regions, you can also choose an SM2 data key pair. KMS recommends that you use ECC key pairs for sig

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateDataKeyPairWithoutPlaintext"),
            headers=[
                param[XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=generate_data_key_pair_without_plaintext_error_mapper,
            request_options=request_options,
        )

    async def generate_data_key_without_plaintext(
        self,
        x_amz_target: XAmzTargetGenerateDataKeyWithoutPlaintextOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GenerateDataKeyWithoutPlaintextErrorBody]:
        """Returns a unique symmetric data key for use outside of KMS. This operation returns a data key that is
        encrypted under a symmetric encryption KMS key that you specify. The bytes in the key are random; they are not
        related to the caller or to the KMS key. GenerateDataKeyWithoutPlaintext is identical to the GenerateDataKey
        operation except that it does not return a plaintext copy of the data key. This operation is useful for systems
        that need to encrypt data at some point, but not immediately. When you need to encrypt the data, you call the
        Decrypt operation on the encrypted copy of the key. It's also useful in distributed systems with different
        levels of trust. For example, you might store encrypted data in containers. One component of your system creates
        new containers and stores an encrypted data key with each container. Then, a different component puts the data
        into the containers. That component first decrypts the data key, uses the plaintext data key to encrypt data,
        puts the encrypted data into the container, and then destroys the plaintext data key. In this system, the
        component that creates the containers never sees the plaintext data key. To request an asymmetric data key pa

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateDataKeyWithoutPlaintext"),
            headers=[
                param[XAmzTargetGenerateDataKeyWithoutPlaintextOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=generate_data_key_without_plaintext_error_mapper,
            request_options=request_options,
        )

    async def generate_mac(
        self, x_amz_target: XAmzTargetGenerateMacOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GenerateMacErrorBody]:
        """Generates a hash-based message authentication code (HMAC) for a message using an HMAC KMS key and a MAC
        algorithm that the key supports. HMAC KMS keys and the HMAC algorithms that KMS uses conform to industry
        standards defined in RFC 2104. You can use value that GenerateMac returns in the VerifyMac operation to
        demonstrate that the original message has not changed. Also, because a secret key is used to create the hash,
        you can verify that the party that generated the hash has the required secret key. You can also use the raw
        result to implement HMAC-based algorithms such as key derivation functions. This operation is part of KMS
        support for HMAC KMS keys. For details, see HMAC keys in KMS in the Key Management Service Developer Guide .
        Best practices recommend that you limit the time during which any signing mechanism, including an HMAC, is
        effective. This deters an attack where the actor uses a signed message to establish validity repeatedly or long
        after the message is superseded. HMAC tags do not include a timestamp, but you can include a timestamp in the
        token or message to help you detect when its time to refresh the HMAC. The KMS key that you use for this
        operation must be in

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateMac"),
            headers=[
                param[XAmzTargetGenerateMacOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=generate_mac_error_mapper,
            request_options=request_options,
        )

    async def generate_random(
        self, x_amz_target: XAmzTargetGenerateRandomOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GenerateRandomErrorBody]:
        """Returns a random byte string that is cryptographically secure. You must use the NumberOfBytes parameter to
        specify the length of the random byte string. There is no default value for string length. By default, the
        random byte string is generated in KMS. To generate the byte string in the CloudHSM cluster associated with an
        CloudHSM key store, use the CustomKeyStoreId parameter. GenerateRandom also supports Amazon Web Services Nitro
        Enclaves, which provide an isolated compute environment in Amazon EC2. To call GenerateRandom for a Nitro
        enclave or NitroTPM, use the Amazon Web Services Nitro Enclaves SDK or any Amazon Web Services SDK. Use the
        Recipient parameter to provide the attestation document for the attested environment. Instead of plaintext
        bytes, the response includes the plaintext bytes encrypted under the public key from the attestation document
        (CiphertextForRecipient). For information about the interaction between KMS and Amazon Web Services Nitro
        Enclaves or Amazon Web Services NitroTPM, see Cryptographic attestation support in KMS in the Key Management
        Service Developer Guide. For more information about entropy and random number generation, see Entropy and random
        numbe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GenerateRandom"),
            headers=[
                param[XAmzTargetGenerateRandomOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=generate_random_error_mapper,
            request_options=request_options,
        )

    async def get_key_last_usage(
        self, x_amz_target: XAmzTargetGetKeyLastUsageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetKeyLastUsageErrorBody]:
        """Returns usage information about the last successful cryptographic operation performed with a specified KMS
        key, including the operation type, timestamp, and associated CloudTrail event ID. The TrackingStartDate in the
        GetKeyLastUsage response indicates the date from which KMS began recording cryptographic activity for a given
        key. Use this value together with KeyCreationDate to understand the key's usage history: If the KeyLastUsage
        response element is present, the key has been used for a successful cryptographic operation since the
        TrackingStartDate. The response includes the operation type, timestamp, and associated CloudTrail event ID. If
        the KeyLastUsage response element is empty and KeyCreationDate is on or after TrackingStartDate, the key has not
        been used for a successful cryptographic operation since it was created. If the KeyLastUsage response element is
        empty and KeyCreationDate is before TrackingStartDate, there is no record of the key being used for a successful
        cryptographic operation since the TrackingStartDate. However, the key may have been used before tracking began.
        To determine whether the key was used before the TrackingStartDate, examine your past CloudTrail lo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKeyLastUsage"),
            headers=[
                param[XAmzTargetGetKeyLastUsageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_key_last_usage_error_mapper,
            request_options=request_options,
        )

    async def get_key_rotation_status(
        self,
        x_amz_target: XAmzTargetGetKeyRotationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetKeyRotationStatusErrorBody]:
        """Provides detailed information about the rotation status for a KMS key, including whether automatic rotation
        of the key material is enabled for the specified KMS key, the rotation period, and the next scheduled rotation
        date. Automatic key rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic
        rotation of asymmetric KMS keys, HMAC KMS keys, KMS keys with imported key material, or KMS keys in a custom key
        store. To enable or disable automatic rotation of a set of related multi-Region keys, set the property on the
        primary key. You can enable (EnableKeyRotation) and disable automatic rotation (DisableKeyRotation) of the key
        material in customer managed KMS keys. Key material rotation of Amazon Web Services managed KMS keys is not
        configurable. KMS always rotates the key material in Amazon Web Services managed KMS keys every year. The key
        rotation status for Amazon Web Services managed KMS keys is always true. You can perform on-demand
        (RotateKeyOnDemand) rotation of the key material in customer managed KMS keys, regardless of whether or not
        automatic key rotation is enabled. You can use GetKeyRotationStatus to identify the date and time that an in
        prog

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKeyRotationStatus"),
            headers=[
                param[XAmzTargetGetKeyRotationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_key_rotation_status_error_mapper,
            request_options=request_options,
        )

    async def get_parameters_for_import(
        self,
        x_amz_target: XAmzTargetGetParametersForImportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetParametersForImportErrorBody]:
        """Returns the public key and an import token you need to import or reimport key material for a KMS key. By
        default, KMS keys are created with key material that KMS generates. This operation supports Importing key
        material, an advanced feature that lets you generate and import the cryptographic key material for a KMS key.
        Before calling GetParametersForImport, use the CreateKey operation with an Origin value of EXTERNAL to create a
        KMS key with no key material. You can import key material for a symmetric encryption KMS key, HMAC KMS key,
        asymmetric encryption KMS key, or asymmetric signing KMS key. You can also import key material into a
        multi-Region key of any supported type. However, you can't import key material into a KMS key in a custom key
        store. You can also use GetParametersForImport to get a public key and import token to reimport the original key
        material into a KMS key whose key material expired or was deleted. GetParametersForImport returns the items that
        you need to import your key material. The public key (or "wrapping key") of an RSA key pair that KMS generates.
        You will use this public key to encrypt ("wrap") your key material while it's in transit to KMS. A import tok

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetParametersForImport"),
            headers=[
                param[XAmzTargetGetParametersForImportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_parameters_for_import_error_mapper,
            request_options=request_options,
        )

    async def get_public_key(
        self, x_amz_target: XAmzTargetGetPublicKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPublicKeyErrorBody]:
        """Returns the public key of an asymmetric KMS key. Unlike the private key of a asymmetric KMS key, which never
        leaves KMS unencrypted, callers with kms:GetPublicKey permission can download the public key of an asymmetric
        KMS key. You can share the public key to allow others to encrypt messages and verify signatures outside of KMS.
        For information about asymmetric KMS keys, see Asymmetric KMS keys in the Key Management Service Developer
        Guide. You do not need to download the public key. Instead, you can use the public key within KMS by calling the
        Encrypt, ReEncrypt, or Verify operations with the identifier of an asymmetric KMS key. When you use the public
        key within KMS, you benefit from the authentication, authorization, and logging that are part of every KMS
        operation. You also reduce of risk of encrypting data that cannot be decrypted. These features are not effective
        outside of KMS. To help you use the public key safely outside of KMS, GetPublicKey returns important information
        about the public key in the response, including: KeySpec: The type of key material in the public key, such as
        RSA_4096 or ECC_NIST_P521. KeyUsage: Whether the key is used for encryption, signing, or derivi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPublicKey"),
            headers=[
                param[XAmzTargetGetPublicKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_public_key_error_mapper,
            request_options=request_options,
        )

    async def import_key_material(
        self,
        x_amz_target: XAmzTargetImportKeyMaterialOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ImportKeyMaterialErrorBody]:
        """Imports or reimports key material into an existing KMS key that was created without key material. You can
        also use this operation to set or update the expiration model and expiration date of the imported key material.
        By default, KMS creates KMS keys with key material that it generates. You can also generate and import your own
        key material. For more information about importing key material, see Importing key material. For asymmetric and
        HMAC keys, you cannot change the key material after the initial import. You can import multiple key materials
        into symmetric encryption keys and rotate the key material on demand using RotateKeyOnDemand. You can import new
        key materials into multi-Region symmetric encryption keys. To do so, you must import the new key material into
        the primary Region key. Then you can import the same key materials into the replica Region keys. You cannot
        directly import new key material into the replica Region keys. To import new key material for a multi-Region
        symmetric key, you’ll need to complete the following: Call ImportKeyMaterial on the primary Region key with the
        ImportTypeset to NEW_KEY_MATERIAL. Call ImportKeyMaterial on the replica Region key with the Im

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ImportKeyMaterial"),
            headers=[
                param[XAmzTargetImportKeyMaterialOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=import_key_material_error_mapper,
            request_options=request_options,
        )

    async def list_aliases(
        self, x_amz_target: XAmzTargetListAliasesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAliasesErrorBody]:
        """Gets a list of aliases in the caller's Amazon Web Services account and region. For more information about
        aliases, see CreateAlias. By default, the ListAliases operation returns all aliases in the account and region.
        To get only the aliases associated with a particular KMS key, use the KeyId parameter. The ListAliases response
        can include aliases that you created and associated with your customer managed keys, and aliases that Amazon Web
        Services created and associated with Amazon Web Services managed keys in your account. You can recognize Amazon
        Web Services aliases because their names have the format aws/, such as aws/dynamodb. The response might also
        include aliases that have no TargetKeyId field. These are predefined aliases that Amazon Web Services has
        created but has not yet associated with a KMS key. Aliases that Amazon Web Services creates in your account,
        including predefined aliases, do not count against your KMS aliases quota. Cross-account use: No. ListAliases
        does not return aliases in other Amazon Web Services accounts. Required permissions: kms:ListAliases (IAM
        policy) For details, see Controlling access to aliases in the Key Management Service Developer Guide. Rela

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAliases"),
            headers=[
                param[XAmzTargetListAliasesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_aliases_error_mapper,
            request_options=request_options,
        )

    async def list_resource_tags(
        self, x_amz_target: XAmzTargetListResourceTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListResourceTagsErrorBody]:
        """Returns all tags on the specified KMS key. For general information about tags, including the format and
        syntax, see Tagging Amazon Web Services resources in the Amazon Web Services General Reference. For information
        about using tags in KMS, see Tags in KMS. Cross-account use: No. You cannot perform this operation on a KMS key
        in a different Amazon Web Services account. Required permissions: kms:ListResourceTags (key policy) Related
        operations: CreateKey ReplicateKey TagResource UntagResource Eventual consistency: The KMS API follows an
        eventual consistency model. For more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListResourceTags"),
            headers=[
                param[XAmzTargetListResourceTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_resource_tags_error_mapper,
            request_options=request_options,
        )

    async def list_retirable_grants(
        self,
        x_amz_target: XAmzTargetListRetirableGrantsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRetirableGrantsErrorBody]:
        """Returns information about all grants in the Amazon Web Services account and Region that have the specified
        retiring principal or retiring service principal. You can specify any principal in your Amazon Web Services
        account. The grants that are returned include grants for KMS keys in your Amazon Web Services account and other
        Amazon Web Services accounts. You might use this operation to determine which grants you may retire. To retire a
        grant, use the RetireGrant operation. For detailed information about grants, including grant terminology, see
        Grants in KMS in the Key Management Service Developer Guide . For examples of creating grants in several
        programming languages, see Use CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: You must
        specify a principal in your Amazon Web Services account. This operation returns a list of grants where the
        retiring principal specified in the ListRetirableGrants request is the same retiring principal on the grant.
        This can include grants on KMS keys owned by other Amazon Web Services accounts, but you do not need
        kms:ListRetirableGrants permission (or any other additional permission) in any Amazon Web Services account other
        than

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRetirableGrants"),
            headers=[
                param[XAmzTargetListRetirableGrantsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_retirable_grants_error_mapper,
            request_options=request_options,
        )

    async def re_encrypt2(
        self, x_amz_target: XAmzTargetReEncryptOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReEncrypt2ErrorBody]:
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
            error_mapper=re_encrypt2_error_mapper,
            request_options=request_options,
        )

    async def schedule_key_deletion2(
        self,
        x_amz_target: XAmzTargetScheduleKeyDeletionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ScheduleKeyDeletion2ErrorBody]:
        """Schedules the deletion of a KMS key. By default, KMS applies a waiting period of 30 days, but you can specify
        a waiting period of 7-30 days. When this operation is successful, the key state of the KMS key changes to
        PendingDeletion and the key can't be used in any cryptographic operations. It remains in this state for the
        duration of the waiting period. Before the waiting period ends, you can use CancelKeyDeletion to cancel the
        deletion of the KMS key. After the waiting period ends, KMS deletes the KMS key, its key material, and all KMS
        data associated with it, including all aliases that refer to it. Deleting a KMS key is a destructive and
        potentially dangerous operation. When a KMS key is deleted, all data that was encrypted under the KMS key is
        unrecoverable. (The only exception is a multi-Region replica key, or an asymmetric or HMAC KMS key with imported
        key material.) To prevent the use of a KMS key without deleting it, use DisableKey. You can schedule the
        deletion of a multi-Region primary key and its replica keys at any time. However, KMS will not delete a
        multi-Region primary key with existing replica keys. If you schedule the deletion of a primary key with
        replicas, its key

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ScheduleKeyDeletion"),
            headers=[
                param[XAmzTargetScheduleKeyDeletionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=schedule_key_deletion2_error_mapper,
            request_options=request_options,
        )

    async def sign2(
        self, x_amz_target: XAmzTargetSignOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, Sign2ErrorBody]:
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
            error_mapper=sign2_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds or edits tags on a customer managed key. Tagging or untagging a KMS key can allow or deny permission to
        the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide. Each tag consists of a
        tag key and a tag value, both of which are case-sensitive strings. The tag value can be an empty (null) string.
        To add a tag, specify a new tag key and a tag value. To edit a tag, specify an existing tag key and a new tag
        value. You can use this operation to tag a customer managed key, but you cannot tag an Amazon Web Services
        managed key, an Amazon Web Services owned key, a custom key store, or an alias. You can also add tags to a KMS
        key while creating it (CreateKey) or replicating it (ReplicateKey). For information about using tags in KMS, see
        Tagging keys. For general information about tags, including the format and syntax, see Tagging Amazon Web
        Services resources in the Amazon Web Services General Reference. The KMS key that you use for this operation
        must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service
        Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Ama

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Deletes tags from a customer managed key. To delete a tag, specify the tag key and the KMS key. Tagging or
        untagging a KMS key can allow or deny permission to the KMS key. For details, see ABAC for KMS in the Key
        Management Service Developer Guide. When it succeeds, the UntagResource operation doesn't return any output.
        Also, if the specified tag key isn't found on the KMS key, it doesn't throw an exception or return a response.
        To confirm that the operation worked, use the ListResourceTags operation. For information about using tags in
        KMS, see Tagging keys. For general information about tags, including the format and syntax, see Tagging Amazon
        Web Services resources in the Amazon Web Services General Reference. The KMS key that you use for this operation
        must be in a compatible key state. For details, see Key states of KMS keys in the Key Management Service
        Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web
        Services account. Required permissions: kms:UntagResource (key policy) Related operations CreateKey
        ListResourceTags ReplicateKey TagResource Eventual consistency: The KMS API follows an eventual consistency
        model.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_key_description(
        self,
        x_amz_target: XAmzTargetUpdateKeyDescriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateKeyDescriptionErrorBody]:
        """Updates the description of a KMS key. To see the description of a KMS key, use DescribeKey. The KMS key that
        you use for this operation must be in a compatible key state. For details, see Key states of KMS keys in the Key
        Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a
        different Amazon Web Services account. Required permissions: kms:UpdateKeyDescription (key policy) Related
        operations CreateKey DescribeKey Eventual consistency: The KMS API follows an eventual consistency model. For
        more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateKeyDescription"),
            headers=[
                param[XAmzTargetUpdateKeyDescriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_key_description_error_mapper,
            request_options=request_options,
        )

    async def update_primary_region(
        self,
        x_amz_target: XAmzTargetUpdatePrimaryRegionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePrimaryRegionErrorBody]:
        """Changes the primary key of a multi-Region key. This operation changes the replica key in the specified Region
        to a primary key and changes the former primary key to a replica key. For example, suppose you have a primary
        key in us-east-1 and a replica key in eu-west-2. If you run UpdatePrimaryRegion with a PrimaryRegion value of
        eu-west-2, the primary key is now the key in eu-west-2, and the key in us-east-1 becomes a replica key. For
        details, see Change the primary key in a set of multi-Region keys in the Key Management Service Developer Guide.
        This operation supports multi-Region keys, an KMS feature that lets you create multiple interoperable KMS keys
        in different Amazon Web Services Regions. Because these KMS keys have the same key ID, key material, and other
        metadata, you can use them interchangeably to encrypt data in one Amazon Web Services Region and decrypt it in a
        different Amazon Web Services Region without re-encrypting the data or making a cross-Region call. For more
        information about multi-Region keys, see Multi-Region keys in KMS in the Key Management Service Developer Guide.
        The primary key of a multi-Region key is the source for properties that are always shared by

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePrimaryRegion"),
            headers=[
                param[XAmzTargetUpdatePrimaryRegionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_primary_region_error_mapper,
            request_options=request_options,
        )

    async def verify2(
        self, x_amz_target: XAmzTargetVerifyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, Verify2ErrorBody]:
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
            error_mapper=verify2_error_mapper,
            request_options=request_options,
        )

    async def verify_mac2(
        self, x_amz_target: XAmzTargetVerifyMacOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifyMac2ErrorBody]:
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
            error_mapper=verify_mac2_error_mapper,
            request_options=request_options,
        )
