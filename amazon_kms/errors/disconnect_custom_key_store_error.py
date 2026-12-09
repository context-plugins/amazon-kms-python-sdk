from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisconnectCustomKeyStoreErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisconnectCustomKeyStoreError:
    def map(self, status_code: int, content: bytes) -> DisconnectCustomKeyStoreErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disconnect_custom_key_store_error_mapper: Final[
    ErrorMapper[DisconnectCustomKeyStoreErrorBody]
] = _DisconnectCustomKeyStoreError()
