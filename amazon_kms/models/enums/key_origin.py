from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyOrigin(str, Enum):
    """The source of the key material for the specified KMS key. When this value is AWS_KMS, KMS created the key
    material. When this value is EXTERNAL, the key material was imported or the KMS key doesn't have any key material.
    The only valid values for DeriveSharedSecret are AWS_KMS and EXTERNAL. DeriveSharedSecret does not support KMS keys
    with a KeyOrigin value of AWS_CLOUDHSM or EXTERNAL_KEY_STORE."""

    AWS_KMS = "AWS_KMS"
    EXTERNAL = "EXTERNAL"
    AWS_CLOUDHSM = "AWS_CLOUDHSM"
    EXTERNAL_KEY_STORE = "EXTERNAL_KEY_STORE"

    __str__ = str.__str__


KeyOriginOrStr: TypeAlias = Annotated[KeyOrigin | str, open_enum_validator(KeyOrigin)]
