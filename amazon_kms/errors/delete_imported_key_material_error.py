from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteImportedKeyMaterialErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteImportedKeyMaterialError:
    def map(self, status_code: int, content: bytes) -> DeleteImportedKeyMaterialErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_imported_key_material_error_mapper: Final[
    ErrorMapper[DeleteImportedKeyMaterialErrorBody]
] = _DeleteImportedKeyMaterialError()
