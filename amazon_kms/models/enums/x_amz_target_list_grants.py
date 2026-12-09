from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListGrants(str, Enum):
    TRENT_SERVICE_LIST_GRANTS = "TrentService.ListGrants"

    __str__ = str.__str__


XAmzTargetListGrantsOrStr: TypeAlias = Annotated[XAmzTargetListGrants | str, open_enum_validator(XAmzTargetListGrants)]
