from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DryRunModifier(str, Enum):
    IGNORE_CIPHERTEXT = "IGNORE_CIPHERTEXT"

    __str__ = str.__str__


DryRunModifierOrStr: TypeAlias = Annotated[DryRunModifier | str, open_enum_validator(DryRunModifier)]
