from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeriveSharedSecret(str, Enum):
    TRENT_SERVICE_DERIVE_SHARED_SECRET = "TrentService.DeriveSharedSecret"

    __str__ = str.__str__


XAmzTargetDeriveSharedSecretOrStr: TypeAlias = Annotated[
    XAmzTargetDeriveSharedSecret | str, open_enum_validator(XAmzTargetDeriveSharedSecret)
]
