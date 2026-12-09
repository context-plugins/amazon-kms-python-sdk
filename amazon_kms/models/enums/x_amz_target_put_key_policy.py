from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutKeyPolicy(str, Enum):
    TRENT_SERVICE_PUT_KEY_POLICY = "TrentService.PutKeyPolicy"

    __str__ = str.__str__


XAmzTargetPutKeyPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutKeyPolicy | str, open_enum_validator(XAmzTargetPutKeyPolicy)
]
