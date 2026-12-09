from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateGrantErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateGrantError:
    def map(self, status_code: int, content: bytes) -> CreateGrantErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_grant_error_mapper: Final[ErrorMapper[CreateGrantErrorBody]] = _CreateGrantError()
