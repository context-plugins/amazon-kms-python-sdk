from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRevokeGrant(str, Enum):
    TRENT_SERVICE_REVOKE_GRANT = "TrentService.RevokeGrant"

    __str__ = str.__str__


XAmzTargetRevokeGrantOrStr: TypeAlias = Annotated[
    XAmzTargetRevokeGrant | str, open_enum_validator(XAmzTargetRevokeGrant)
]
