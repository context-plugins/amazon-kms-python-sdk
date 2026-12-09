from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyUsage(str, Enum):
    """Determines the cryptographic operations for which you can use the KMS key. The default value is ENCRYPT_DECRYPT.
    This parameter is optional when you are creating a symmetric encryption KMS key; otherwise, it is required. You
    can't change the KeyUsage value after the KMS key is created. Each KMS key can have only one key usage. This follows
    key usage best practices according to NIST SP 800-57 Recommendations for Key Management, section 5.2, Key usage.
    Select only one valid value. For symmetric encryption KMS keys, omit the parameter or specify ENCRYPT_DECRYPT. For
    HMAC KMS keys (symmetric), spe"""

    SIGN_VERIFY = "SIGN_VERIFY"
    ENCRYPT_DECRYPT = "ENCRYPT_DECRYPT"
    GENERATE_VERIFY_MAC = "GENERATE_VERIFY_MAC"
    KEY_AGREEMENT = "KEY_AGREEMENT"
    ENCAPSULATE_DECAPSULATE = "ENCAPSULATE_DECAPSULATE"

    __str__ = str.__str__


KeyUsageOrStr: TypeAlias = Annotated[KeyUsage | str, open_enum_validator(KeyUsage)]
