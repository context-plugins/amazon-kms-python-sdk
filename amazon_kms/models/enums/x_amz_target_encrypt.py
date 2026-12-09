from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEncrypt(str, Enum):
    TRENT_SERVICE_ENCRYPT = "TrentService.Encrypt"

    __str__ = str.__str__


XAmzTargetEncryptOrStr: TypeAlias = Annotated[XAmzTargetEncrypt | str, open_enum_validator(XAmzTargetEncrypt)]
