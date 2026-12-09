from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateCustomKeyStore(str, Enum):
    TRENT_SERVICE_UPDATE_CUSTOM_KEY_STORE = "TrentService.UpdateCustomKeyStore"

    __str__ = str.__str__


XAmzTargetUpdateCustomKeyStoreOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateCustomKeyStore | str, open_enum_validator(XAmzTargetUpdateCustomKeyStore)
]
