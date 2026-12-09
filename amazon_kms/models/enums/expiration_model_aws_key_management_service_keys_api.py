from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpirationModelAwsKeyManagementServiceKeysApi(str, Enum):
    """Specifies whether the KMS key's key material expires. This value is present only when Origin is EXTERNAL,
    otherwise this value is omitted."""

    KEY_MATERIAL_EXPIRES = "KEY_MATERIAL_EXPIRES"
    KEY_MATERIAL_DOES_NOT_EXPIRE = "KEY_MATERIAL_DOES_NOT_EXPIRE"

    __str__ = str.__str__


ExpirationModelAwsKeyManagementServiceKeysApiOrStr: TypeAlias = Annotated[
    ExpirationModelAwsKeyManagementServiceKeysApi | str,
    open_enum_validator(ExpirationModelAwsKeyManagementServiceKeysApi),
]
