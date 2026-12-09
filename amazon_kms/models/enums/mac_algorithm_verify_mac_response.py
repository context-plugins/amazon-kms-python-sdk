from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MacAlgorithmVerifyMacResponse(str, Enum):
    """The MAC algorithm used in the verification."""

    HMAC_SHA_224 = "HMAC_SHA_224"
    HMAC_SHA_256 = "HMAC_SHA_256"
    HMAC_SHA_384 = "HMAC_SHA_384"
    HMAC_SHA_512 = "HMAC_SHA_512"

    __str__ = str.__str__


MacAlgorithmVerifyMacResponseOrStr: TypeAlias = Annotated[
    MacAlgorithmVerifyMacResponse | str, open_enum_validator(MacAlgorithmVerifyMacResponse)
]
