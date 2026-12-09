from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ScheduleKeyDeletion2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ScheduleKeyDeletion2Error:
    def map(self, status_code: int, content: bytes) -> ScheduleKeyDeletion2ErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


schedule_key_deletion2_error_mapper: Final[ErrorMapper[ScheduleKeyDeletion2ErrorBody]] = _ScheduleKeyDeletion2Error()
