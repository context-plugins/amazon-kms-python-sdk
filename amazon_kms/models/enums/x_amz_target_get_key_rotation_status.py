from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetKeyRotationStatus(str, Enum):
    TRENT_SERVICE_GET_KEY_ROTATION_STATUS = "TrentService.GetKeyRotationStatus"

    __str__ = str.__str__


XAmzTargetGetKeyRotationStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetKeyRotationStatus | str, open_enum_validator(XAmzTargetGetKeyRotationStatus)
]
