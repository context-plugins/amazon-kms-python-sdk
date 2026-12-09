from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ReEncryptErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ReEncryptError:
    def map(self, status_code: int, content: bytes) -> ReEncryptErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


re_encrypt_error_mapper: Final[ErrorMapper[ReEncryptErrorBody]] = _ReEncryptError()
