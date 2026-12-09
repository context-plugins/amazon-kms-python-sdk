from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableKeyRotation(str, Enum):
    TRENT_SERVICE_ENABLE_KEY_ROTATION = "TrentService.EnableKeyRotation"

    __str__ = str.__str__


XAmzTargetEnableKeyRotationOrStr: TypeAlias = Annotated[
    XAmzTargetEnableKeyRotation | str, open_enum_validator(XAmzTargetEnableKeyRotation)
]
