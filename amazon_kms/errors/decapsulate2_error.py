from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

Decapsulate2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _Decapsulate2Error:
    def map(self, status_code: int, content: bytes) -> Decapsulate2ErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


decapsulate2_error_mapper: Final[ErrorMapper[Decapsulate2ErrorBody]] = _Decapsulate2Error()
