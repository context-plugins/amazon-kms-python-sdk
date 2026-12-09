from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetKeyLastUsageRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """Identifies the KMS key to get usage information for. To specify a KMS key, use its key ID or key ARN. Alias names
    are not supported. Specify the key ID or key ARN of the KMS key. For example: Key ID:
    1234abcd-12ab-34cd-56ef-1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab To get the key ID and key ARN for a KMS
    key, use ListKeys or DescribeKey."""


class GetKeyLastUsageRequestDict(TypedDict):
    key_id: str
