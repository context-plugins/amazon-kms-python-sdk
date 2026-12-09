from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGenerateDataKeyWithoutPlaintext(str, Enum):
    TRENT_SERVICE_GENERATE_DATA_KEY_WITHOUT_PLAINTEXT = "TrentService.GenerateDataKeyWithoutPlaintext"

    __str__ = str.__str__


XAmzTargetGenerateDataKeyWithoutPlaintextOrStr: TypeAlias = Annotated[
    XAmzTargetGenerateDataKeyWithoutPlaintext | str, open_enum_validator(XAmzTargetGenerateDataKeyWithoutPlaintext)
]
