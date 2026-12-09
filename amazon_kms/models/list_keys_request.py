from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListKeysRequest(SdkBaseModel):
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """Use this parameter to specify the maximum number of items to return. When this value is present, KMS does not
    return more than the specified number of items, but it might return fewer. This value is optional. If you include a
    value, it must be between 1 and 1000, inclusive. If you do not include a value, it defaults to 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the
    value of NextMarker from the truncated response you just received."""


class ListKeysRequestDict(TypedDict):
    limit: NotRequired[int]
    marker: NotRequired[str]
