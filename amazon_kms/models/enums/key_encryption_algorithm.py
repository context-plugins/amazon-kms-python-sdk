from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyEncryptionAlgorithm(str, Enum):
    """The encryption algorithm that KMS should use with the public key for an Amazon Web Services Nitro Enclave or
    NitroTPM to encrypt plaintext values for the response. The only valid value is RSAES_OAEP_SHA_256."""

    RSAES_OAEP_SHA_256 = "RSAES_OAEP_SHA_256"

    __str__ = str.__str__


KeyEncryptionAlgorithmOrStr: TypeAlias = Annotated[
    KeyEncryptionAlgorithm | str, open_enum_validator(KeyEncryptionAlgorithm)
]
