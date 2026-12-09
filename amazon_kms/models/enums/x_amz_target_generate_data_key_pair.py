from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGenerateDataKeyPair(str, Enum):
    TRENT_SERVICE_GENERATE_DATA_KEY_PAIR = "TrentService.GenerateDataKeyPair"

    __str__ = str.__str__


XAmzTargetGenerateDataKeyPairOrStr: TypeAlias = Annotated[
    XAmzTargetGenerateDataKeyPair | str, open_enum_validator(XAmzTargetGenerateDataKeyPair)
]
