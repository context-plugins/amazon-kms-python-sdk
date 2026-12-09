from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisabledException(SdkBaseModel):
    message: Optional[str] = UNSET


class DisabledExceptionDict(TypedDict):
    message: NotRequired[str]
