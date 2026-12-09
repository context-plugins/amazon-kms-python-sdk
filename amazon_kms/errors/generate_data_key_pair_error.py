from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GenerateDataKeyPairErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GenerateDataKeyPairError:
    def map(self, status_code: int, content: bytes) -> GenerateDataKeyPairErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


generate_data_key_pair_error_mapper: Final[ErrorMapper[GenerateDataKeyPairErrorBody]] = _GenerateDataKeyPairError()
