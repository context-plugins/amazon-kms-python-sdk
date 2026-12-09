from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetScheduleKeyDeletion(str, Enum):
    TRENT_SERVICE_SCHEDULE_KEY_DELETION = "TrentService.ScheduleKeyDeletion"

    __str__ = str.__str__


XAmzTargetScheduleKeyDeletionOrStr: TypeAlias = Annotated[
    XAmzTargetScheduleKeyDeletion | str, open_enum_validator(XAmzTargetScheduleKeyDeletion)
]
