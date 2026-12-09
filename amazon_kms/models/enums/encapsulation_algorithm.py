from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncapsulationAlgorithm(str, Enum):
    """The key encapsulation algorithm used to recover the shared secret."""

    ML_KEM = "ML_KEM"

    __str__ = str.__str__


EncapsulationAlgorithmOrStr: TypeAlias = Annotated[
    EncapsulationAlgorithm | str, open_enum_validator(EncapsulationAlgorithm)
]
