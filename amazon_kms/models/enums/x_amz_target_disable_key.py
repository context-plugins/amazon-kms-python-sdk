from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableKey(str, Enum):
    TRENT_SERVICE_DISABLE_KEY = "TrentService.DisableKey"

    __str__ = str.__str__


XAmzTargetDisableKeyOrStr: TypeAlias = Annotated[XAmzTargetDisableKey | str, open_enum_validator(XAmzTargetDisableKey)]
