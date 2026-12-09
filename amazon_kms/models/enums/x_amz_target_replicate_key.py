from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetReplicateKey(str, Enum):
    TRENT_SERVICE_REPLICATE_KEY = "TrentService.ReplicateKey"

    __str__ = str.__str__


XAmzTargetReplicateKeyOrStr: TypeAlias = Annotated[
    XAmzTargetReplicateKey | str, open_enum_validator(XAmzTargetReplicateKey)
]
