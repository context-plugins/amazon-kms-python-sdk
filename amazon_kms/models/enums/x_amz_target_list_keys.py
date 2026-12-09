from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListKeys(str, Enum):
    TRENT_SERVICE_LIST_KEYS = "TrentService.ListKeys"

    __str__ = str.__str__


XAmzTargetListKeysOrStr: TypeAlias = Annotated[XAmzTargetListKeys | str, open_enum_validator(XAmzTargetListKeys)]
