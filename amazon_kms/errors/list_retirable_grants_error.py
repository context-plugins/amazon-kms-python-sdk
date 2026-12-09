from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRetirableGrantsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRetirableGrantsError:
    def map(self, status_code: int, content: bytes) -> ListRetirableGrantsErrorBody:
        match status_code:
            case 400 | 404 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_retirable_grants_error_mapper: Final[ErrorMapper[ListRetirableGrantsErrorBody]] = _ListRetirableGrantsError()
