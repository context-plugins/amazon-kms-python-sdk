from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidCiphertextException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidCiphertextExceptionDict(TypedDict):
    message: NotRequired[str]
