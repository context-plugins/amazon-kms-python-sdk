from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyPairSpecVariantFbrtgy(str, Enum):
    """The type of data key pair that was generated."""

    RSA_2048 = "RSA_2048"
    RSA_3072 = "RSA_3072"
    RSA_4096 = "RSA_4096"
    ECC_NIST_P256 = "ECC_NIST_P256"
    ECC_NIST_P384 = "ECC_NIST_P384"
    ECC_NIST_P521 = "ECC_NIST_P521"
    ECC_SECG_P256_K1 = "ECC_SECG_P256K1"
    SM2 = "SM2"
    ECC_NIST_EDWARDS25519 = "ECC_NIST_EDWARDS25519"
    ML_KEM_512 = "ML_KEM_512"
    ML_KEM_768 = "ML_KEM_768"
    ML_KEM_1024 = "ML_KEM_1024"

    __str__ = str.__str__


KeyPairSpecVariantFbrtgyOrStr: TypeAlias = Annotated[
    KeyPairSpecVariantFbrtgy | str, open_enum_validator(KeyPairSpecVariantFbrtgy)
]
