from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomKeyStoreInvalidStateExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class CustomKeyStoreInvalidStateExceptionErrorDict(TypedDict):
    message: NotRequired[str]
