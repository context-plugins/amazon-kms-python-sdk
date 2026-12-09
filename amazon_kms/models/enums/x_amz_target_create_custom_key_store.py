from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateCustomKeyStore(str, Enum):
    TRENT_SERVICE_CREATE_CUSTOM_KEY_STORE = "TrentService.CreateCustomKeyStore"

    __str__ = str.__str__


XAmzTargetCreateCustomKeyStoreOrStr: TypeAlias = Annotated[
    XAmzTargetCreateCustomKeyStore | str, open_enum_validator(XAmzTargetCreateCustomKeyStore)
]
