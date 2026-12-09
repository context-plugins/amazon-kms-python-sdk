from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KeyUnavailableExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class KeyUnavailableExceptionErrorDict(TypedDict):
    message: NotRequired[str]
