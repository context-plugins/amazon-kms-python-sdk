from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ReplicateKeyRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """Identifies the multi-Region primary key that is being replicated. To determine whether a KMS key is a
    multi-Region primary key, use the DescribeKey operation to check the value of the MultiRegionKeyType property.
    Specify the key ID or key ARN of a multi-Region primary key. For example: Key ID:
    mrk-1234abcd12ab34cd56ef1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab To get the key ID and key ARN for a KMS
    key, use ListKeys or DescribeKey."""

    replica_region: str = Field(alias="ReplicaRegion")
    """The Region ID of the Amazon Web Services Region for this replica key. Enter the Region ID, such as us-east-1 or
    ap-southeast-2. For a list of Amazon Web Services Regions in which KMS is supported, see KMS service endpoints in
    the Amazon Web Services General Reference. The replica must be in a different Amazon Web Services Region than its
    primary key and other replicas of that primary key, but in the same Amazon Web Services partition. KMS must be
    available in the replica Region. If the Region is not enabled by default, the Amazon Web Services account must be
    enabled in the Region. For informat"""

    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The key policy to attach to the KMS key. This parameter is optional. If you do not provide a key policy, KMS
    attaches the default key policy to the KMS key. The key policy is not a shared property of multi-Region keys. You
    can specify the same key policy or a different key policy for each key in a set of related multi-Region keys. KMS
    does not synchronize this property. If you provide a key policy, it must meet the following criteria: The key policy
    must allow the calling principal to make a subsequent PutKeyPolicy request on the KMS key. This reduces the risk
    that the KMS key becomes unmanage"""

    bypass_policy_lockout_safety_check: Optional[bool] = Field(default=UNSET, alias="BypassPolicyLockoutSafetyCheck")
    """Skips ("bypasses") the key policy lockout safety check. The default value is false. Setting this value to true
    increases the risk that the KMS key becomes unmanageable. Do not set this value to true indiscriminately. For more
    information, see Default key policy in the Key Management Service Developer Guide. Use this parameter only when you
    intend to prevent the principal that is making the request from making a subsequent PutKeyPolicy request on the KMS
    key."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the KMS key. The default value is an empty string (no description). Do not include confidential
    or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other
    output. The description is not a shared property of multi-Region keys. You can specify the same description or a
    different description for each key in a set of related multi-Region keys. KMS does not synchronize this property."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Assigns one or more tags to the replica key. Use this parameter to tag the KMS key when it is created. To tag an
    existing KMS key, use the TagResource operation. Do not include confidential or sensitive information in this field.
    This field may be displayed in plaintext in CloudTrail logs and other output. Tagging or untagging a KMS key can
    allow or deny permission to the KMS key. For details, see ABAC for KMS in the Key Management Service Developer
    Guide. To use this parameter, you must have kms:TagResource permission in an IAM policy. Tags are not a shared
    property of multi-Region keys. You"""


class ReplicateKeyRequestDict(TypedDict):
    key_id: str
    replica_region: str
    policy: NotRequired[str]
    bypass_policy_lockout_safety_check: NotRequired[bool]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
