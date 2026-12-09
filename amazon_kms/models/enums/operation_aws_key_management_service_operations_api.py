from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationAwsKeyManagementServiceOperationsApi(str, Enum):
    """The last successful cryptographic operation the KMS key was used for. Absent if the key has not been used since
    KMS began tracking."""

    DECRYPT = "Decrypt"
    DERIVE_SHARED_SECRET = "DeriveSharedSecret"
    ENCRYPT = "Encrypt"
    GENERATE_DATA_KEY = "GenerateDataKey"
    GENERATE_DATA_KEY_PAIR = "GenerateDataKeyPair"
    GENERATE_DATA_KEY_PAIR_WITHOUT_PLAINTEXT = "GenerateDataKeyPairWithoutPlaintext"
    GENERATE_DATA_KEY_WITHOUT_PLAINTEXT = "GenerateDataKeyWithoutPlaintext"
    GENERATE_MAC = "GenerateMac"
    RE_ENCRYPT = "ReEncrypt"
    SIGN = "Sign"
    VERIFY = "Verify"
    VERIFY_MAC = "VerifyMac"
    ENCAPSULATE = "Encapsulate"
    DECAPSULATE = "Decapsulate"

    __str__ = str.__str__


OperationAwsKeyManagementServiceOperationsApiOrStr: TypeAlias = Annotated[
    OperationAwsKeyManagementServiceOperationsApi | str,
    open_enum_validator(OperationAwsKeyManagementServiceOperationsApi),
]
