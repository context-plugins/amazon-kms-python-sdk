from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeCustomKeyStoresErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeCustomKeyStoresError:
    def map(self, status_code: int, content: bytes) -> DescribeCustomKeyStoresErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_custom_key_stores_error_mapper: Final[
    ErrorMapper[DescribeCustomKeyStoresErrorBody]
] = _DescribeCustomKeyStoresError()
