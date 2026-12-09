from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeCustomKeyStores(str, Enum):
    TRENT_SERVICE_DESCRIBE_CUSTOM_KEY_STORES = "TrentService.DescribeCustomKeyStores"

    __str__ = str.__str__


XAmzTargetDescribeCustomKeyStoresOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeCustomKeyStores | str, open_enum_validator(XAmzTargetDescribeCustomKeyStores)
]
