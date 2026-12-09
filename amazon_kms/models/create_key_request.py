from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.customer_master_key_spec import CustomerMasterKeySpecOrStr
from .enums.key_spec_aws_key_management_service_keys_api import KeySpecAwsKeyManagementServiceKeysApiOrStr
from .enums.key_usage import KeyUsageOrStr
from .enums.origin import OriginOrStr
from .tag_model import TagModel, TagModelDict


class CreateKeyRequest(SdkBaseModel):
    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The key policy to attach to the KMS key. If you provide a key policy, it must meet the following criteria: The
    key policy must allow the calling principal to make a subsequent PutKeyPolicy request on the KMS key. This reduces
    the risk that the KMS key becomes unmanageable. For more information, see Default key policy in the Key Management
    Service Developer Guide. (To omit this condition, set BypassPolicyLockoutSafetyCheck to true.) Each statement in the
    key policy must contain one or more principals. The principals in the key policy must exist and be visible to KMS.
    When you create a new Amazo"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the KMS key. Use a description that helps you decide whether the KMS key is appropriate for a
    task. The default value is an empty string (no description). Do not include confidential or sensitive information in
    this field. This field may be displayed in plaintext in CloudTrail logs and other output. To set or change the
    description after the key is created, use UpdateKeyDescription."""

    key_usage: Optional[KeyUsageOrStr] = Field(default=UNSET, alias="KeyUsage")
    """Determines the cryptographic operations for which you can use the KMS key. The default value is ENCRYPT_DECRYPT.
    This parameter is optional when you are creating a symmetric encryption KMS key; otherwise, it is required. You
    can't change the KeyUsage value after the KMS key is created. Each KMS key can have only one key usage. This follows
    key usage best practices according to NIST SP 800-57 Recommendations for Key Management, section 5.2, Key usage.
    Select only one valid value. For symmetric encryption KMS keys, omit the parameter or specify ENCRYPT_DECRYPT. For
    HMAC KMS keys (symmetric), spe"""

    customer_master_key_spec: Optional[CustomerMasterKeySpecOrStr] = Field(default=UNSET, alias="CustomerMasterKeySpec")
    """Instead, use the KeySpec parameter. The KeySpec and CustomerMasterKeySpec parameters work the same way. Only the
    names differ. We recommend that you use KeySpec parameter in your code. However, to avoid breaking changes, KMS
    supports both parameters."""

    key_spec: Optional[KeySpecAwsKeyManagementServiceKeysApiOrStr] = Field(default=UNSET, alias="KeySpec")
    """Specifies the type of KMS key to create. The default value, SYMMETRIC_DEFAULT, creates a KMS key with a 256-bit
    AES-GCM key that is used for encryption and decryption, except in China Regions, where it creates a 128-bit
    symmetric key that uses SM4 encryption. For a detailed description of all supported key specs, see Key spec
    reference in the Key Management Service Developer Guide . The KeySpec determines whether the KMS key contains a
    symmetric key or an asymmetric key pair. It also determines the algorithms that the KMS key supports. You can't
    change the KeySpec after the KMS key is created."""

    origin: Optional[OriginOrStr] = Field(default=UNSET, alias="Origin")
    """The source of the key material for the KMS key. You cannot change the origin after you create the KMS key. The
    default is AWS_KMS, which means that KMS creates the key material. To create a KMS key with no key material (for
    imported key material), set this value to EXTERNAL. For more information about importing key material into KMS, see
    Importing Key Material in the Key Management Service Developer Guide. The EXTERNAL origin value is valid only for
    symmetric KMS keys. To create a KMS key in an CloudHSM key store and create its key material in the associated
    CloudHSM cluster, set this value to"""

    custom_key_store_id: Optional[str] = Field(default=UNSET, alias="CustomKeyStoreId")
    """Creates the KMS key in the specified custom key store. The ConnectionState of the custom key store must be
    CONNECTED. To find the CustomKeyStoreID and ConnectionState use the DescribeCustomKeyStores operation. This
    parameter is valid only for symmetric encryption KMS keys in a single Region. You cannot create any other type of
    KMS key in a custom key store. When you create a KMS key in an CloudHSM key store, KMS generates a non-exportable
    256-bit symmetric key in its associated CloudHSM cluster and associates it with the KMS key. When you create a KMS
    key in an external key store, you must use"""

    bypass_policy_lockout_safety_check: Optional[bool] = Field(default=UNSET, alias="BypassPolicyLockoutSafetyCheck")
    """Skips ("bypasses") the key policy lockout safety check. The default value is false. Setting this value to true
    increases the risk that the KMS key becomes unmanageable. Do not set this value to true indiscriminately. For more
    information, see Default key policy in the Key Management Service Developer Guide. Use this parameter only when you
    intend to prevent the principal that is making the request from making a subsequent PutKeyPolicy request on the KMS
    key."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Assigns one or more tags to the KMS key. Use this parameter to tag the KMS key when it is created. To tag an
    existing KMS key, use the TagResource operation. Do not include confidential or sensitive information in this field.
    This field may be displayed in plaintext in CloudTrail logs and other output. Tagging or untagging a KMS key can
    allow or deny permission to the KMS key. For details, see ABAC for KMS in the Key Management Service Developer
    Guide. To use this parameter, you must have kms:TagResource permission in an IAM policy. Each tag consists of a tag
    key and a tag value. Both the tag"""

    multi_region: Optional[bool] = Field(default=UNSET, alias="MultiRegion")
    """Creates a multi-Region primary key that you can replicate into other Amazon Web Services Regions. You cannot
    change this value after you create the KMS key. For a multi-Region key, set this parameter to True. For a
    single-Region KMS key, omit this parameter or set it to False. The default value is False. This operation supports
    multi-Region keys, an KMS feature that lets you create multiple interoperable KMS keys in different Amazon Web
    Services Regions. Because these KMS keys have the same key ID, key material, and other metadata, you can use them
    interchangeably to encrypt data in one Amazon"""

    xks_key_id: Optional[str] = Field(default=UNSET, alias="XksKeyId")
    """Identifies the external key that serves as key material for the KMS key in an external key store. Specify the ID
    that the external key store proxy uses to refer to the external key. For help, see the documentation for your
    external key store proxy. This parameter is required for a KMS key with an Origin value of EXTERNAL_KEY_STORE. It is
    not valid for KMS keys with any other Origin value. The external key must be an existing 256-bit AES symmetric
    encryption key hosted outside of Amazon Web Services in an external key manager associated with the external key
    store specified by the CustomKeyStor"""


class CreateKeyRequestDict(TypedDict):
    policy: NotRequired[str]
    description: NotRequired[str]
    key_usage: NotRequired[KeyUsageOrStr]
    customer_master_key_spec: NotRequired[CustomerMasterKeySpecOrStr]
    key_spec: NotRequired[KeySpecAwsKeyManagementServiceKeysApiOrStr]
    origin: NotRequired[OriginOrStr]
    custom_key_store_id: NotRequired[str]
    bypass_policy_lockout_safety_check: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
    multi_region: NotRequired[bool]
    xks_key_id: NotRequired[str]
