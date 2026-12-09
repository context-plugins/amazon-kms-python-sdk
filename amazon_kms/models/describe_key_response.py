from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_metadata import KeyMetadata, KeyMetadataDict


class DescribeKeyResponse(SdkBaseModel):
    key_metadata: Optional[KeyMetadata] = Field(default=UNSET, alias="KeyMetadata")


class DescribeKeyResponseDict(TypedDict):
    key_metadata: NotRequired[KeyMetadataDict]
