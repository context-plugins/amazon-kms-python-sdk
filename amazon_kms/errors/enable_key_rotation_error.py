from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableKeyRotationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableKeyRotationError:
    def map(self, status_code: int, content: bytes) -> EnableKeyRotationErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_key_rotation_error_mapper: Final[ErrorMapper[EnableKeyRotationErrorBody]] = _EnableKeyRotationError()
