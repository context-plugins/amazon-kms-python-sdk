from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KmsInternalException(SdkBaseModel):
    message: Optional[str] = UNSET


class KmsInternalExceptionDict(TypedDict):
    message: NotRequired[str]
