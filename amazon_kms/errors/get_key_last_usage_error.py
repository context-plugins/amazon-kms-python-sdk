from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetKeyLastUsageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetKeyLastUsageError:
    def map(self, status_code: int, content: bytes) -> GetKeyLastUsageErrorBody:
        match status_code:
            case 400 | 404 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_key_last_usage_error_mapper: Final[ErrorMapper[GetKeyLastUsageErrorBody]] = _GetKeyLastUsageError()
