from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpirationModel(str, Enum):
    """Indicates if the key material is configured to automatically expire. There are two possible values for this
    field: KEY_MATERIAL_EXPIRES and KEY_MATERIAL_DOES_NOT_EXPIRE. For any key material that expires, the expiration date
    and time is indicated in ValidTo. This field is only present for symmetric encryption KMS keys with EXTERNAL
    origin."""

    KEY_MATERIAL_EXPIRES = "KEY_MATERIAL_EXPIRES"
    KEY_MATERIAL_DOES_NOT_EXPIRE = "KEY_MATERIAL_DOES_NOT_EXPIRE"

    __str__ = str.__str__


ExpirationModelOrStr: TypeAlias = Annotated[ExpirationModel | str, open_enum_validator(ExpirationModel)]
