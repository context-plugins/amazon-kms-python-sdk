from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeySpecGenerateDataKeyWithoutPlaintextRequest(str, Enum):
    """The length of the data key. Use AES_128 to generate a 128-bit symmetric key, or AES_256 to generate a 256-bit
    symmetric key."""

    AES_256 = "AES_256"
    AES_128 = "AES_128"

    __str__ = str.__str__


KeySpecGenerateDataKeyWithoutPlaintextRequestOrStr: TypeAlias = Annotated[
    KeySpecGenerateDataKeyWithoutPlaintextRequest | str,
    open_enum_validator(KeySpecGenerateDataKeyWithoutPlaintextRequest),
]
