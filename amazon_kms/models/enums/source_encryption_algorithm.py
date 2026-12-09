from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceEncryptionAlgorithm(str, Enum):
    """Specifies the encryption algorithm that KMS will use to decrypt the ciphertext before it is reencrypted. The
    default value, SYMMETRIC_DEFAULT, represents the algorithm used for symmetric encryption KMS keys. Specify the same
    algorithm that was used to encrypt the ciphertext. If you specify a different algorithm, the decrypt attempt fails.
    This parameter is required only when the ciphertext was encrypted under an asymmetric KMS key."""

    SYMMETRIC_DEFAULT = "SYMMETRIC_DEFAULT"
    RSAES_OAEP_SHA_1 = "RSAES_OAEP_SHA_1"
    RSAES_OAEP_SHA_256 = "RSAES_OAEP_SHA_256"
    SM2_PKE = "SM2PKE"

    __str__ = str.__str__


SourceEncryptionAlgorithmOrStr: TypeAlias = Annotated[
    SourceEncryptionAlgorithm | str, open_enum_validator(SourceEncryptionAlgorithm)
]
