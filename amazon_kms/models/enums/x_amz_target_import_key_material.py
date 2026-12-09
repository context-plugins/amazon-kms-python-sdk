from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetImportKeyMaterial(str, Enum):
    TRENT_SERVICE_IMPORT_KEY_MATERIAL = "TrentService.ImportKeyMaterial"

    __str__ = str.__str__


XAmzTargetImportKeyMaterialOrStr: TypeAlias = Annotated[
    XAmzTargetImportKeyMaterial | str, open_enum_validator(XAmzTargetImportKeyMaterial)
]
