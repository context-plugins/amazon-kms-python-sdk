from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDecrypt(str, Enum):
    TRENT_SERVICE_DECRYPT = "TrentService.Decrypt"

    __str__ = str.__str__


XAmzTargetDecryptOrStr: TypeAlias = Annotated[XAmzTargetDecrypt | str, open_enum_validator(XAmzTargetDecrypt)]
