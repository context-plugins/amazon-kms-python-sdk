from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetKeyPolicyRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """Gets the key policy for the specified KMS key. Specify the key ID or key ARN of the KMS key. For example: Key ID:
    1234abcd-12ab-34cd-56ef-1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab To get the key ID and key ARN for a KMS
    key, use ListKeys or DescribeKey."""

    policy_name: Optional[str] = Field(default=UNSET, alias="PolicyName")
    """Specifies the name of the key policy. If no policy name is specified, the default value is default. The only
    valid name is default. To get the names of key policies, use ListKeyPolicies."""


class GetKeyPolicyRequestDict(TypedDict):
    key_id: str
    policy_name: NotRequired[str]
