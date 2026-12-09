from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rotations_list_entry import RotationsListEntry, RotationsListEntryDict


class ListKeyRotationsResponse(SdkBaseModel):
    rotations: Optional[list[RotationsListEntry]] = Field(default=UNSET, alias="Rotations")
    """A list of completed key material rotations. When the optional input parameter IncludeKeyMaterial is specified
    with a value of ALL_KEY_MATERIAL, this list includes the first key material and any imported key material pending
    rotation."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """When Truncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent request."""

    truncated: Optional[bool] = Field(default=UNSET, alias="Truncated")
    """A flag that indicates whether there are more items in the list. When this value is true, the list in this
    response is truncated. To get more items, pass the value of the NextMarker element in this response to the Marker
    parameter in a subsequent request."""


class ListKeyRotationsResponseDict(TypedDict):
    rotations: NotRequired[list[RotationsListEntryDict]]
    next_marker: NotRequired[str]
    truncated: NotRequired[bool]
