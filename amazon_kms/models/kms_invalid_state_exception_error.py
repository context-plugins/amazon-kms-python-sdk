from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KmsInvalidStateExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class KmsInvalidStateExceptionErrorDict(TypedDict):
    message: NotRequired[str]
