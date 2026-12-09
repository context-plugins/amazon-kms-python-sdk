from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetKeyRotationStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetKeyRotationStatusError:
    def map(self, status_code: int, content: bytes) -> GetKeyRotationStatusErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_key_rotation_status_error_mapper: Final[ErrorMapper[GetKeyRotationStatusErrorBody]] = _GetKeyRotationStatusError()
