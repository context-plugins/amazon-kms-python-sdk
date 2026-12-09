from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetVerify(str, Enum):
    TRENT_SERVICE_VERIFY = "TrentService.Verify"

    __str__ = str.__str__


XAmzTargetVerifyOrStr: TypeAlias = Annotated[XAmzTargetVerify | str, open_enum_validator(XAmzTargetVerify)]
