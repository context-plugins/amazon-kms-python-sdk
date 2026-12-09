from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCustomKeyStore(str, Enum):
    TRENT_SERVICE_DELETE_CUSTOM_KEY_STORE = "TrentService.DeleteCustomKeyStore"

    __str__ = str.__str__


XAmzTargetDeleteCustomKeyStoreOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCustomKeyStore | str, open_enum_validator(XAmzTargetDeleteCustomKeyStore)
]
