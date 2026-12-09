from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AlreadyExistsException(SdkBaseModel):
    message: Optional[str] = UNSET


class AlreadyExistsExceptionDict(TypedDict):
    message: NotRequired[str]
