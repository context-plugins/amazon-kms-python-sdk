from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateKeyDescriptionRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """Updates the description of the specified KMS key. Specify the key ID or key ARN of the KMS key. For example: Key
    ID: 1234abcd-12ab-34cd-56ef-1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab To get the key ID and key ARN for a KMS
    key, use ListKeys or DescribeKey."""

    description: str = Field(alias="Description")
    """New description for the KMS key. Do not include confidential or sensitive information in this field. This field
    may be displayed in plaintext in CloudTrail logs and other output."""


class UpdateKeyDescriptionRequestDict(TypedDict):
    key_id: str
    description: str
