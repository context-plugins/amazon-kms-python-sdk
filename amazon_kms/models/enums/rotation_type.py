from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RotationType(str, Enum):
    """Identifies whether the key material rotation was a scheduled automatic rotation or an on-demand rotation. This
    field is not present for the first key material or an imported key material in PENDING_ROTATION state."""

    AUTOMATIC = "AUTOMATIC"
    ON_DEMAND = "ON_DEMAND"

    __str__ = str.__str__


RotationTypeOrStr: TypeAlias = Annotated[RotationType | str, open_enum_validator(RotationType)]
