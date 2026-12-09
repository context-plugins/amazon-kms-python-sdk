from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GenerateDataKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GenerateDataKeyError:
    def map(self, status_code: int, content: bytes) -> GenerateDataKeyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


generate_data_key_error_mapper: Final[ErrorMapper[GenerateDataKeyErrorBody]] = _GenerateDataKeyError()
