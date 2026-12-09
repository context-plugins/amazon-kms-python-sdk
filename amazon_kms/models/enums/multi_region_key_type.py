from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MultiRegionKeyType(str, Enum):
    """Indicates whether the KMS key is a PRIMARY or REPLICA key."""

    PRIMARY = "PRIMARY"
    REPLICA = "REPLICA"

    __str__ = str.__str__


MultiRegionKeyTypeOrStr: TypeAlias = Annotated[MultiRegionKeyType | str, open_enum_validator(MultiRegionKeyType)]
