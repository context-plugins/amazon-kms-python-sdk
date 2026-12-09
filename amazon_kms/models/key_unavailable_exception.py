from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KeyUnavailableException(SdkBaseModel):
    message: Optional[str] = UNSET


class KeyUnavailableExceptionDict(TypedDict):
    message: NotRequired[str]
