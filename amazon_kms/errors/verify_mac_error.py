from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

VerifyMacErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _VerifyMacError:
    def map(self, status_code: int, content: bytes) -> VerifyMacErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


verify_mac_error_mapper: Final[ErrorMapper[VerifyMacErrorBody]] = _VerifyMacError()
