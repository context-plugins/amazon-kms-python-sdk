from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RevokeGrantErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RevokeGrantError:
    def map(self, status_code: int, content: bytes) -> RevokeGrantErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


revoke_grant_error_mapper: Final[ErrorMapper[RevokeGrantErrorBody]] = _RevokeGrantError()
