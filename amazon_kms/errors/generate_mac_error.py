from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GenerateMacErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GenerateMacError:
    def map(self, status_code: int, content: bytes) -> GenerateMacErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


generate_mac_error_mapper: Final[ErrorMapper[GenerateMacErrorBody]] = _GenerateMacError()
