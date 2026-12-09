from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListKeyRotations(str, Enum):
    TRENT_SERVICE_LIST_KEY_ROTATIONS = "TrentService.ListKeyRotations"

    __str__ = str.__str__


XAmzTargetListKeyRotationsOrStr: TypeAlias = Annotated[
    XAmzTargetListKeyRotations | str, open_enum_validator(XAmzTargetListKeyRotations)
]
