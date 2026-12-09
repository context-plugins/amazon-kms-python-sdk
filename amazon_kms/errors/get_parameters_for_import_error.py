from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetParametersForImportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetParametersForImportError:
    def map(self, status_code: int, content: bytes) -> GetParametersForImportErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_parameters_for_import_error_mapper: Final[
    ErrorMapper[GetParametersForImportErrorBody]
] = _GetParametersForImportError()
