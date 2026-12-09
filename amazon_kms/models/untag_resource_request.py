from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """Identifies the KMS key from which you are removing tags. Specify the key ID or key ARN of the KMS key. For
    example: Key ID: 1234abcd-12ab-34cd-56ef-1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab To get the key ID and key ARN for a KMS
    key, use ListKeys or DescribeKey."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """One or more tag keys. Specify only the tag keys, not the tag values."""


class UntagResourceRequestDict(TypedDict):
    key_id: str
    tag_keys: list[str]
