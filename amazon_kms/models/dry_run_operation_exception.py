from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DryRunOperationException(SdkBaseModel):
    message: Optional[str] = UNSET


class DryRunOperationExceptionDict(TypedDict):
    message: NotRequired[str]
