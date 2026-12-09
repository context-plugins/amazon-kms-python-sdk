from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DestinationEncryptionAlgorithm(str, Enum):
    """Specifies the encryption algorithm that KMS will use to reecrypt the data after it has decrypted it. The default
    value, SYMMETRIC_DEFAULT, represents the encryption algorithm used for symmetric encryption KMS keys. This parameter
    is required only when the destination KMS key is an asymmetric KMS key."""

    SYMMETRIC_DEFAULT = "SYMMETRIC_DEFAULT"
    RSAES_OAEP_SHA_1 = "RSAES_OAEP_SHA_1"
    RSAES_OAEP_SHA_256 = "RSAES_OAEP_SHA_256"
    SM2_PKE = "SM2PKE"

    __str__ = str.__str__


DestinationEncryptionAlgorithmOrStr: TypeAlias = Annotated[
    DestinationEncryptionAlgorithm | str, open_enum_validator(DestinationEncryptionAlgorithm)
]
