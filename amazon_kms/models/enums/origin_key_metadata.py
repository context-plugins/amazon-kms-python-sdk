from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OriginKeyMetadata(str, Enum):
    """The source of the key material for the KMS key. When this value is AWS_KMS, KMS created the key material. When
    this value is EXTERNAL, the key material was imported or the KMS key doesn't have any key material. When this value
    is AWS_CLOUDHSM, the key material was created in the CloudHSM cluster associated with a custom key store."""

    AWS_KMS = "AWS_KMS"
    EXTERNAL = "EXTERNAL"
    AWS_CLOUDHSM = "AWS_CLOUDHSM"
    EXTERNAL_KEY_STORE = "EXTERNAL_KEY_STORE"

    __str__ = str.__str__


OriginKeyMetadataOrStr: TypeAlias = Annotated[OriginKeyMetadata | str, open_enum_validator(OriginKeyMetadata)]
