from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

VerifyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _VerifyError:
    def map(self, status_code: int, content: bytes) -> VerifyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


verify_error_mapper: Final[ErrorMapper[VerifyErrorBody]] = _VerifyError()
