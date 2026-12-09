from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DecapsulateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DecapsulateError:
    def map(self, status_code: int, content: bytes) -> DecapsulateErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


decapsulate_error_mapper: Final[ErrorMapper[DecapsulateErrorBody]] = _DecapsulateError()
