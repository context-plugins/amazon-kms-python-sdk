from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeKeyError:
    def map(self, status_code: int, content: bytes) -> DescribeKeyErrorBody:
        match status_code:
            case 400 | 404 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_key_error_mapper: Final[ErrorMapper[DescribeKeyErrorBody]] = _DescribeKeyError()
