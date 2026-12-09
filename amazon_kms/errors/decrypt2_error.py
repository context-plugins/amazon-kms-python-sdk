from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

Decrypt2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _Decrypt2Error:
    def map(self, status_code: int, content: bytes) -> Decrypt2ErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


decrypt2_error_mapper: Final[ErrorMapper[Decrypt2ErrorBody]] = _Decrypt2Error()
