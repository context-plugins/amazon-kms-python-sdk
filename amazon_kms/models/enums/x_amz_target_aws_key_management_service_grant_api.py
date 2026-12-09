from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKeyManagementServiceGrantApi(str, Enum):
    TRENT_SERVICE_CREATE_GRANT = "TrentService.CreateGrant"

    __str__ = str.__str__


XAmzTargetAwsKeyManagementServiceGrantApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKeyManagementServiceGrantApi | str, open_enum_validator(XAmzTargetAwsKeyManagementServiceGrantApi)
]
