from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_list_entry import KeyListEntry, KeyListEntryDict


class ListKeysResponse(SdkBaseModel):
    keys: Optional[list[KeyListEntry]] = Field(default=UNSET, alias="Keys")
    """A list of KMS keys."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """When Truncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent request."""

    truncated: Optional[bool] = Field(default=UNSET, alias="Truncated")
    """A flag that indicates whether there are more items in the list. When this value is true, the list in this
    response is truncated. To get more items, pass the value of the NextMarker element in this response to the Marker
    parameter in a subsequent request."""


class ListKeysResponseDict(TypedDict):
    keys: NotRequired[list[KeyListEntryDict]]
    next_marker: NotRequired[str]
    truncated: NotRequired[bool]
