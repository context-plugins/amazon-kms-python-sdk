from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomKeyStoreNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class CustomKeyStoreNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
