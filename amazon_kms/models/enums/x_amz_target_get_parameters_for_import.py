from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetParametersForImport(str, Enum):
    TRENT_SERVICE_GET_PARAMETERS_FOR_IMPORT = "TrentService.GetParametersForImport"

    __str__ = str.__str__


XAmzTargetGetParametersForImportOrStr: TypeAlias = Annotated[
    XAmzTargetGetParametersForImport | str, open_enum_validator(XAmzTargetGetParametersForImport)
]
