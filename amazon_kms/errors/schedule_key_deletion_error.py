from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ScheduleKeyDeletionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ScheduleKeyDeletionError:
    def map(self, status_code: int, content: bytes) -> ScheduleKeyDeletionErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


schedule_key_deletion_error_mapper: Final[ErrorMapper[ScheduleKeyDeletionErrorBody]] = _ScheduleKeyDeletionError()
