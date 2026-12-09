from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AlreadyExistsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class AlreadyExistsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
