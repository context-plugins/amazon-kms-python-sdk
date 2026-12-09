from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidAliasNameException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidAliasNameExceptionDict(TypedDict):
    message: NotRequired[str]
