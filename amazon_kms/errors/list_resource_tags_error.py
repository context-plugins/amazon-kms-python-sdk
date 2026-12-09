from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListResourceTagsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListResourceTagsError:
    def map(self, status_code: int, content: bytes) -> ListResourceTagsErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_resource_tags_error_mapper: Final[ErrorMapper[ListResourceTagsErrorBody]] = _ListResourceTagsError()
