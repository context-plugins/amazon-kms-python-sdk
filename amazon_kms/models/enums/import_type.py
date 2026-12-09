from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImportType(str, Enum):
    """Indicates whether the key material being imported is previously associated with this KMS key or not. This
    parameter is optional and only usable with symmetric encryption keys. If no key material has ever been imported into
    the KMS key, and this parameter is omitted, the parameter defaults to NEW_KEY_MATERIAL. After the first key material
    is imported, if this parameter is omitted then the parameter defaults to EXISTING_KEY_MATERIAL. For multi-Region
    keys, you must first import new key material into the primary Region key. You should use the NEW_KEY_MATERIAL import
    type when importing key materi"""

    NEW_KEY_MATERIAL = "NEW_KEY_MATERIAL"
    EXISTING_KEY_MATERIAL = "EXISTING_KEY_MATERIAL"

    __str__ = str.__str__


ImportTypeOrStr: TypeAlias = Annotated[ImportType | str, open_enum_validator(ImportType)]
