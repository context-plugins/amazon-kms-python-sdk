from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidGrantTokenException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidGrantTokenExceptionDict(TypedDict):
    message: NotRequired[str]
