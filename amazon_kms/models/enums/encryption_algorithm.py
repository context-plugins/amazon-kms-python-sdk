from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionAlgorithm(str, Enum):
    """Specifies the encryption algorithm that will be used to decrypt the ciphertext. Specify the same algorithm that
    was used to encrypt the data. If you specify a different algorithm, the Decrypt operation fails. This parameter is
    required only when the ciphertext was encrypted under an asymmetric KMS key. The default value, SYMMETRIC_DEFAULT,
    represents the only supported algorithm that is valid for symmetric encryption KMS keys."""

    SYMMETRIC_DEFAULT = "SYMMETRIC_DEFAULT"
    RSAES_OAEP_SHA_1 = "RSAES_OAEP_SHA_1"
    RSAES_OAEP_SHA_256 = "RSAES_OAEP_SHA_256"
    SM2_PKE = "SM2PKE"

    __str__ = str.__str__


EncryptionAlgorithmOrStr: TypeAlias = Annotated[EncryptionAlgorithm | str, open_enum_validator(EncryptionAlgorithm)]
