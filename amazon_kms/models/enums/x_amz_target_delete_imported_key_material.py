from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteImportedKeyMaterial(str, Enum):
    TRENT_SERVICE_DELETE_IMPORTED_KEY_MATERIAL = "TrentService.DeleteImportedKeyMaterial"

    __str__ = str.__str__


XAmzTargetDeleteImportedKeyMaterialOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteImportedKeyMaterial | str, open_enum_validator(XAmzTargetDeleteImportedKeyMaterial)
]
