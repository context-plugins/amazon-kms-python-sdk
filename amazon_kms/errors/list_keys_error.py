from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListKeysErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListKeysError:
    def map(self, status_code: int, content: bytes) -> ListKeysErrorBody:
        match status_code:
            case 400 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_keys_error_mapper: Final[ErrorMapper[ListKeysErrorBody]] = _ListKeysError()
