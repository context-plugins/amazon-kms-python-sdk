from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EncapsulateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EncapsulateError:
    def map(self, status_code: int, content: bytes) -> EncapsulateErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


encapsulate_error_mapper: Final[ErrorMapper[EncapsulateErrorBody]] = _EncapsulateError()
