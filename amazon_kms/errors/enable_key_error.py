from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableKeyError:
    def map(self, status_code: int, content: bytes) -> EnableKeyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_key_error_mapper: Final[ErrorMapper[EnableKeyErrorBody]] = _EnableKeyError()
