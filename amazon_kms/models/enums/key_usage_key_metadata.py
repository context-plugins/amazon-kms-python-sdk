from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyUsageKeyMetadata(str, Enum):
    """The cryptographic operations for which you can use the KMS key."""

    SIGN_VERIFY = "SIGN_VERIFY"
    ENCRYPT_DECRYPT = "ENCRYPT_DECRYPT"
    GENERATE_VERIFY_MAC = "GENERATE_VERIFY_MAC"
    KEY_AGREEMENT = "KEY_AGREEMENT"
    ENCAPSULATE_DECAPSULATE = "ENCAPSULATE_DECAPSULATE"

    __str__ = str.__str__


KeyUsageKeyMetadataOrStr: TypeAlias = Annotated[KeyUsageKeyMetadata | str, open_enum_validator(KeyUsageKeyMetadata)]
