from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKeyManagementServiceKeyPolicyApi(str, Enum):
    TRENT_SERVICE_GET_KEY_POLICY = "TrentService.GetKeyPolicy"

    __str__ = str.__str__


XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKeyManagementServiceKeyPolicyApi | str,
    open_enum_validator(XAmzTargetAwsKeyManagementServiceKeyPolicyApi),
]
