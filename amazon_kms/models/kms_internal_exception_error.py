from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KmsInternalExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class KmsInternalExceptionErrorDict(TypedDict):
    message: NotRequired[str]
