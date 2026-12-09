from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdatePrimaryRegion(str, Enum):
    TRENT_SERVICE_UPDATE_PRIMARY_REGION = "TrentService.UpdatePrimaryRegion"

    __str__ = str.__str__


XAmzTargetUpdatePrimaryRegionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdatePrimaryRegion | str, open_enum_validator(XAmzTargetUpdatePrimaryRegion)
]
