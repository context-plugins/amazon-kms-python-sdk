from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListKeyPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListKeyPoliciesError:
    def map(self, status_code: int, content: bytes) -> ListKeyPoliciesErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_key_policies_error_mapper: Final[ErrorMapper[ListKeyPoliciesErrorBody]] = _ListKeyPoliciesError()
