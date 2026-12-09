from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateAliasErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateAliasError:
    def map(self, status_code: int, content: bytes) -> CreateAliasErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_alias_error_mapper: Final[ErrorMapper[CreateAliasErrorBody]] = _CreateAliasError()
