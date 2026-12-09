from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyMaterialState(str, Enum):
    """There are four possible values for this field: CURRENT, NON_CURRENT, PENDING_MULTI_REGION_IMPORT_AND_ROTATION and
    PENDING_ROTATION. KMS uses CURRENT key material for both encryption and decryption and NON_CURRENT key material only
    for decryption. PENDING_ROTATION identifies key material that has been imported for on-demand key rotation but the
    rotation hasn't completed. The key material state PENDING_MULTI_REGION_IMPORT_AND_ROTATION is unique to
    multi-region, symmetric encryption keys with imported key material. It indicates key material that has been imported
    into the primary Region key but n"""

    NON_CURRENT = "NON_CURRENT"
    CURRENT = "CURRENT"
    PENDING_ROTATION = "PENDING_ROTATION"
    PENDING_MULTI_REGION_IMPORT_AND_ROTATION = "PENDING_MULTI_REGION_IMPORT_AND_ROTATION"

    __str__ = str.__str__


KeyMaterialStateOrStr: TypeAlias = Annotated[KeyMaterialState | str, open_enum_validator(KeyMaterialState)]
