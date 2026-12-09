from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeriveSharedSecret2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeriveSharedSecret2Error:
    def map(self, status_code: int, content: bytes) -> DeriveSharedSecret2ErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


derive_shared_secret2_error_mapper: Final[ErrorMapper[DeriveSharedSecret2ErrorBody]] = _DeriveSharedSecret2Error()
