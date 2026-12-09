from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DryRunOperationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class DryRunOperationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
