from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionAlgorithmAwsKeyManagementServiceKeysApi(str, Enum):
    SYMMETRIC_DEFAULT = "SYMMETRIC_DEFAULT"
    RSAES_OAEP_SHA_1 = "RSAES_OAEP_SHA_1"
    RSAES_OAEP_SHA_256 = "RSAES_OAEP_SHA_256"
    SM2_PKE = "SM2PKE"

    __str__ = str.__str__


EncryptionAlgorithmAwsKeyManagementServiceKeysApiOrStr: TypeAlias = Annotated[
    EncryptionAlgorithmAwsKeyManagementServiceKeysApi | str,
    open_enum_validator(EncryptionAlgorithmAwsKeyManagementServiceKeysApi),
]
