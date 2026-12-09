from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyManager(str, Enum):
    """The manager of the KMS key. KMS keys in your Amazon Web Services account are either customer managed or Amazon
    Web Services managed. For more information about the difference, see KMS keys in the Key Management Service
    Developer Guide."""

    AWS = "AWS"
    CUSTOMER = "CUSTOMER"

    __str__ = str.__str__


KeyManagerOrStr: TypeAlias = Annotated[KeyManager | str, open_enum_validator(KeyManager)]
