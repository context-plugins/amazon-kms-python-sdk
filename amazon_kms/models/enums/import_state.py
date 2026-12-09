from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImportState(str, Enum):
    """Indicates if the key material is currently imported into KMS. It has two possible values: IMPORTED or
    PENDING_IMPORT. This field is only present for symmetric encryption KMS keys with EXTERNAL origin."""

    IMPORTED = "IMPORTED"
    PENDING_IMPORT = "PENDING_IMPORT"

    __str__ = str.__str__


ImportStateOrStr: TypeAlias = Annotated[ImportState | str, open_enum_validator(ImportState)]
