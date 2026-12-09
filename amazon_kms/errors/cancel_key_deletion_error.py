from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelKeyDeletionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelKeyDeletionError:
    def map(self, status_code: int, content: bytes) -> CancelKeyDeletionErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_key_deletion_error_mapper: Final[ErrorMapper[CancelKeyDeletionErrorBody]] = _CancelKeyDeletionError()
