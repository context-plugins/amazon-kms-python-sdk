from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.customer_master_key_spec_aws_key_management_service_operations_api import (
    CustomerMasterKeySpecAwsKeyManagementServiceOperationsApiOrStr,
)
from .enums.encapsulation_algorithm_get_public_key_response import EncapsulationAlgorithmGetPublicKeyResponseOrStr
from .enums.encryption_algorithm_get_public_key_response import EncryptionAlgorithmGetPublicKeyResponseOrStr
from .enums.key_agreement_algorithm_get_public_key_response import KeyAgreementAlgorithmGetPublicKeyResponseOrStr
from .enums.key_spec_get_public_key_response import KeySpecGetPublicKeyResponseOrStr
from .enums.key_usage_aws_key_management_service_operations_api import KeyUsageAwsKeyManagementServiceOperationsApiOrStr
from .enums.signing_algorithm_aws_key_management_service_keys_api import (
    SigningAlgorithmAwsKeyManagementServiceKeysApiOrStr,
)


class GetPublicKeyResponse(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The Amazon Resource Name (key ARN) of the asymmetric KMS key from which the public key was downloaded."""

    public_key: Optional[str] = Field(default=UNSET, alias="PublicKey")
    """The exported public key. The value is a DER-encoded X.509 public key, also known as SubjectPublicKeyInfo (SPKI),
    as defined in RFC 5280. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded.
    Otherwise, it is not Base64-encoded."""

    customer_master_key_spec: Optional[CustomerMasterKeySpecAwsKeyManagementServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="CustomerMasterKeySpec"
    )
    """Instead, use the KeySpec field in the GetPublicKey response. The KeySpec and CustomerMasterKeySpec fields have
    the same value. We recommend that you use the KeySpec field in your code. However, to avoid breaking changes, KMS
    supports both fields."""

    key_spec: Optional[KeySpecGetPublicKeyResponseOrStr] = Field(default=UNSET, alias="KeySpec")
    """The type of the of the public key that was downloaded."""

    key_usage: Optional[KeyUsageAwsKeyManagementServiceOperationsApiOrStr] = Field(default=UNSET, alias="KeyUsage")
    """The permitted use of the public key. Valid values for asymmetric key pairs are ENCRYPT_DECRYPT, SIGN_VERIFY, and
    KEY_AGREEMENT. This information is critical. For example, if a public key with SIGN_VERIFY key usage encrypts data
    outside of KMS, the ciphertext cannot be decrypted."""

    encryption_algorithms: Optional[list[EncryptionAlgorithmGetPublicKeyResponseOrStr]] = Field(
        default=UNSET, alias="EncryptionAlgorithms"
    )
    """The encryption algorithms that KMS supports for this key. This information is critical. If a public key encrypts
    data outside of KMS by using an unsupported encryption algorithm, the ciphertext cannot be decrypted. This field
    appears in the response only when the KeyUsage of the public key is ENCRYPT_DECRYPT."""

    signing_algorithms: Optional[list[SigningAlgorithmAwsKeyManagementServiceKeysApiOrStr]] = Field(
        default=UNSET, alias="SigningAlgorithms"
    )
    """The signing algorithms that KMS supports for this key. This field appears in the response only when the KeyUsage
    of the public key is SIGN_VERIFY."""

    key_agreement_algorithms: Optional[list[KeyAgreementAlgorithmGetPublicKeyResponseOrStr]] = Field(
        default=UNSET, alias="KeyAgreementAlgorithms"
    )
    """The key agreement algorithm used to derive a shared secret. This field is present only when the KMS key has a
    KeyUsage value of KEY_AGREEMENT."""

    encapsulation_algorithms: Optional[list[EncapsulationAlgorithmGetPublicKeyResponseOrStr]] = Field(
        default=UNSET, alias="EncapsulationAlgorithms"
    )
    """The key encapsulation algorithm used to establish a shared secret. This field is present only when the KMS key
    has a KeyUsage value of ENCAPSULATE_DECAPSULATE."""


class GetPublicKeyResponseDict(TypedDict):
    key_id: NotRequired[str]
    public_key: NotRequired[str]
    customer_master_key_spec: NotRequired[CustomerMasterKeySpecAwsKeyManagementServiceOperationsApiOrStr]
    key_spec: NotRequired[KeySpecGetPublicKeyResponseOrStr]
    key_usage: NotRequired[KeyUsageAwsKeyManagementServiceOperationsApiOrStr]
    encryption_algorithms: NotRequired[list[EncryptionAlgorithmGetPublicKeyResponseOrStr]]
    signing_algorithms: NotRequired[list[SigningAlgorithmAwsKeyManagementServiceKeysApiOrStr]]
    key_agreement_algorithms: NotRequired[list[KeyAgreementAlgorithmGetPublicKeyResponseOrStr]]
    encapsulation_algorithms: NotRequired[list[EncapsulationAlgorithmGetPublicKeyResponseOrStr]]
