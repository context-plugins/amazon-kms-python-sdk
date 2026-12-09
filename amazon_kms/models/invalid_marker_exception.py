from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidMarkerException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidMarkerExceptionDict(TypedDict):
    message: NotRequired[str]
