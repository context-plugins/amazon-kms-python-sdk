from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConnectCustomKeyStoreErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConnectCustomKeyStoreError:
    def map(self, status_code: int, content: bytes) -> ConnectCustomKeyStoreErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


connect_custom_key_store_error_mapper: Final[
    ErrorMapper[ConnectCustomKeyStoreErrorBody]
] = _ConnectCustomKeyStoreError()
