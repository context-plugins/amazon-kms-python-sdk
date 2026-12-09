from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetReEncrypt(str, Enum):
    TRENT_SERVICE_RE_ENCRYPT = "TrentService.ReEncrypt"

    __str__ = str.__str__


XAmzTargetReEncryptOrStr: TypeAlias = Annotated[XAmzTargetReEncrypt | str, open_enum_validator(XAmzTargetReEncrypt)]
