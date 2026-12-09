from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageType(str, Enum):
    """Tells KMS whether the value of the Message parameter should be hashed as part of the signing algorithm. Use RAW
    for unhashed messages; use DIGEST for message digests, which are already hashed; use EXTERNAL_MU for 64-byte
    representative μ used in ML-DSA signing as defined in NIST FIPS 204 Section 6.2. When the value of MessageType is
    RAW, KMS uses the standard signing algorithm, which begins with a hash function. When the value is DIGEST, KMS skips
    the hashing step in the signing algorithm. When the value is EXTERNAL_MU KMS skips the concatenated hashing of the
    public key hash and the message d"""

    RAW = "RAW"
    DIGEST = "DIGEST"
    EXTERNAL_MU = "EXTERNAL_MU"

    __str__ = str.__str__


MessageTypeOrStr: TypeAlias = Annotated[MessageType | str, open_enum_validator(MessageType)]
