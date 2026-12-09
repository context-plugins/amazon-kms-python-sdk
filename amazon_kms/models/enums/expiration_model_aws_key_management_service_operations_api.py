from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpirationModelAwsKeyManagementServiceOperationsApi(str, Enum):
    """Specifies whether the key material expires. The default is KEY_MATERIAL_EXPIRES. For help with this choice, see
    Setting an expiration time in the Key Management Service Developer Guide. When the value of ExpirationModel is
    KEY_MATERIAL_EXPIRES, you must specify a value for the ValidTo parameter. When value is
    KEY_MATERIAL_DOES_NOT_EXPIRE, you must omit the ValidTo parameter. You cannot change the ExpirationModel or ValidTo
    values for the current import after the request completes. To change either value, you must reimport the key
    material."""

    KEY_MATERIAL_EXPIRES = "KEY_MATERIAL_EXPIRES"
    KEY_MATERIAL_DOES_NOT_EXPIRE = "KEY_MATERIAL_DOES_NOT_EXPIRE"

    __str__ = str.__str__


ExpirationModelAwsKeyManagementServiceOperationsApiOrStr: TypeAlias = Annotated[
    ExpirationModelAwsKeyManagementServiceOperationsApi | str,
    open_enum_validator(ExpirationModelAwsKeyManagementServiceOperationsApi),
]
