from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GenerateDataKeyPairWithoutPlaintextErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GenerateDataKeyPairWithoutPlaintextError:
    def map(self, status_code: int, content: bytes) -> GenerateDataKeyPairWithoutPlaintextErrorBody:
        match status_code:
            case 400 | 404 | 409 | 412 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


generate_data_key_pair_without_plaintext_error_mapper: Final[
    ErrorMapper[GenerateDataKeyPairWithoutPlaintextErrorBody]
] = _GenerateDataKeyPairWithoutPlaintextError()
