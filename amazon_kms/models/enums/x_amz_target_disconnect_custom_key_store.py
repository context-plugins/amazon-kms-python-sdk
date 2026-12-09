from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisconnectCustomKeyStore(str, Enum):
    TRENT_SERVICE_DISCONNECT_CUSTOM_KEY_STORE = "TrentService.DisconnectCustomKeyStore"

    __str__ = str.__str__


XAmzTargetDisconnectCustomKeyStoreOrStr: TypeAlias = Annotated[
    XAmzTargetDisconnectCustomKeyStore | str, open_enum_validator(XAmzTargetDisconnectCustomKeyStore)
]
