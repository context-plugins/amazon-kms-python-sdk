from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCancelKeyDeletion(str, Enum):
    TRENT_SERVICE_CANCEL_KEY_DELETION = "TrentService.CancelKeyDeletion"

    __str__ = str.__str__


XAmzTargetCancelKeyDeletionOrStr: TypeAlias = Annotated[
    XAmzTargetCancelKeyDeletion | str, open_enum_validator(XAmzTargetCancelKeyDeletion)
]
