from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutKeyPolicyRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """Sets the key policy on the specified KMS key. Specify the key ID or key ARN of the KMS key. For example: Key ID:
    1234abcd-12ab-34cd-56ef-1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab To get the key ID and key ARN for a KMS
    key, use ListKeys or DescribeKey."""

    policy_name: Optional[str] = Field(default=UNSET, alias="PolicyName")
    """The name of the key policy. If no policy name is specified, the default value is default. The only valid value is
    default."""

    policy: str = Field(alias="Policy")
    """The key policy to attach to the KMS key. The key policy must meet the following criteria: The key policy must
    allow the calling principal to make a subsequent PutKeyPolicy request on the KMS key. This reduces the risk that the
    KMS key becomes unmanageable. For more information, see Default key policy in the Key Management Service Developer
    Guide. (To omit this condition, set BypassPolicyLockoutSafetyCheck to true.) Each statement in the key policy must
    contain one or more principals. The principals in the key policy must exist and be visible to KMS. When you create a
    new Amazon Web Services pr"""

    bypass_policy_lockout_safety_check: Optional[bool] = Field(default=UNSET, alias="BypassPolicyLockoutSafetyCheck")
    """Skips ("bypasses") the key policy lockout safety check. The default value is false. Setting this value to true
    increases the risk that the KMS key becomes unmanageable. Do not set this value to true indiscriminately. For more
    information, see Default key policy in the Key Management Service Developer Guide. Use this parameter only when you
    intend to prevent the principal that is making the request from making a subsequent PutKeyPolicy request on the KMS
    key."""


class PutKeyPolicyRequestDict(TypedDict):
    key_id: str
    policy_name: NotRequired[str]
    policy: str
    bypass_policy_lockout_safety_check: NotRequired[bool]
