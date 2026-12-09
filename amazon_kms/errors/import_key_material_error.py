from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ImportKeyMaterialErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ImportKeyMaterialError:
    def map(self, status_code: int, content: bytes) -> ImportKeyMaterialErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


import_key_material_error_mapper: Final[ErrorMapper[ImportKeyMaterialErrorBody]] = _ImportKeyMaterialError()
