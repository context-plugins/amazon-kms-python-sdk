from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateKeyDescription(str, Enum):
    TRENT_SERVICE_UPDATE_KEY_DESCRIPTION = "TrentService.UpdateKeyDescription"

    __str__ = str.__str__


XAmzTargetUpdateKeyDescriptionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateKeyDescription | str, open_enum_validator(XAmzTargetUpdateKeyDescription)
]
