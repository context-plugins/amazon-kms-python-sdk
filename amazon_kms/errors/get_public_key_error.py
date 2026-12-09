from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPublicKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPublicKeyError:
    def map(self, status_code: int, content: bytes) -> GetPublicKeyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_public_key_error_mapper: Final[ErrorMapper[GetPublicKeyErrorBody]] = _GetPublicKeyError()
