from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MultiRegionKey(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """Displays the key ARN of a primary or replica key of a multi-Region key."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """Displays the Amazon Web Services Region of a primary or replica key in a multi-Region key."""


class MultiRegionKeyDict(TypedDict):
    arn: NotRequired[str]
    region: NotRequired[str]
