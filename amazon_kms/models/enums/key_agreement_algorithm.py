from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyAgreementAlgorithm(str, Enum):
    """Identifies the key agreement algorithm used to derive the shared secret."""

    ECDH = "ECDH"

    __str__ = str.__str__


KeyAgreementAlgorithmOrStr: TypeAlias = Annotated[
    KeyAgreementAlgorithm | str, open_enum_validator(KeyAgreementAlgorithm)
]
