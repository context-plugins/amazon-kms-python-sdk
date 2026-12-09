from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludeKeyMaterial(str, Enum):
    """Use this optional parameter to control which key materials associated with this key are listed in the response.
    The default value of this parameter is ROTATIONS_ONLY. If you omit this parameter, KMS returns information on the
    key materials created by automatic or on-demand key rotation. When you specify a value of ALL_KEY_MATERIAL, KMS adds
    the first key material and any imported key material pending rotation to the response. This parameter can only be
    used with KMS keys that support automatic or on-demand key rotation."""

    ALL_KEY_MATERIAL = "ALL_KEY_MATERIAL"
    ROTATIONS_ONLY = "ROTATIONS_ONLY"

    __str__ = str.__str__


IncludeKeyMaterialOrStr: TypeAlias = Annotated[IncludeKeyMaterial | str, open_enum_validator(IncludeKeyMaterial)]
