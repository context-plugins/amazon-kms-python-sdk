from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncapsulationAlgorithmEncapsulateResponse(str, Enum):
    """The key encapsulation algorithm used to generate the shared secret."""

    ML_KEM = "ML_KEM"

    __str__ = str.__str__


EncapsulationAlgorithmEncapsulateResponseOrStr: TypeAlias = Annotated[
    EncapsulationAlgorithmEncapsulateResponse | str, open_enum_validator(EncapsulationAlgorithmEncapsulateResponse)
]
