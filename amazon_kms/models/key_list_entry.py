from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KeyListEntry(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """Unique identifier of the key."""

    key_arn: Optional[str] = Field(default=UNSET, alias="KeyArn")
    """ARN of the key."""


class KeyListEntryDict(TypedDict):
    key_id: NotRequired[str]
    key_arn: NotRequired[str]
