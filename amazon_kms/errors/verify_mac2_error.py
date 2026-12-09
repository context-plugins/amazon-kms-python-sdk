from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

VerifyMac2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _VerifyMac2Error:
    def map(self, status_code: int, content: bytes) -> VerifyMac2ErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


verify_mac2_error_mapper: Final[ErrorMapper[VerifyMac2ErrorBody]] = _VerifyMac2Error()
