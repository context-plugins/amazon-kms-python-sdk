from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEncapsulate(str, Enum):
    TRENT_SERVICE_ENCAPSULATE = "TrentService.Encapsulate"

    __str__ = str.__str__


XAmzTargetEncapsulateOrStr: TypeAlias = Annotated[
    XAmzTargetEncapsulate | str, open_enum_validator(XAmzTargetEncapsulate)
]
