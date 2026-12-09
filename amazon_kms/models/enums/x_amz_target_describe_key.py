from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeKey(str, Enum):
    TRENT_SERVICE_DESCRIBE_KEY = "TrentService.DescribeKey"

    __str__ = str.__str__


XAmzTargetDescribeKeyOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeKey | str, open_enum_validator(XAmzTargetDescribeKey)
]
