from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetKeyPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetKeyPolicyError:
    def map(self, status_code: int, content: bytes) -> GetKeyPolicyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_key_policy_error_mapper: Final[ErrorMapper[GetKeyPolicyErrorBody]] = _GetKeyPolicyError()
