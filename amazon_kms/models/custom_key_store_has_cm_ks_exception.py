from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomKeyStoreHasCmKsException(SdkBaseModel):
    message: Optional[str] = UNSET


class CustomKeyStoreHasCmKsExceptionDict(TypedDict):
    message: NotRequired[str]
