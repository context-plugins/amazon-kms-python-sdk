from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAliasesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAliasesError:
    def map(self, status_code: int, content: bytes) -> ListAliasesErrorBody:
        match status_code:
            case 400 | 404 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_aliases_error_mapper: Final[ErrorMapper[ListAliasesErrorBody]] = _ListAliasesError()
