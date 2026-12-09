from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetKeyLastUsage(str, Enum):
    TRENT_SERVICE_GET_KEY_LAST_USAGE = "TrentService.GetKeyLastUsage"

    __str__ = str.__str__


XAmzTargetGetKeyLastUsageOrStr: TypeAlias = Annotated[
    XAmzTargetGetKeyLastUsage | str, open_enum_validator(XAmzTargetGetKeyLastUsage)
]
