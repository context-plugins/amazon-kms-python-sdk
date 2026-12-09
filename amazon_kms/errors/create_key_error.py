from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateKeyError:
    def map(self, status_code: int, content: bytes) -> CreateKeyErrorBody:
        match status_code:
            case 400 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_key_error_mapper: Final[ErrorMapper[CreateKeyErrorBody]] = _CreateKeyError()
