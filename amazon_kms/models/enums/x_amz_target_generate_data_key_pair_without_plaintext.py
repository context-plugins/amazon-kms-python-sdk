from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGenerateDataKeyPairWithoutPlaintext(str, Enum):
    TRENT_SERVICE_GENERATE_DATA_KEY_PAIR_WITHOUT_PLAINTEXT = "TrentService.GenerateDataKeyPairWithoutPlaintext"

    __str__ = str.__str__


XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr: TypeAlias = Annotated[
    XAmzTargetGenerateDataKeyPairWithoutPlaintext | str,
    open_enum_validator(XAmzTargetGenerateDataKeyPairWithoutPlaintext),
]
