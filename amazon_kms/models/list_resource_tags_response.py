from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListResourceTagsResponse(SdkBaseModel):
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags. Each tag consists of a tag key and a tag value. Tagging or untagging a KMS key can allow or deny
    permission to the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """When Truncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent request. Do not assume or infer any information from this value."""

    truncated: Optional[bool] = Field(default=UNSET, alias="Truncated")
    """A flag that indicates whether there are more items in the list. When this value is true, the list in this
    response is truncated. To get more items, pass the value of the NextMarker element in this response to the Marker
    parameter in a subsequent request."""


class ListResourceTagsResponseDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
    next_marker: NotRequired[str]
    truncated: NotRequired[bool]
