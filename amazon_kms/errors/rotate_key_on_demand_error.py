from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RotateKeyOnDemandErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RotateKeyOnDemandError:
    def map(self, status_code: int, content: bytes) -> RotateKeyOnDemandErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


rotate_key_on_demand_error_mapper: Final[ErrorMapper[RotateKeyOnDemandErrorBody]] = _RotateKeyOnDemandError()
