from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

Sign2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _Sign2Error:
    def map(self, status_code: int, content: bytes) -> Sign2ErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


sign2_error_mapper: Final[ErrorMapper[Sign2ErrorBody]] = _Sign2Error()
