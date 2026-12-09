from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidMarkerExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidMarkerExceptionErrorDict(TypedDict):
    message: NotRequired[str]
