from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExpiredImportTokenExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ExpiredImportTokenExceptionErrorDict(TypedDict):
    message: NotRequired[str]
