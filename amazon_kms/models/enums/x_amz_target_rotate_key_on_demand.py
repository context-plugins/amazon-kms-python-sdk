from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRotateKeyOnDemand(str, Enum):
    TRENT_SERVICE_ROTATE_KEY_ON_DEMAND = "TrentService.RotateKeyOnDemand"

    __str__ = str.__str__


XAmzTargetRotateKeyOnDemandOrStr: TypeAlias = Annotated[
    XAmzTargetRotateKeyOnDemand | str, open_enum_validator(XAmzTargetRotateKeyOnDemand)
]
