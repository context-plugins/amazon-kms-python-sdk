from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DependencyTimeoutExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class DependencyTimeoutExceptionErrorDict(TypedDict):
    message: NotRequired[str]
