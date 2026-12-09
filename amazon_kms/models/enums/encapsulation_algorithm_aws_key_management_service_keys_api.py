from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncapsulationAlgorithmAwsKeyManagementServiceKeysApi(str, Enum):
    ML_KEM = "ML_KEM"

    __str__ = str.__str__


EncapsulationAlgorithmAwsKeyManagementServiceKeysApiOrStr: TypeAlias = Annotated[
    EncapsulationAlgorithmAwsKeyManagementServiceKeysApi | str,
    open_enum_validator(EncapsulationAlgorithmAwsKeyManagementServiceKeysApi),
]
