from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKeyManagementServiceCustomKeyStoreApi(str, Enum):
    TRENT_SERVICE_CONNECT_CUSTOM_KEY_STORE = "TrentService.ConnectCustomKeyStore"

    __str__ = str.__str__


XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKeyManagementServiceCustomKeyStoreApi | str,
    open_enum_validator(XAmzTargetAwsKeyManagementServiceCustomKeyStoreApi),
]
