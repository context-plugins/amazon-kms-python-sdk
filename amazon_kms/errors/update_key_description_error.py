from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateKeyDescriptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateKeyDescriptionError:
    def map(self, status_code: int, content: bytes) -> UpdateKeyDescriptionErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_key_description_error_mapper: Final[ErrorMapper[UpdateKeyDescriptionErrorBody]] = _UpdateKeyDescriptionError()
