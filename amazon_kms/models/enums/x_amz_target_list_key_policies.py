from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListKeyPolicies(str, Enum):
    TRENT_SERVICE_LIST_KEY_POLICIES = "TrentService.ListKeyPolicies"

    __str__ = str.__str__


XAmzTargetListKeyPoliciesOrStr: TypeAlias = Annotated[
    XAmzTargetListKeyPolicies | str, open_enum_validator(XAmzTargetListKeyPolicies)
]
