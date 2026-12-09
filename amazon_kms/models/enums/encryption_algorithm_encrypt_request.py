from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionAlgorithmEncryptRequest(str, Enum):
    """Specifies the encryption algorithm that KMS will use to encrypt the plaintext message. The algorithm must be
    compatible with the KMS key that you specify. This parameter is required only for asymmetric KMS keys. The default
    value, SYMMETRIC_DEFAULT, is the algorithm used for symmetric encryption KMS keys. If you are using an asymmetric
    KMS key, we recommend RSAES_OAEP_SHA_256. The SM2PKE algorithm is only available in China Regions."""

    SYMMETRIC_DEFAULT = "SYMMETRIC_DEFAULT"
    RSAES_OAEP_SHA_1 = "RSAES_OAEP_SHA_1"
    RSAES_OAEP_SHA_256 = "RSAES_OAEP_SHA_256"
    SM2_PKE = "SM2PKE"

    __str__ = str.__str__


EncryptionAlgorithmEncryptRequestOrStr: TypeAlias = Annotated[
    EncryptionAlgorithmEncryptRequest | str, open_enum_validator(EncryptionAlgorithmEncryptRequest)
]
