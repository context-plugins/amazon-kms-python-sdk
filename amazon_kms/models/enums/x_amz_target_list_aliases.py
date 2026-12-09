from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAliases(str, Enum):
    TRENT_SERVICE_LIST_ALIASES = "TrentService.ListAliases"

    __str__ = str.__str__


XAmzTargetListAliasesOrStr: TypeAlias = Annotated[
    XAmzTargetListAliases | str, open_enum_validator(XAmzTargetListAliases)
]
