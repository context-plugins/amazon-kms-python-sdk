from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GenerateDataKey2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GenerateDataKey2Error:
    def map(self, status_code: int, content: bytes) -> GenerateDataKey2ErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


generate_data_key2_error_mapper: Final[ErrorMapper[GenerateDataKey2ErrorBody]] = _GenerateDataKey2Error()
