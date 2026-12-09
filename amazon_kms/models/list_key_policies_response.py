from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListKeyPoliciesResponse(SdkBaseModel):
    policy_names: Optional[list[str]] = Field(default=UNSET, alias="PolicyNames")
    """A list of key policy names. The only valid value is default."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """When Truncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent request."""

    truncated: Optional[bool] = Field(default=UNSET, alias="Truncated")
    """A flag that indicates whether there are more items in the list. When this value is true, the list in this
    response is truncated. To get more items, pass the value of the NextMarker element in this response to the Marker
    parameter in a subsequent request."""


class ListKeyPoliciesResponseDict(TypedDict):
    policy_names: NotRequired[list[str]]
    next_marker: NotRequired[str]
    truncated: NotRequired[bool]
