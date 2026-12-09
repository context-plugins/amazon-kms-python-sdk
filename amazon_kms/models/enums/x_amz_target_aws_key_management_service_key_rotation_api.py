from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKeyManagementServiceKeyRotationApi(str, Enum):
    TRENT_SERVICE_DISABLE_KEY_ROTATION = "TrentService.DisableKeyRotation"

    __str__ = str.__str__


XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKeyManagementServiceKeyRotationApi | str,
    open_enum_validator(XAmzTargetAwsKeyManagementServiceKeyRotationApi),
]
