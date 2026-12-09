from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MacAlgorithmVerifyMacRequest(str, Enum):
    """The MAC algorithm that will be used in the verification. Enter the same MAC algorithm that was used to compute
    the HMAC. This algorithm must be supported by the HMAC KMS key identified by the KeyId parameter."""

    HMAC_SHA_224 = "HMAC_SHA_224"
    HMAC_SHA_256 = "HMAC_SHA_256"
    HMAC_SHA_384 = "HMAC_SHA_384"
    HMAC_SHA_512 = "HMAC_SHA_512"

    __str__ = str.__str__


MacAlgorithmVerifyMacRequestOrStr: TypeAlias = Annotated[
    MacAlgorithmVerifyMacRequest | str, open_enum_validator(MacAlgorithmVerifyMacRequest)
]
