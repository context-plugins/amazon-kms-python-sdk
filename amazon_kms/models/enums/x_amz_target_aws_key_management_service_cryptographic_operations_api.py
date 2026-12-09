from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKeyManagementServiceCryptographicOperationsApi(str, Enum):
    TRENT_SERVICE_DECAPSULATE = "TrentService.Decapsulate"

    __str__ = str.__str__


XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKeyManagementServiceCryptographicOperationsApi | str,
    open_enum_validator(XAmzTargetAwsKeyManagementServiceCryptographicOperationsApi),
]
