from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeriveSharedSecretErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeriveSharedSecretError:
    def map(self, status_code: int, content: bytes) -> DeriveSharedSecretErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


derive_shared_secret_error_mapper: Final[ErrorMapper[DeriveSharedSecretErrorBody]] = _DeriveSharedSecretError()
