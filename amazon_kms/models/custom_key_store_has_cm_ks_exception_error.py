from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomKeyStoreHasCmKsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class CustomKeyStoreHasCmKsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
