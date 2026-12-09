from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGenerateMac(str, Enum):
    TRENT_SERVICE_GENERATE_MAC = "TrentService.GenerateMac"

    __str__ = str.__str__


XAmzTargetGenerateMacOrStr: TypeAlias = Annotated[
    XAmzTargetGenerateMac | str, open_enum_validator(XAmzTargetGenerateMac)
]
