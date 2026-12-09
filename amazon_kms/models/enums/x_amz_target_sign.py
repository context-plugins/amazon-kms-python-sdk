from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSign(str, Enum):
    TRENT_SERVICE_SIGN = "TrentService.Sign"

    __str__ = str.__str__


XAmzTargetSignOrStr: TypeAlias = Annotated[XAmzTargetSign | str, open_enum_validator(XAmzTargetSign)]
