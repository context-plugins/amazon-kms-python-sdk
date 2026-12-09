from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutKeyPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutKeyPolicyError:
    def map(self, status_code: int, content: bytes) -> PutKeyPolicyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_key_policy_error_mapper: Final[ErrorMapper[PutKeyPolicyErrorBody]] = _PutKeyPolicyError()
