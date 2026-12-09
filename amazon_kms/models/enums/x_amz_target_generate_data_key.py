from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGenerateDataKey(str, Enum):
    TRENT_SERVICE_GENERATE_DATA_KEY = "TrentService.GenerateDataKey"

    __str__ = str.__str__


XAmzTargetGenerateDataKeyOrStr: TypeAlias = Annotated[
    XAmzTargetGenerateDataKey | str, open_enum_validator(XAmzTargetGenerateDataKey)
]
