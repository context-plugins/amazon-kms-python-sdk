from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IncorrectKeyException(SdkBaseModel):
    message: Optional[str] = UNSET


class IncorrectKeyExceptionDict(TypedDict):
    message: NotRequired[str]
