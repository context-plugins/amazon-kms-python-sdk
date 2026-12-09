from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ReplicateKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ReplicateKeyError:
    def map(self, status_code: int, content: bytes) -> ReplicateKeyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


replicate_key_error_mapper: Final[ErrorMapper[ReplicateKeyErrorBody]] = _ReplicateKeyError()
