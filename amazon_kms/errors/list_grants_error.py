from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListGrantsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListGrantsError:
    def map(self, status_code: int, content: bytes) -> ListGrantsErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_grants_error_mapper: Final[ErrorMapper[ListGrantsErrorBody]] = _ListGrantsError()
