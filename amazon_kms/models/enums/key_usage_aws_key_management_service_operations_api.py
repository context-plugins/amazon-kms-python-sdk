from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyUsageAwsKeyManagementServiceOperationsApi(str, Enum):
    """The permitted use of the public key. Valid values for asymmetric key pairs are ENCRYPT_DECRYPT, SIGN_VERIFY, and
    KEY_AGREEMENT. This information is critical. For example, if a public key with SIGN_VERIFY key usage encrypts data
    outside of KMS, the ciphertext cannot be decrypted."""

    SIGN_VERIFY = "SIGN_VERIFY"
    ENCRYPT_DECRYPT = "ENCRYPT_DECRYPT"
    GENERATE_VERIFY_MAC = "GENERATE_VERIFY_MAC"
    KEY_AGREEMENT = "KEY_AGREEMENT"
    ENCAPSULATE_DECAPSULATE = "ENCAPSULATE_DECAPSULATE"

    __str__ = str.__str__


KeyUsageAwsKeyManagementServiceOperationsApiOrStr: TypeAlias = Annotated[
    KeyUsageAwsKeyManagementServiceOperationsApi | str,
    open_enum_validator(KeyUsageAwsKeyManagementServiceOperationsApi),
]
