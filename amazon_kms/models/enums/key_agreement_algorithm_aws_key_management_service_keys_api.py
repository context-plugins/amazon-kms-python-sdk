from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyAgreementAlgorithmAwsKeyManagementServiceKeysApi(str, Enum):
    ECDH = "ECDH"

    __str__ = str.__str__


KeyAgreementAlgorithmAwsKeyManagementServiceKeysApiOrStr: TypeAlias = Annotated[
    KeyAgreementAlgorithmAwsKeyManagementServiceKeysApi | str,
    open_enum_validator(KeyAgreementAlgorithmAwsKeyManagementServiceKeysApi),
]
