from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetVerifyMac(str, Enum):
    TRENT_SERVICE_VERIFY_MAC = "TrentService.VerifyMac"

    __str__ = str.__str__


XAmzTargetVerifyMacOrStr: TypeAlias = Annotated[XAmzTargetVerifyMac | str, open_enum_validator(XAmzTargetVerifyMac)]
