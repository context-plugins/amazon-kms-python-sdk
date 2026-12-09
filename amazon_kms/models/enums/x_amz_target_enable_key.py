from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableKey(str, Enum):
    TRENT_SERVICE_ENABLE_KEY = "TrentService.EnableKey"

    __str__ = str.__str__


XAmzTargetEnableKeyOrStr: TypeAlias = Annotated[XAmzTargetEnableKey | str, open_enum_validator(XAmzTargetEnableKey)]
