from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WrappingKeySpec(str, Enum):
    """The type of RSA public key to return in the response. You will use this wrapping key with the specified wrapping
    algorithm to protect your key material during import. Use the longest RSA wrapping key that is practical. You cannot
    use an RSA_2048 public key to directly wrap an ECC_NIST_P521 private key. Instead, use an RSA_AES wrapping algorithm
    or choose a longer RSA public key."""

    RSA_2048 = "RSA_2048"
    RSA_3072 = "RSA_3072"
    RSA_4096 = "RSA_4096"
    SM2 = "SM2"

    __str__ = str.__str__


WrappingKeySpecOrStr: TypeAlias = Annotated[WrappingKeySpec | str, open_enum_validator(WrappingKeySpec)]
