from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .grant_list_entry import GrantListEntry, GrantListEntryDict


class ListGrantsResponse(SdkBaseModel):
    grants: Optional[list[GrantListEntry]] = Field(default=UNSET, alias="Grants")
    """A list of grants."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """When Truncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent request."""

    truncated: Optional[bool] = Field(default=UNSET, alias="Truncated")
    """A flag that indicates whether there are more items in the list. When this value is true, the list in this
    response is truncated. To get more items, pass the value of the NextMarker element in this response to the Marker
    parameter in a subsequent request."""


class ListGrantsResponseDict(TypedDict):
    grants: NotRequired[list[GrantListEntryDict]]
    next_marker: NotRequired[str]
    truncated: NotRequired[bool]
