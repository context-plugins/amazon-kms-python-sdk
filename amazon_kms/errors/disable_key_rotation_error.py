from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableKeyRotationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableKeyRotationError:
    def map(self, status_code: int, content: bytes) -> DisableKeyRotationErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_key_rotation_error_mapper: Final[ErrorMapper[DisableKeyRotationErrorBody]] = _DisableKeyRotationError()
