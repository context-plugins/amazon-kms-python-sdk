from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRetireGrant(str, Enum):
    TRENT_SERVICE_RETIRE_GRANT = "TrentService.RetireGrant"

    __str__ = str.__str__


XAmzTargetRetireGrantOrStr: TypeAlias = Annotated[
    XAmzTargetRetireGrant | str, open_enum_validator(XAmzTargetRetireGrant)
]
