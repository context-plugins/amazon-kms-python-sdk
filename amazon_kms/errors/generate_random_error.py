from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GenerateRandomErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GenerateRandomError:
    def map(self, status_code: int, content: bytes) -> GenerateRandomErrorBody:
        match status_code:
            case 400 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


generate_random_error_mapper: Final[ErrorMapper[GenerateRandomErrorBody]] = _GenerateRandomError()
