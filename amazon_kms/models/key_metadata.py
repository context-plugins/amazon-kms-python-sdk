from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.customer_master_key_spec_key_metadata import CustomerMasterKeySpecKeyMetadataOrStr
from .enums.encapsulation_algorithm_aws_key_management_service_keys_api import (
    EncapsulationAlgorithmAwsKeyManagementServiceKeysApiOrStr,
)
from .enums.encryption_algorithm_aws_key_management_service_keys_api import (
    EncryptionAlgorithmAwsKeyManagementServiceKeysApiOrStr,
)
from .enums.expiration_model_aws_key_management_service_keys_api import (
    ExpirationModelAwsKeyManagementServiceKeysApiOrStr,
)
from .enums.key_agreement_algorithm_aws_key_management_service_keys_api import (
    KeyAgreementAlgorithmAwsKeyManagementServiceKeysApiOrStr,
)
from .enums.key_manager import KeyManagerOrStr
from .enums.key_spec_key_metadata import KeySpecKeyMetadataOrStr
from .enums.key_state import KeyStateOrStr
from .enums.key_usage_key_metadata import KeyUsageKeyMetadataOrStr
from .enums.mac_algorithm_aws_key_management_service_keys_api import MacAlgorithmAwsKeyManagementServiceKeysApiOrStr
from .enums.origin_key_metadata import OriginKeyMetadataOrStr
from .enums.signing_algorithm_aws_key_management_service_keys_api import (
    SigningAlgorithmAwsKeyManagementServiceKeysApiOrStr,
)
from .multi_region_configuration import MultiRegionConfiguration, MultiRegionConfigurationDict
from .xks_key_configuration_type import XksKeyConfigurationType, XksKeyConfigurationTypeDict


class KeyMetadata(SdkBaseModel):
    aws_account_id: Optional[str] = Field(default=UNSET, alias="AWSAccountId")
    """The twelve-digit account ID of the Amazon Web Services account that owns the KMS key."""

    key_id: str = Field(alias="KeyId")
    """The globally unique identifier for the KMS key."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the KMS key. For examples, see Key Management Service (KMS) in the Example ARNs
    section of the Amazon Web Services General Reference."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date and time when the KMS key was created."""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specifies whether the KMS key is enabled. When KeyState is Enabled this value is true, otherwise it is false."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the KMS key."""

    key_usage: Optional[KeyUsageKeyMetadataOrStr] = Field(default=UNSET, alias="KeyUsage")
    """The cryptographic operations for which you can use the KMS key."""

    key_state: Optional[KeyStateOrStr] = Field(default=UNSET, alias="KeyState")
    """The current status of the KMS key. For more information about how key state affects the use of a KMS key, see Key
    states of KMS keys in the Key Management Service Developer Guide."""

    deletion_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeletionDate")
    """The date and time after which KMS deletes this KMS key. This value is present only when the KMS key is scheduled
    for deletion, that is, when its KeyState is PendingDeletion. When the primary key in a multi-Region key is scheduled
    for deletion but still has replica keys, its key state is PendingReplicaDeletion and the length of its waiting
    period is displayed in the PendingDeletionWindowInDays field."""

    valid_to: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidTo")
    """The earliest time at which any imported key material permanently associated with this KMS key expires. When a key
    material expires, KMS deletes the key material and the KMS key becomes unusable. This value is present only for KMS
    keys whose Origin is EXTERNAL and the ExpirationModel is KEY_MATERIAL_EXPIRES, otherwise this value is omitted."""

    origin: Optional[OriginKeyMetadataOrStr] = Field(default=UNSET, alias="Origin")
    """The source of the key material for the KMS key. When this value is AWS_KMS, KMS created the key material. When
    this value is EXTERNAL, the key material was imported or the KMS key doesn't have any key material. When this value
    is AWS_CLOUDHSM, the key material was created in the CloudHSM cluster associated with a custom key store."""

    custom_key_store_id: Optional[str] = Field(default=UNSET, alias="CustomKeyStoreId")
    """A unique identifier for the custom key store that contains the KMS key. This field is present only when the KMS
    key is created in a custom key store."""

    cloud_hsm_cluster_id: Optional[str] = Field(default=UNSET, alias="CloudHsmClusterId")
    """The cluster ID of the CloudHSM cluster that contains the key material for the KMS key. When you create a KMS key
    in an CloudHSM custom key store, KMS creates the key material for the KMS key in the associated CloudHSM cluster.
    This field is present only when the KMS key is created in an CloudHSM key store."""

    expiration_model: Optional[ExpirationModelAwsKeyManagementServiceKeysApiOrStr] = Field(
        default=UNSET, alias="ExpirationModel"
    )
    """Specifies whether the KMS key's key material expires. This value is present only when Origin is EXTERNAL,
    otherwise this value is omitted."""

    key_manager: Optional[KeyManagerOrStr] = Field(default=UNSET, alias="KeyManager")
    """The manager of the KMS key. KMS keys in your Amazon Web Services account are either customer managed or Amazon
    Web Services managed. For more information about the difference, see KMS keys in the Key Management Service
    Developer Guide."""

    customer_master_key_spec: Optional[CustomerMasterKeySpecKeyMetadataOrStr] = Field(
        default=UNSET, alias="CustomerMasterKeySpec"
    )
    """Instead, use the KeySpec field. The KeySpec and CustomerMasterKeySpec fields have the same value. We recommend
    that you use the KeySpec field in your code. However, to avoid breaking changes, KMS supports both fields."""

    key_spec: Optional[KeySpecKeyMetadataOrStr] = Field(default=UNSET, alias="KeySpec")
    """Describes the type of key material in the KMS key."""

    encryption_algorithms: Optional[list[EncryptionAlgorithmAwsKeyManagementServiceKeysApiOrStr]] = Field(
        default=UNSET, alias="EncryptionAlgorithms"
    )
    """The encryption algorithms that the KMS key supports. You cannot use the KMS key with other encryption algorithms
    within KMS. This value is present only when the KeyUsage of the KMS key is ENCRYPT_DECRYPT."""

    signing_algorithms: Optional[list[SigningAlgorithmAwsKeyManagementServiceKeysApiOrStr]] = Field(
        default=UNSET, alias="SigningAlgorithms"
    )
    """The signing algorithms that the KMS key supports. You cannot use the KMS key with other signing algorithms within
    KMS. This field appears only when the KeyUsage of the KMS key is SIGN_VERIFY."""

    key_agreement_algorithms: Optional[list[KeyAgreementAlgorithmAwsKeyManagementServiceKeysApiOrStr]] = Field(
        default=UNSET, alias="KeyAgreementAlgorithms"
    )
    """The key agreement algorithm used to derive a shared secret."""

    encapsulation_algorithms: Optional[list[EncapsulationAlgorithmAwsKeyManagementServiceKeysApiOrStr]] = Field(
        default=UNSET, alias="EncapsulationAlgorithms"
    )
    """The key encapsulation algorithm that the KMS key supports. This field appears only for KMS keys with a KeyUsage
    value of ENCAPSULATE_DECAPSULATE."""

    multi_region: Optional[bool] = Field(default=UNSET, alias="MultiRegion")
    """Indicates whether the KMS key is a multi-Region (True) or regional (False) key. This value is True for
    multi-Region primary and replica keys and False for regional KMS keys. For more information about multi-Region keys,
    see Multi-Region keys in KMS in the Key Management Service Developer Guide."""

    multi_region_configuration: Optional[MultiRegionConfiguration] = Field(
        default=UNSET, alias="MultiRegionConfiguration"
    )
    pending_deletion_window_in_days: Optional[int] = Field(default=UNSET, alias="PendingDeletionWindowInDays")
    """The waiting period before the primary key in a multi-Region key is deleted. This waiting period begins when the
    last of its replica keys is deleted. This value is present only when the KeyState of the KMS key is
    PendingReplicaDeletion. That indicates that the KMS key is the primary key in a multi-Region key, it is scheduled
    for deletion, and it still has existing replica keys. When a single-Region KMS key or a multi-Region replica key is
    scheduled for deletion, its deletion date is displayed in the DeletionDate field. However, when the primary key in a
    multi-Region key is scheduled for deletio"""

    mac_algorithms: Optional[list[MacAlgorithmAwsKeyManagementServiceKeysApiOrStr]] = Field(
        default=UNSET, alias="MacAlgorithms"
    )
    """The message authentication code (MAC) algorithm that the HMAC KMS key supports. This value is present only when
    the KeyUsage of the KMS key is GENERATE_VERIFY_MAC."""

    xks_key_configuration: Optional[XksKeyConfigurationType] = Field(default=UNSET, alias="XksKeyConfiguration")
    current_key_material_id: Optional[str] = Field(default=UNSET, alias="CurrentKeyMaterialId")
    """Identifies the current key material. This value is present for symmetric encryption keys with AWS_KMS or EXTERNAL
    origin. These KMS keys support automatic or on-demand key rotation and can have multiple key materials associated
    with them. KMS uses the current key material for both encryption and decryption, and the non-current key material
    for decryption operations only."""


class KeyMetadataDict(TypedDict):
    aws_account_id: NotRequired[str]
    key_id: str
    arn: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    enabled: NotRequired[bool]
    description: NotRequired[str]
    key_usage: NotRequired[KeyUsageKeyMetadataOrStr]
    key_state: NotRequired[KeyStateOrStr]
    deletion_date: NotRequired[RFC3339DateTime]
    valid_to: NotRequired[RFC3339DateTime]
    origin: NotRequired[OriginKeyMetadataOrStr]
    custom_key_store_id: NotRequired[str]
    cloud_hsm_cluster_id: NotRequired[str]
    expiration_model: NotRequired[ExpirationModelAwsKeyManagementServiceKeysApiOrStr]
    key_manager: NotRequired[KeyManagerOrStr]
    customer_master_key_spec: NotRequired[CustomerMasterKeySpecKeyMetadataOrStr]
    key_spec: NotRequired[KeySpecKeyMetadataOrStr]
    encryption_algorithms: NotRequired[list[EncryptionAlgorithmAwsKeyManagementServiceKeysApiOrStr]]
    signing_algorithms: NotRequired[list[SigningAlgorithmAwsKeyManagementServiceKeysApiOrStr]]
    key_agreement_algorithms: NotRequired[list[KeyAgreementAlgorithmAwsKeyManagementServiceKeysApiOrStr]]
    encapsulation_algorithms: NotRequired[list[EncapsulationAlgorithmAwsKeyManagementServiceKeysApiOrStr]]
    multi_region: NotRequired[bool]
    multi_region_configuration: NotRequired[MultiRegionConfigurationDict]
    pending_deletion_window_in_days: NotRequired[int]
    mac_algorithms: NotRequired[list[MacAlgorithmAwsKeyManagementServiceKeysApiOrStr]]
    xks_key_configuration: NotRequired[XksKeyConfigurationTypeDict]
    current_key_material_id: NotRequired[str]
