from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeySpec(str, Enum):
    """Specifies the length of the data key. Use AES_128 to generate a 128-bit symmetric key, or AES_256 to generate a
    256-bit symmetric key. You must specify either the KeySpec or the NumberOfBytes parameter (but not both) in every
    GenerateDataKey request."""

    AES_256 = "AES_256"
    AES_128 = "AES_128"

    __str__ = str.__str__


KeySpecOrStr: TypeAlias = Annotated[KeySpec | str, open_enum_validator(KeySpec)]
