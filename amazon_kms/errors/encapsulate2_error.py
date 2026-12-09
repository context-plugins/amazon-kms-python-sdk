from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

Encapsulate2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _Encapsulate2Error:
    def map(self, status_code: int, content: bytes) -> Encapsulate2ErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


encapsulate2_error_mapper: Final[ErrorMapper[Encapsulate2ErrorBody]] = _Encapsulate2Error()
