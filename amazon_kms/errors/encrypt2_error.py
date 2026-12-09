from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

Encrypt2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _Encrypt2Error:
    def map(self, status_code: int, content: bytes) -> Encrypt2ErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


encrypt2_error_mapper: Final[ErrorMapper[Encrypt2ErrorBody]] = _Encrypt2Error()
