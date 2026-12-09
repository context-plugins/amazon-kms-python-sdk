from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomKeyStoreInvalidStateException(SdkBaseModel):
    message: Optional[str] = UNSET


class CustomKeyStoreInvalidStateExceptionDict(TypedDict):
    message: NotRequired[str]
