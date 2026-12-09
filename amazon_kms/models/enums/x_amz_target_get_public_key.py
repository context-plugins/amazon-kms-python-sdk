from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPublicKey(str, Enum):
    TRENT_SERVICE_GET_PUBLIC_KEY = "TrentService.GetPublicKey"

    __str__ = str.__str__


XAmzTargetGetPublicKeyOrStr: TypeAlias = Annotated[
    XAmzTargetGetPublicKey | str, open_enum_validator(XAmzTargetGetPublicKey)
]
