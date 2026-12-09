from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExpiredImportTokenException(SdkBaseModel):
    message: Optional[str] = UNSET


class ExpiredImportTokenExceptionDict(TypedDict):
    message: NotRequired[str]
