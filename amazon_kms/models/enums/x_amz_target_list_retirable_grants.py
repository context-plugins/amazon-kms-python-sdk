from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRetirableGrants(str, Enum):
    TRENT_SERVICE_LIST_RETIRABLE_GRANTS = "TrentService.ListRetirableGrants"

    __str__ = str.__str__


XAmzTargetListRetirableGrantsOrStr: TypeAlias = Annotated[
    XAmzTargetListRetirableGrants | str, open_enum_validator(XAmzTargetListRetirableGrants)
]
