from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGenerateRandom(str, Enum):
    TRENT_SERVICE_GENERATE_RANDOM = "TrentService.GenerateRandom"

    __str__ = str.__str__


XAmzTargetGenerateRandomOrStr: TypeAlias = Annotated[
    XAmzTargetGenerateRandom | str, open_enum_validator(XAmzTargetGenerateRandom)
]
