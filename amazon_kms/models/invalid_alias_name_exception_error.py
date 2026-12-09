from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidAliasNameExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidAliasNameExceptionErrorDict(TypedDict):
    message: NotRequired[str]
