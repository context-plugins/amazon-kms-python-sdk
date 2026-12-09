from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListResourceTagsRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """Gets tags on the specified KMS key. Specify the key ID or key ARN of the KMS key. For example: Key ID:
    1234abcd-12ab-34cd-56ef-1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab To get the key ID and key ARN for a KMS
    key, use ListKeys or DescribeKey."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """Use this parameter to specify the maximum number of items to return. When this value is present, KMS does not
    return more than the specified number of items, but it might return fewer. This value is optional. If you include a
    value, it must be between 1 and 50, inclusive. If you do not include a value, it defaults to 50."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the
    value of NextMarker from the truncated response you just received. Do not attempt to construct this value. Use only
    the value of NextMarker from the truncated response you just received."""


class ListResourceTagsRequestDict(TypedDict):
    key_id: str
    limit: NotRequired[int]
    marker: NotRequired[str]
