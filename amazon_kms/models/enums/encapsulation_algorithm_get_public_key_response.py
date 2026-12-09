from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncapsulationAlgorithmGetPublicKeyResponse(str, Enum):
    ML_KEM = "ML_KEM"

    __str__ = str.__str__


EncapsulationAlgorithmGetPublicKeyResponseOrStr: TypeAlias = Annotated[
    EncapsulationAlgorithmGetPublicKeyResponse | str, open_enum_validator(EncapsulationAlgorithmGetPublicKeyResponse)
]
