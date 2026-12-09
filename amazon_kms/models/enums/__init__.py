from .connection_error_code import ConnectionErrorCode, ConnectionErrorCodeOrStr
from .connection_state import ConnectionState, ConnectionStateOrStr
from .connectivity import Connectivity, ConnectivityOrStr
from .custom_key_store_type import CustomKeyStoreType, CustomKeyStoreTypeOrStr
from .custom_key_store_type_custom_key_stores_list_entry import (
    CustomKeyStoreTypeCustomKeyStoresListEntry,
    CustomKeyStoreTypeCustomKeyStoresListEntryOrStr,
)
from .customer_master_key_spec import CustomerMasterKeySpec, CustomerMasterKeySpecOrStr
from .customer_master_key_spec_aws_key_management_service_operations_api import (
    CustomerMasterKeySpecAwsKeyManagementServiceOperationsApi,
    CustomerMasterKeySpecAwsKeyManagementServiceOperationsApiOrStr,
)
from .customer_master_key_spec_key_metadata import (
    CustomerMasterKeySpecKeyMetadata,
    CustomerMasterKeySpecKeyMetadataOrStr,
)
from .destination_encryption_algorithm import DestinationEncryptionAlgorithm, DestinationEncryptionAlgorithmOrStr
from .destination_encryption_algorithm_re_encrypt_response import (
    DestinationEncryptionAlgorithmReEncryptResponse,
    DestinationEncryptionAlgorithmReEncryptResponseOrStr,
)
from .dry_run_modifier import DryRunModifier, DryRunModifierOrStr
from .encapsulation_algorithm import EncapsulationAlgorithm, EncapsulationAlgorithmOrStr
from .encapsulation_algorithm_aws_key_management_service_keys_api import (
    EncapsulationAlgorithmAwsKeyManagementServiceKeysApi,
    EncapsulationAlgorithmAwsKeyManagementServiceKeysApiOrStr,
)
from .encapsulation_algorithm_encapsulate_response import (
    EncapsulationAlgorithmEncapsulateResponse,
    EncapsulationAlgorithmEncapsulateResponseOrStr,
)
from .encapsulation_algorithm_get_public_key_response import (
    EncapsulationAlgorithmGetPublicKeyResponse,
    EncapsulationAlgorithmGetPublicKeyResponseOrStr,
)
from .encryption_algorithm import EncryptionAlgorithm, EncryptionAlgorithmOrStr
from .encryption_algorithm_aws_key_management_service_keys_api import (
    EncryptionAlgorithmAwsKeyManagementServiceKeysApi,
    EncryptionAlgorithmAwsKeyManagementServiceKeysApiOrStr,
)
from .encryption_algorithm_decrypt_response import (
    EncryptionAlgorithmDecryptResponse,
    EncryptionAlgorithmDecryptResponseOrStr,
)
from .encryption_algorithm_encrypt_request import (
    EncryptionAlgorithmEncryptRequest,
    EncryptionAlgorithmEncryptRequestOrStr,
)
from .encryption_algorithm_encrypt_response import (
    EncryptionAlgorithmEncryptResponse,
    EncryptionAlgorithmEncryptResponseOrStr,
)
from .encryption_algorithm_get_public_key_response import (
    EncryptionAlgorithmGetPublicKeyResponse,
    EncryptionAlgorithmGetPublicKeyResponseOrStr,
)
from .expiration_model import ExpirationModel, ExpirationModelOrStr
from .expiration_model_aws_key_management_service_keys_api import (
    ExpirationModelAwsKeyManagementServiceKeysApi,
    ExpirationModelAwsKeyManagementServiceKeysApiOrStr,
)
from .expiration_model_aws_key_management_service_operations_api import (
    ExpirationModelAwsKeyManagementServiceOperationsApi,
    ExpirationModelAwsKeyManagementServiceOperationsApiOrStr,
)
from .import_state import ImportState, ImportStateOrStr
from .import_type import ImportType, ImportTypeOrStr
from .include_key_material import IncludeKeyMaterial, IncludeKeyMaterialOrStr
from .key_agreement_algorithm import KeyAgreementAlgorithm, KeyAgreementAlgorithmOrStr
from .key_agreement_algorithm_aws_key_management_service_keys_api import (
    KeyAgreementAlgorithmAwsKeyManagementServiceKeysApi,
    KeyAgreementAlgorithmAwsKeyManagementServiceKeysApiOrStr,
)
from .key_agreement_algorithm_get_public_key_response import (
    KeyAgreementAlgorithmGetPublicKeyResponse,
    KeyAgreementAlgorithmGetPublicKeyResponseOrStr,
)
from .key_encryption_algorithm import KeyEncryptionAlgorithm, KeyEncryptionAlgorithmOrStr
from .key_manager import KeyManager, KeyManagerOrStr
from .key_material_state import KeyMaterialState, KeyMaterialStateOrStr
from .key_origin import KeyOrigin, KeyOriginOrStr
from .key_pair_spec import KeyPairSpec, KeyPairSpecOrStr
from .key_pair_spec_variant_fbrtgy import KeyPairSpecVariantFbrtgy, KeyPairSpecVariantFbrtgyOrStr
from .key_spec import KeySpec, KeySpecOrStr
from .key_spec_aws_key_management_service_keys_api import (
    KeySpecAwsKeyManagementServiceKeysApi,
    KeySpecAwsKeyManagementServiceKeysApiOrStr,
)
from .key_spec_generate_data_key_without_plaintext_request import (
    KeySpecGenerateDataKeyWithoutPlaintextRequest,
    KeySpecGenerateDataKeyWithoutPlaintextRequestOrStr,
)
from .key_spec_get_public_key_response import KeySpecGetPublicKeyResponse, KeySpecGetPublicKeyResponseOrStr
from .key_spec_key_metadata import KeySpecKeyMetadata, KeySpecKeyMetadataOrStr
from .key_state import KeyState, KeyStateOrStr
from .key_usage import KeyUsage, KeyUsageOrStr
from .key_usage_aws_key_management_service_operations_api import (
    KeyUsageAwsKeyManagementServiceOperationsApi,
    KeyUsageAwsKeyManagementServiceOperationsApiOrStr,
)
from .key_usage_key_metadata import KeyUsageKeyMetadata, KeyUsageKeyMetadataOrStr
from .mac_algorithm import MacAlgorithm, MacAlgorithmOrStr
from .mac_algorithm_aws_key_management_service_keys_api import (
    MacAlgorithmAwsKeyManagementServiceKeysApi,
    MacAlgorithmAwsKeyManagementServiceKeysApiOrStr,
)
from .mac_algorithm_aws_key_management_service_operations_api import (
    MacAlgorithmAwsKeyManagementServiceOperationsApi,
    MacAlgorithmAwsKeyManagementServiceOperationsApiOrStr,
)
from .mac_algorithm_generate_mac_response import MacAlgorithmGenerateMacResponse, MacAlgorithmGenerateMacResponseOrStr
from .mac_algorithm_verify_mac_request import MacAlgorithmVerifyMacRequest, MacAlgorithmVerifyMacRequestOrStr
from .mac_algorithm_verify_mac_response import MacAlgorithmVerifyMacResponse, MacAlgorithmVerifyMacResponseOrStr
from .message_type import MessageType, MessageTypeOrStr
from .multi_region_key_type import MultiRegionKeyType, MultiRegionKeyTypeOrStr
from .operation import Operation, OperationOrStr
from .operation_aws_key_management_service_operations_api import (
    OperationAwsKeyManagementServiceOperationsApi,
    OperationAwsKeyManagementServiceOperationsApiOrStr,
)
from .operation_grant_list_entry import OperationGrantListEntry, OperationGrantListEntryOrStr
from .origin import Origin, OriginOrStr
from .origin_key_metadata import OriginKeyMetadata, OriginKeyMetadataOrStr
from .rotation_type import RotationType, RotationTypeOrStr
from .signing_algorithm import SigningAlgorithm, SigningAlgorithmOrStr
from .signing_algorithm_aws_key_management_service_keys_api import (
    SigningAlgorithmAwsKeyManagementServiceKeysApi,
    SigningAlgorithmAwsKeyManagementServiceKeysApiOrStr,
)
from .signing_algorithm_sign_request import SigningAlgorithmSignRequest, SigningAlgorithmSignRequestOrStr
from .signing_algorithm_sign_response import SigningAlgorithmSignResponse, SigningAlgorithmSignResponseOrStr
from .signing_algorithm_verify_request import SigningAlgorithmVerifyRequest, SigningAlgorithmVerifyRequestOrStr
from .signing_algorithm_verify_response import SigningAlgorithmVerifyResponse, SigningAlgorithmVerifyResponseOrStr
from .source_encryption_algorithm import SourceEncryptionAlgorithm, SourceEncryptionAlgorithmOrStr
from .source_encryption_algorithm_re_encrypt_response import (
    SourceEncryptionAlgorithmReEncryptResponse,
    SourceEncryptionAlgorithmReEncryptResponseOrStr,
)
from .wrapping_algorithm import WrappingAlgorithm, WrappingAlgorithmOrStr
from .wrapping_key_spec import WrappingKeySpec, WrappingKeySpecOrStr
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_aws_key_management_service_cryptographic_operations_api import (
    XAmzTargetAwsKeyManagementServiceCryptographicOperationsApi,
    XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr,
)
from .x_amz_target_aws_key_management_service_custom_key_store_api import (
    XAmzTargetAwsKeyManagementServiceCustomKeyStoreApi,
    XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr,
)
from .x_amz_target_aws_key_management_service_grant_api import (
    XAmzTargetAwsKeyManagementServiceGrantApi,
    XAmzTargetAwsKeyManagementServiceGrantApiOrStr,
)
from .x_amz_target_aws_key_management_service_key_policy_api import (
    XAmzTargetAwsKeyManagementServiceKeyPolicyApi,
    XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr,
)
from .x_amz_target_aws_key_management_service_key_rotation_api import (
    XAmzTargetAwsKeyManagementServiceKeyRotationApi,
    XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr,
)
from .x_amz_target_aws_key_management_service_keys_api import (
    XAmzTargetAwsKeyManagementServiceKeysApi,
    XAmzTargetAwsKeyManagementServiceKeysApiOrStr,
)
from .x_amz_target_cancel_key_deletion import XAmzTargetCancelKeyDeletion, XAmzTargetCancelKeyDeletionOrStr
from .x_amz_target_create_custom_key_store import XAmzTargetCreateCustomKeyStore, XAmzTargetCreateCustomKeyStoreOrStr
from .x_amz_target_decrypt import XAmzTargetDecrypt, XAmzTargetDecryptOrStr
from .x_amz_target_delete_alias import XAmzTargetDeleteAlias, XAmzTargetDeleteAliasOrStr
from .x_amz_target_delete_custom_key_store import XAmzTargetDeleteCustomKeyStore, XAmzTargetDeleteCustomKeyStoreOrStr
from .x_amz_target_delete_imported_key_material import (
    XAmzTargetDeleteImportedKeyMaterial,
    XAmzTargetDeleteImportedKeyMaterialOrStr,
)
from .x_amz_target_derive_shared_secret import XAmzTargetDeriveSharedSecret, XAmzTargetDeriveSharedSecretOrStr
from .x_amz_target_describe_custom_key_stores import (
    XAmzTargetDescribeCustomKeyStores,
    XAmzTargetDescribeCustomKeyStoresOrStr,
)
from .x_amz_target_describe_key import XAmzTargetDescribeKey, XAmzTargetDescribeKeyOrStr
from .x_amz_target_disable_key import XAmzTargetDisableKey, XAmzTargetDisableKeyOrStr
from .x_amz_target_disconnect_custom_key_store import (
    XAmzTargetDisconnectCustomKeyStore,
    XAmzTargetDisconnectCustomKeyStoreOrStr,
)
from .x_amz_target_enable_key import XAmzTargetEnableKey, XAmzTargetEnableKeyOrStr
from .x_amz_target_enable_key_rotation import XAmzTargetEnableKeyRotation, XAmzTargetEnableKeyRotationOrStr
from .x_amz_target_encapsulate import XAmzTargetEncapsulate, XAmzTargetEncapsulateOrStr
from .x_amz_target_encrypt import XAmzTargetEncrypt, XAmzTargetEncryptOrStr
from .x_amz_target_generate_data_key import XAmzTargetGenerateDataKey, XAmzTargetGenerateDataKeyOrStr
from .x_amz_target_generate_data_key_pair import XAmzTargetGenerateDataKeyPair, XAmzTargetGenerateDataKeyPairOrStr
from .x_amz_target_generate_data_key_pair_without_plaintext import (
    XAmzTargetGenerateDataKeyPairWithoutPlaintext,
    XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr,
)
from .x_amz_target_generate_data_key_without_plaintext import (
    XAmzTargetGenerateDataKeyWithoutPlaintext,
    XAmzTargetGenerateDataKeyWithoutPlaintextOrStr,
)
from .x_amz_target_generate_mac import XAmzTargetGenerateMac, XAmzTargetGenerateMacOrStr
from .x_amz_target_generate_random import XAmzTargetGenerateRandom, XAmzTargetGenerateRandomOrStr
from .x_amz_target_get_key_last_usage import XAmzTargetGetKeyLastUsage, XAmzTargetGetKeyLastUsageOrStr
from .x_amz_target_get_key_rotation_status import XAmzTargetGetKeyRotationStatus, XAmzTargetGetKeyRotationStatusOrStr
from .x_amz_target_get_parameters_for_import import (
    XAmzTargetGetParametersForImport,
    XAmzTargetGetParametersForImportOrStr,
)
from .x_amz_target_get_public_key import XAmzTargetGetPublicKey, XAmzTargetGetPublicKeyOrStr
from .x_amz_target_import_key_material import XAmzTargetImportKeyMaterial, XAmzTargetImportKeyMaterialOrStr
from .x_amz_target_list_aliases import XAmzTargetListAliases, XAmzTargetListAliasesOrStr
from .x_amz_target_list_grants import XAmzTargetListGrants, XAmzTargetListGrantsOrStr
from .x_amz_target_list_key_policies import XAmzTargetListKeyPolicies, XAmzTargetListKeyPoliciesOrStr
from .x_amz_target_list_key_rotations import XAmzTargetListKeyRotations, XAmzTargetListKeyRotationsOrStr
from .x_amz_target_list_keys import XAmzTargetListKeys, XAmzTargetListKeysOrStr
from .x_amz_target_list_resource_tags import XAmzTargetListResourceTags, XAmzTargetListResourceTagsOrStr
from .x_amz_target_list_retirable_grants import XAmzTargetListRetirableGrants, XAmzTargetListRetirableGrantsOrStr
from .x_amz_target_put_key_policy import XAmzTargetPutKeyPolicy, XAmzTargetPutKeyPolicyOrStr
from .x_amz_target_re_encrypt import XAmzTargetReEncrypt, XAmzTargetReEncryptOrStr
from .x_amz_target_replicate_key import XAmzTargetReplicateKey, XAmzTargetReplicateKeyOrStr
from .x_amz_target_retire_grant import XAmzTargetRetireGrant, XAmzTargetRetireGrantOrStr
from .x_amz_target_revoke_grant import XAmzTargetRevokeGrant, XAmzTargetRevokeGrantOrStr
from .x_amz_target_rotate_key_on_demand import XAmzTargetRotateKeyOnDemand, XAmzTargetRotateKeyOnDemandOrStr
from .x_amz_target_schedule_key_deletion import XAmzTargetScheduleKeyDeletion, XAmzTargetScheduleKeyDeletionOrStr
from .x_amz_target_sign import XAmzTargetSign, XAmzTargetSignOrStr
from .x_amz_target_tag_resource import XAmzTargetTagResource, XAmzTargetTagResourceOrStr
from .x_amz_target_untag_resource import XAmzTargetUntagResource, XAmzTargetUntagResourceOrStr
from .x_amz_target_update_alias import XAmzTargetUpdateAlias, XAmzTargetUpdateAliasOrStr
from .x_amz_target_update_custom_key_store import XAmzTargetUpdateCustomKeyStore, XAmzTargetUpdateCustomKeyStoreOrStr
from .x_amz_target_update_key_description import XAmzTargetUpdateKeyDescription, XAmzTargetUpdateKeyDescriptionOrStr
from .x_amz_target_update_primary_region import XAmzTargetUpdatePrimaryRegion, XAmzTargetUpdatePrimaryRegionOrStr
from .x_amz_target_verify import XAmzTargetVerify, XAmzTargetVerifyOrStr
from .x_amz_target_verify_mac import XAmzTargetVerifyMac, XAmzTargetVerifyMacOrStr
from .xks_proxy_connectivity import XksProxyConnectivity, XksProxyConnectivityOrStr
from .xks_proxy_connectivity_update_custom_key_store_request import (
    XksProxyConnectivityUpdateCustomKeyStoreRequest,
    XksProxyConnectivityUpdateCustomKeyStoreRequestOrStr,
)

__all__ = [
    "ConnectionErrorCode",
    "ConnectionErrorCodeOrStr",
    "ConnectionState",
    "ConnectionStateOrStr",
    "Connectivity",
    "ConnectivityOrStr",
    "CustomKeyStoreType",
    "CustomKeyStoreTypeCustomKeyStoresListEntry",
    "CustomKeyStoreTypeCustomKeyStoresListEntryOrStr",
    "CustomKeyStoreTypeOrStr",
    "CustomerMasterKeySpec",
    "CustomerMasterKeySpecAwsKeyManagementServiceOperationsApi",
    "CustomerMasterKeySpecAwsKeyManagementServiceOperationsApiOrStr",
    "CustomerMasterKeySpecKeyMetadata",
    "CustomerMasterKeySpecKeyMetadataOrStr",
    "CustomerMasterKeySpecOrStr",
    "DestinationEncryptionAlgorithm",
    "DestinationEncryptionAlgorithmOrStr",
    "DestinationEncryptionAlgorithmReEncryptResponse",
    "DestinationEncryptionAlgorithmReEncryptResponseOrStr",
    "DryRunModifier",
    "DryRunModifierOrStr",
    "EncapsulationAlgorithm",
    "EncapsulationAlgorithmAwsKeyManagementServiceKeysApi",
    "EncapsulationAlgorithmAwsKeyManagementServiceKeysApiOrStr",
    "EncapsulationAlgorithmEncapsulateResponse",
    "EncapsulationAlgorithmEncapsulateResponseOrStr",
    "EncapsulationAlgorithmGetPublicKeyResponse",
    "EncapsulationAlgorithmGetPublicKeyResponseOrStr",
    "EncapsulationAlgorithmOrStr",
    "EncryptionAlgorithm",
    "EncryptionAlgorithmAwsKeyManagementServiceKeysApi",
    "EncryptionAlgorithmAwsKeyManagementServiceKeysApiOrStr",
    "EncryptionAlgorithmDecryptResponse",
    "EncryptionAlgorithmDecryptResponseOrStr",
    "EncryptionAlgorithmEncryptRequest",
    "EncryptionAlgorithmEncryptRequestOrStr",
    "EncryptionAlgorithmEncryptResponse",
    "EncryptionAlgorithmEncryptResponseOrStr",
    "EncryptionAlgorithmGetPublicKeyResponse",
    "EncryptionAlgorithmGetPublicKeyResponseOrStr",
    "EncryptionAlgorithmOrStr",
    "ExpirationModel",
    "ExpirationModelAwsKeyManagementServiceKeysApi",
    "ExpirationModelAwsKeyManagementServiceKeysApiOrStr",
    "ExpirationModelAwsKeyManagementServiceOperationsApi",
    "ExpirationModelAwsKeyManagementServiceOperationsApiOrStr",
    "ExpirationModelOrStr",
    "ImportState",
    "ImportStateOrStr",
    "ImportType",
    "ImportTypeOrStr",
    "IncludeKeyMaterial",
    "IncludeKeyMaterialOrStr",
    "KeyAgreementAlgorithm",
    "KeyAgreementAlgorithmAwsKeyManagementServiceKeysApi",
    "KeyAgreementAlgorithmAwsKeyManagementServiceKeysApiOrStr",
    "KeyAgreementAlgorithmGetPublicKeyResponse",
    "KeyAgreementAlgorithmGetPublicKeyResponseOrStr",
    "KeyAgreementAlgorithmOrStr",
    "KeyEncryptionAlgorithm",
    "KeyEncryptionAlgorithmOrStr",
    "KeyManager",
    "KeyManagerOrStr",
    "KeyMaterialState",
    "KeyMaterialStateOrStr",
    "KeyOrigin",
    "KeyOriginOrStr",
    "KeyPairSpec",
    "KeyPairSpecOrStr",
    "KeyPairSpecVariantFbrtgy",
    "KeyPairSpecVariantFbrtgyOrStr",
    "KeySpec",
    "KeySpecAwsKeyManagementServiceKeysApi",
    "KeySpecAwsKeyManagementServiceKeysApiOrStr",
    "KeySpecGenerateDataKeyWithoutPlaintextRequest",
    "KeySpecGenerateDataKeyWithoutPlaintextRequestOrStr",
    "KeySpecGetPublicKeyResponse",
    "KeySpecGetPublicKeyResponseOrStr",
    "KeySpecKeyMetadata",
    "KeySpecKeyMetadataOrStr",
    "KeySpecOrStr",
    "KeyState",
    "KeyStateOrStr",
    "KeyUsage",
    "KeyUsageAwsKeyManagementServiceOperationsApi",
    "KeyUsageAwsKeyManagementServiceOperationsApiOrStr",
    "KeyUsageKeyMetadata",
    "KeyUsageKeyMetadataOrStr",
    "KeyUsageOrStr",
    "MacAlgorithm",
    "MacAlgorithmAwsKeyManagementServiceKeysApi",
    "MacAlgorithmAwsKeyManagementServiceKeysApiOrStr",
    "MacAlgorithmAwsKeyManagementServiceOperationsApi",
    "MacAlgorithmAwsKeyManagementServiceOperationsApiOrStr",
    "MacAlgorithmGenerateMacResponse",
    "MacAlgorithmGenerateMacResponseOrStr",
    "MacAlgorithmOrStr",
    "MacAlgorithmVerifyMacRequest",
    "MacAlgorithmVerifyMacRequestOrStr",
    "MacAlgorithmVerifyMacResponse",
    "MacAlgorithmVerifyMacResponseOrStr",
    "MessageType",
    "MessageTypeOrStr",
    "MultiRegionKeyType",
    "MultiRegionKeyTypeOrStr",
    "Operation",
    "OperationAwsKeyManagementServiceOperationsApi",
    "OperationAwsKeyManagementServiceOperationsApiOrStr",
    "OperationGrantListEntry",
    "OperationGrantListEntryOrStr",
    "OperationOrStr",
    "Origin",
    "OriginKeyMetadata",
    "OriginKeyMetadataOrStr",
    "OriginOrStr",
    "RotationType",
    "RotationTypeOrStr",
    "SigningAlgorithm",
    "SigningAlgorithmAwsKeyManagementServiceKeysApi",
    "SigningAlgorithmAwsKeyManagementServiceKeysApiOrStr",
    "SigningAlgorithmOrStr",
    "SigningAlgorithmSignRequest",
    "SigningAlgorithmSignRequestOrStr",
    "SigningAlgorithmSignResponse",
    "SigningAlgorithmSignResponseOrStr",
    "SigningAlgorithmVerifyRequest",
    "SigningAlgorithmVerifyRequestOrStr",
    "SigningAlgorithmVerifyResponse",
    "SigningAlgorithmVerifyResponseOrStr",
    "SourceEncryptionAlgorithm",
    "SourceEncryptionAlgorithmOrStr",
    "SourceEncryptionAlgorithmReEncryptResponse",
    "SourceEncryptionAlgorithmReEncryptResponseOrStr",
    "WrappingAlgorithm",
    "WrappingAlgorithmOrStr",
    "WrappingKeySpec",
    "WrappingKeySpecOrStr",
    "XAmzTarget",
    "XAmzTargetAwsKeyManagementServiceCryptographicOperationsApi",
    "XAmzTargetAwsKeyManagementServiceCryptographicOperationsApiOrStr",
    "XAmzTargetAwsKeyManagementServiceCustomKeyStoreApi",
    "XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr",
    "XAmzTargetAwsKeyManagementServiceGrantApi",
    "XAmzTargetAwsKeyManagementServiceGrantApiOrStr",
    "XAmzTargetAwsKeyManagementServiceKeyPolicyApi",
    "XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr",
    "XAmzTargetAwsKeyManagementServiceKeyRotationApi",
    "XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr",
    "XAmzTargetAwsKeyManagementServiceKeysApi",
    "XAmzTargetAwsKeyManagementServiceKeysApiOrStr",
    "XAmzTargetCancelKeyDeletion",
    "XAmzTargetCancelKeyDeletionOrStr",
    "XAmzTargetCreateCustomKeyStore",
    "XAmzTargetCreateCustomKeyStoreOrStr",
    "XAmzTargetDecrypt",
    "XAmzTargetDecryptOrStr",
    "XAmzTargetDeleteAlias",
    "XAmzTargetDeleteAliasOrStr",
    "XAmzTargetDeleteCustomKeyStore",
    "XAmzTargetDeleteCustomKeyStoreOrStr",
    "XAmzTargetDeleteImportedKeyMaterial",
    "XAmzTargetDeleteImportedKeyMaterialOrStr",
    "XAmzTargetDeriveSharedSecret",
    "XAmzTargetDeriveSharedSecretOrStr",
    "XAmzTargetDescribeCustomKeyStores",
    "XAmzTargetDescribeCustomKeyStoresOrStr",
    "XAmzTargetDescribeKey",
    "XAmzTargetDescribeKeyOrStr",
    "XAmzTargetDisableKey",
    "XAmzTargetDisableKeyOrStr",
    "XAmzTargetDisconnectCustomKeyStore",
    "XAmzTargetDisconnectCustomKeyStoreOrStr",
    "XAmzTargetEnableKey",
    "XAmzTargetEnableKeyOrStr",
    "XAmzTargetEnableKeyRotation",
    "XAmzTargetEnableKeyRotationOrStr",
    "XAmzTargetEncapsulate",
    "XAmzTargetEncapsulateOrStr",
    "XAmzTargetEncrypt",
    "XAmzTargetEncryptOrStr",
    "XAmzTargetGenerateDataKey",
    "XAmzTargetGenerateDataKeyOrStr",
    "XAmzTargetGenerateDataKeyPair",
    "XAmzTargetGenerateDataKeyPairOrStr",
    "XAmzTargetGenerateDataKeyPairWithoutPlaintext",
    "XAmzTargetGenerateDataKeyPairWithoutPlaintextOrStr",
    "XAmzTargetGenerateDataKeyWithoutPlaintext",
    "XAmzTargetGenerateDataKeyWithoutPlaintextOrStr",
    "XAmzTargetGenerateMac",
    "XAmzTargetGenerateMacOrStr",
    "XAmzTargetGenerateRandom",
    "XAmzTargetGenerateRandomOrStr",
    "XAmzTargetGetKeyLastUsage",
    "XAmzTargetGetKeyLastUsageOrStr",
    "XAmzTargetGetKeyRotationStatus",
    "XAmzTargetGetKeyRotationStatusOrStr",
    "XAmzTargetGetParametersForImport",
    "XAmzTargetGetParametersForImportOrStr",
    "XAmzTargetGetPublicKey",
    "XAmzTargetGetPublicKeyOrStr",
    "XAmzTargetImportKeyMaterial",
    "XAmzTargetImportKeyMaterialOrStr",
    "XAmzTargetListAliases",
    "XAmzTargetListAliasesOrStr",
    "XAmzTargetListGrants",
    "XAmzTargetListGrantsOrStr",
    "XAmzTargetListKeyPolicies",
    "XAmzTargetListKeyPoliciesOrStr",
    "XAmzTargetListKeyRotations",
    "XAmzTargetListKeyRotationsOrStr",
    "XAmzTargetListKeys",
    "XAmzTargetListKeysOrStr",
    "XAmzTargetListResourceTags",
    "XAmzTargetListResourceTagsOrStr",
    "XAmzTargetListRetirableGrants",
    "XAmzTargetListRetirableGrantsOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetPutKeyPolicy",
    "XAmzTargetPutKeyPolicyOrStr",
    "XAmzTargetReEncrypt",
    "XAmzTargetReEncryptOrStr",
    "XAmzTargetReplicateKey",
    "XAmzTargetReplicateKeyOrStr",
    "XAmzTargetRetireGrant",
    "XAmzTargetRetireGrantOrStr",
    "XAmzTargetRevokeGrant",
    "XAmzTargetRevokeGrantOrStr",
    "XAmzTargetRotateKeyOnDemand",
    "XAmzTargetRotateKeyOnDemandOrStr",
    "XAmzTargetScheduleKeyDeletion",
    "XAmzTargetScheduleKeyDeletionOrStr",
    "XAmzTargetSign",
    "XAmzTargetSignOrStr",
    "XAmzTargetTagResource",
    "XAmzTargetTagResourceOrStr",
    "XAmzTargetUntagResource",
    "XAmzTargetUntagResourceOrStr",
    "XAmzTargetUpdateAlias",
    "XAmzTargetUpdateAliasOrStr",
    "XAmzTargetUpdateCustomKeyStore",
    "XAmzTargetUpdateCustomKeyStoreOrStr",
    "XAmzTargetUpdateKeyDescription",
    "XAmzTargetUpdateKeyDescriptionOrStr",
    "XAmzTargetUpdatePrimaryRegion",
    "XAmzTargetUpdatePrimaryRegionOrStr",
    "XAmzTargetVerify",
    "XAmzTargetVerifyMac",
    "XAmzTargetVerifyMacOrStr",
    "XAmzTargetVerifyOrStr",
    "XksProxyConnectivity",
    "XksProxyConnectivityOrStr",
    "XksProxyConnectivityUpdateCustomKeyStoreRequest",
    "XksProxyConnectivityUpdateCustomKeyStoreRequestOrStr",
]
