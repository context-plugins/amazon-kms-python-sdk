from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListResourceTags(str, Enum):
    TRENT_SERVICE_LIST_RESOURCE_TAGS = "TrentService.ListResourceTags"

    __str__ = str.__str__


XAmzTargetListResourceTagsOrStr: TypeAlias = Annotated[
    XAmzTargetListResourceTags | str, open_enum_validator(XAmzTargetListResourceTags)
]
