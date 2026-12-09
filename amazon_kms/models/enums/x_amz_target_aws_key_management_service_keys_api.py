from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKeyManagementServiceKeysApi(str, Enum):
    TRENT_SERVICE_CREATE_KEY = "TrentService.CreateKey"

    __str__ = str.__str__


XAmzTargetAwsKeyManagementServiceKeysApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKeyManagementServiceKeysApi | str, open_enum_validator(XAmzTargetAwsKeyManagementServiceKeysApi)
]
