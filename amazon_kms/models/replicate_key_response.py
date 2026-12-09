from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_metadata import KeyMetadata, KeyMetadataDict
from .tag_model import TagModel, TagModelDict


class ReplicateKeyResponse(SdkBaseModel):
    replica_key_metadata: Optional[KeyMetadata] = Field(default=UNSET, alias="ReplicaKeyMetadata")
    replica_policy: Optional[str] = Field(default=UNSET, alias="ReplicaPolicy")
    """The key policy of the new replica key. The value is a key policy document in JSON format."""

    replica_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="ReplicaTags")
    """The tags on the new replica key. The value is a list of tag key and tag value pairs."""


class ReplicateKeyResponseDict(TypedDict):
    replica_key_metadata: NotRequired[KeyMetadataDict]
    replica_policy: NotRequired[str]
    replica_tags: NotRequired[list[TagModelDict]]
