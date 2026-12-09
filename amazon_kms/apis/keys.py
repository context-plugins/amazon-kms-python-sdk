from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_key_error import CreateKeyErrorBody, create_key_error_mapper
from ..errors.describe_key_error import DescribeKeyErrorBody, describe_key_error_mapper
from ..errors.disable_key_error import DisableKeyErrorBody, disable_key_error_mapper
from ..errors.enable_key_error import EnableKeyErrorBody, enable_key_error_mapper
from ..errors.list_keys_error import ListKeysErrorBody, list_keys_error_mapper
from ..errors.replicate_key_error import ReplicateKeyErrorBody, replicate_key_error_mapper
from ..errors.rotate_key_on_demand_error import RotateKeyOnDemandErrorBody, rotate_key_on_demand_error_mapper
from ..errors.schedule_key_deletion_error import ScheduleKeyDeletionErrorBody, schedule_key_deletion_error_mapper
from ..models.enums.x_amz_target_aws_key_management_service_keys_api import (
    XAmzTargetAwsKeyManagementServiceKeysApiOrStr,
)
from ..models.enums.x_amz_target_describe_key import XAmzTargetDescribeKeyOrStr
from ..models.enums.x_amz_target_disable_key import XAmzTargetDisableKeyOrStr
from ..models.enums.x_amz_target_enable_key import XAmzTargetEnableKeyOrStr
from ..models.enums.x_amz_target_list_keys import XAmzTargetListKeysOrStr
from ..models.enums.x_amz_target_replicate_key import XAmzTargetReplicateKeyOrStr
from ..models.enums.x_amz_target_rotate_key_on_demand import XAmzTargetRotateKeyOnDemandOrStr
from ..models.enums.x_amz_target_schedule_key_deletion import XAmzTargetScheduleKeyDeletionOrStr
from ..server.server import Server


class Keys:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = KeysWithRawResponse(client, server, auth)

    def create_key(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceKeysApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a unique customer managed KMS key in your Amazon Web Services account and Region. You can use a KMS
        key in cryptographic operations, such as encryption and signing. Some Amazon Web Services services let you use
        KMS keys that you create and manage to protect your service resources. A KMS key is a logical representation of
        a cryptographic key. In addition to the key material used in cryptographic operations, a KMS key includes
        metadata, such as the key ID, key policy, creation date, description, and key state. Use the parameters of
        CreateKey to specify the type of KMS key, the source of its key material, its key policy, description, tags, and
        other properties. KMS has replaced the term customer master key (CMK) with Key Management Service key and KMS
        key. The concept has not changed. To prevent breaking changes, KMS is keeping some variations of this term. To
        create different types of KMS keys, use the following guidance: Symmetric encryption KMS key By default,
        CreateKey creates a symmetric encryption KMS key with key material that KMS generates. This is the basic and
        most widely used type of KMS key, and provides the best performance. To create a symmetric encryption KMS ke

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmClusterInvalidConfigurationException; CustomKeyStoreInvalidStateException;
                CustomKeyStoreNotFoundException; InvalidArnException; LimitExceededException;
                MalformedPolicyDocumentException; TagException; UnsupportedOperationException;
                XksKeyAlreadyInUseException; XksKeyInvalidConfigurationException; XksKeyNotFoundException
                DependencyTimeoutException KMSInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_key(x_amz_target, request_options=request_options))

    def describe_key(
        self, x_amz_target: XAmzTargetDescribeKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides detailed information about a KMS key. You can run DescribeKey on a customer managed key or an Amazon
        Web Services managed key. This detailed information includes the key ARN, creation date (and deletion date, if
        applicable), the key state, and the origin and expiration date (if any) of the key material. It includes fields,
        like KeySpec, that help you distinguish different types of KMS keys. It also displays the key usage (encryption,
        signing, or generating and verifying MACs) and the algorithms that the KMS key supports. For multi-Region keys,
        DescribeKey displays the primary key and all related replica keys. For KMS keys in CloudHSM key stores, it
        includes information about the key store, such as the key store ID and the CloudHSM cluster ID. For KMS keys in
        external key stores, it includes the custom key store ID and the ID of the external key. DescribeKey does not
        return the following information: Aliases associated with the KMS key. To get this information, use ListAliases.
        Whether automatic key rotation is enabled on the KMS key. To get this information, use GetKeyRotationStatus.
        Also, some key states prevent a KMS key from being automatically rotated. For details, see

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_key(x_amz_target, request_options=request_options))

    def disable_key(
        self, x_amz_target: XAmzTargetDisableKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Sets the state of a KMS key to disabled. This change temporarily prevents use of the KMS key for
        cryptographic operations. The KMS key that you use for this operation must be in a compatible key state. For
        more information about how key state affects the use of a KMS key, see Key states of KMS keys in the Key
        Management Service Developer Guide . Cross-account use: No. You cannot perform this operation on a KMS key in a
        different Amazon Web Services account. Required permissions: kms:DisableKey (key policy) Related operations:
        EnableKey Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS
        eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_key(x_amz_target, request_options=request_options))

    def enable_key(
        self, x_amz_target: XAmzTargetEnableKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Sets the key state of a KMS key to enabled. This allows you to use the KMS key for cryptographic operations.
        The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of
        KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot perform this operation
        on a KMS key in a different Amazon Web Services account. Required permissions: kms:EnableKey (key policy)
        Related operations: DisableKey Eventual consistency: The KMS API follows an eventual consistency model. For more
        information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; LimitExceededException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_key(x_amz_target, request_options=request_options))

    def list_keys(
        self, x_amz_target: XAmzTargetListKeysOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of all KMS keys in the caller's Amazon Web Services account and Region. Cross-account use: No.
        You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions:
        kms:ListKeys (IAM policy) Related operations: CreateKey DescribeKey ListAliases ListResourceTags Eventual
        consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual
        consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidMarkerException KMSInternalException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_keys(x_amz_target, request_options=request_options))

    def replicate_key(
        self, x_amz_target: XAmzTargetReplicateKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Replicates a multi-Region key into the specified Region. This operation creates a multi-Region replica key
        based on a multi-Region primary key in a different Region of the same Amazon Web Services partition. You can
        create multiple replicas of a primary key, but each must be in a different Region. To create a multi-Region
        primary key, use the CreateKey operation. This operation supports multi-Region keys, an KMS feature that lets
        you create multiple interoperable KMS keys in different Amazon Web Services Regions. Because these KMS keys have
        the same key ID, key material, and other metadata, you can use them interchangeably to encrypt data in one
        Amazon Web Services Region and decrypt it in a different Amazon Web Services Region without re-encrypting the
        data or making a cross-Region call. For more information about multi-Region keys, see Multi-Region keys in KMS
        in the Key Management Service Developer Guide. A replica key is a fully-functional KMS key that can be used
        independently of its primary and peer replica keys. A primary key and its replica keys share properties that
        make them interoperable. They have the same key ID and key material. They also have the same key spec, key u

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsException; DisabledException; KMSInvalidStateException InvalidArnException;
                LimitExceededException; MalformedPolicyDocumentException; TagException; UnsupportedOperationException
                KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.replicate_key(x_amz_target, request_options=request_options))

    def rotate_key_on_demand(
        self, x_amz_target: XAmzTargetRotateKeyOnDemandOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Immediately initiates rotation of the key material of the specified symmetric encryption KMS key. You can
        perform on-demand rotation of the key material in customer managed KMS keys, regardless of whether or not
        automatic key rotation is enabled. On-demand rotations do not change existing automatic rotation schedules. For
        example, consider a KMS key that has automatic key rotation enabled with a rotation period of 730 days. If the
        key is scheduled to automatically rotate on April 14, 2024, and you perform an on-demand rotation on April 10,
        2024, the key will automatically rotate, as scheduled, on April 14, 2024 and every 730 days thereafter. You can
        perform on-demand key rotation a maximum of 25 times per KMS key. You can use the KMS console to view the number
        of remaining on-demand rotations available for a KMS key. You can use GetKeyRotationStatus to identify any in
        progress on-demand rotations. You can use ListKeyRotations to identify the date that completed on-demand
        rotations were performed. You can monitor rotation of the key material for your KMS keys in CloudTrail and
        Amazon CloudWatch. On-demand key rotation is supported only on symmetric encryption KMS keys. You cannot pe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; DisabledException; KMSInvalidStateException DependencyTimeoutException
                InvalidArnException; LimitExceededException; UnsupportedOperationException KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.rotate_key_on_demand(x_amz_target, request_options=request_options))

    def schedule_key_deletion(
        self, x_amz_target: XAmzTargetScheduleKeyDeletionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Schedules the deletion of a KMS key. By default, KMS applies a waiting period of 30 days, but you can specify
        a waiting period of 7-30 days. When this operation is successful, the key state of the KMS key changes to
        PendingDeletion and the key can't be used in any cryptographic operations. It remains in this state for the
        duration of the waiting period. Before the waiting period ends, you can use CancelKeyDeletion to cancel the
        deletion of the KMS key. After the waiting period ends, KMS deletes the KMS key, its key material, and all KMS
        data associated with it, including all aliases that refer to it. Deleting a KMS key is a destructive and
        potentially dangerous operation. When a KMS key is deleted, all data that was encrypted under the KMS key is
        unrecoverable. (The only exception is a multi-Region replica key, or an asymmetric or HMAC KMS key with imported
        key material.) To prevent the use of a KMS key without deleting it, use DisableKey. You can schedule the
        deletion of a multi-Region primary key and its replica keys at any time. However, KMS will not delete a
        multi-Region primary key with existing replica keys. If you schedule the deletion of a primary key with
        replicas, its key

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.schedule_key_deletion(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> KeysWithRawResponse:
        return self._with_raw_response


class AsyncKeys:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncKeysWithRawResponse(client, server, auth)

    async def create_key(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceKeysApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a unique customer managed KMS key in your Amazon Web Services account and Region. You can use a KMS
        key in cryptographic operations, such as encryption and signing. Some Amazon Web Services services let you use
        KMS keys that you create and manage to protect your service resources. A KMS key is a logical representation of
        a cryptographic key. In addition to the key material used in cryptographic operations, a KMS key includes
        metadata, such as the key ID, key policy, creation date, description, and key state. Use the parameters of
        CreateKey to specify the type of KMS key, the source of its key material, its key policy, description, tags, and
        other properties. KMS has replaced the term customer master key (CMK) with Key Management Service key and KMS
        key. The concept has not changed. To prevent breaking changes, KMS is keeping some variations of this term. To
        create different types of KMS keys, use the following guidance: Symmetric encryption KMS key By default,
        CreateKey creates a symmetric encryption KMS key with key material that KMS generates. This is the basic and
        most widely used type of KMS key, and provides the best performance. To create a symmetric encryption KMS ke

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmClusterInvalidConfigurationException; CustomKeyStoreInvalidStateException;
                CustomKeyStoreNotFoundException; InvalidArnException; LimitExceededException;
                MalformedPolicyDocumentException; TagException; UnsupportedOperationException;
                XksKeyAlreadyInUseException; XksKeyInvalidConfigurationException; XksKeyNotFoundException
                DependencyTimeoutException KMSInternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_key(x_amz_target, request_options=request_options))

    async def describe_key(
        self, x_amz_target: XAmzTargetDescribeKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Provides detailed information about a KMS key. You can run DescribeKey on a customer managed key or an Amazon
        Web Services managed key. This detailed information includes the key ARN, creation date (and deletion date, if
        applicable), the key state, and the origin and expiration date (if any) of the key material. It includes fields,
        like KeySpec, that help you distinguish different types of KMS keys. It also displays the key usage (encryption,
        signing, or generating and verifying MACs) and the algorithms that the KMS key supports. For multi-Region keys,
        DescribeKey displays the primary key and all related replica keys. For KMS keys in CloudHSM key stores, it
        includes information about the key store, such as the key store ID and the CloudHSM cluster ID. For KMS keys in
        external key stores, it includes the custom key store ID and the ID of the external key. DescribeKey does not
        return the following information: Aliases associated with the KMS key. To get this information, use ListAliases.
        Whether automatic key rotation is enabled on the KMS key. To get this information, use GetKeyRotationStatus.
        Also, some key states prevent a KMS key from being automatically rotated. For details, see

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_key(x_amz_target, request_options=request_options))

    async def disable_key(
        self, x_amz_target: XAmzTargetDisableKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Sets the state of a KMS key to disabled. This change temporarily prevents use of the KMS key for
        cryptographic operations. The KMS key that you use for this operation must be in a compatible key state. For
        more information about how key state affects the use of a KMS key, see Key states of KMS keys in the Key
        Management Service Developer Guide . Cross-account use: No. You cannot perform this operation on a KMS key in a
        different Amazon Web Services account. Required permissions: kms:DisableKey (key policy) Related operations:
        EnableKey Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS
        eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disable_key(x_amz_target, request_options=request_options))

    async def enable_key(
        self, x_amz_target: XAmzTargetEnableKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Sets the key state of a KMS key to enabled. This allows you to use the KMS key for cryptographic operations.
        The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of
        KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot perform this operation
        on a KMS key in a different Amazon Web Services account. Required permissions: kms:EnableKey (key policy)
        Related operations: DisableKey Eventual consistency: The KMS API follows an eventual consistency model. For more
        information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; LimitExceededException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_key(x_amz_target, request_options=request_options))

    async def list_keys(
        self, x_amz_target: XAmzTargetListKeysOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of all KMS keys in the caller's Amazon Web Services account and Region. Cross-account use: No.
        You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions:
        kms:ListKeys (IAM policy) Related operations: CreateKey DescribeKey ListAliases ListResourceTags Eventual
        consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual
        consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidMarkerException KMSInternalException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_keys(x_amz_target, request_options=request_options))

    async def replicate_key(
        self, x_amz_target: XAmzTargetReplicateKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Replicates a multi-Region key into the specified Region. This operation creates a multi-Region replica key
        based on a multi-Region primary key in a different Region of the same Amazon Web Services partition. You can
        create multiple replicas of a primary key, but each must be in a different Region. To create a multi-Region
        primary key, use the CreateKey operation. This operation supports multi-Region keys, an KMS feature that lets
        you create multiple interoperable KMS keys in different Amazon Web Services Regions. Because these KMS keys have
        the same key ID, key material, and other metadata, you can use them interchangeably to encrypt data in one
        Amazon Web Services Region and decrypt it in a different Amazon Web Services Region without re-encrypting the
        data or making a cross-Region call. For more information about multi-Region keys, see Multi-Region keys in KMS
        in the Key Management Service Developer Guide. A replica key is a fully-functional KMS key that can be used
        independently of its primary and peer replica keys. A primary key and its replica keys share properties that
        make them interoperable. They have the same key ID and key material. They also have the same key spec, key u

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsException; DisabledException; KMSInvalidStateException InvalidArnException;
                LimitExceededException; MalformedPolicyDocumentException; TagException; UnsupportedOperationException
                KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.replicate_key(x_amz_target, request_options=request_options))

    async def rotate_key_on_demand(
        self,
        x_amz_target: XAmzTargetRotateKeyOnDemandOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Immediately initiates rotation of the key material of the specified symmetric encryption KMS key. You can
        perform on-demand rotation of the key material in customer managed KMS keys, regardless of whether or not
        automatic key rotation is enabled. On-demand rotations do not change existing automatic rotation schedules. For
        example, consider a KMS key that has automatic key rotation enabled with a rotation period of 730 days. If the
        key is scheduled to automatically rotate on April 14, 2024, and you perform an on-demand rotation on April 10,
        2024, the key will automatically rotate, as scheduled, on April 14, 2024 and every 730 days thereafter. You can
        perform on-demand key rotation a maximum of 25 times per KMS key. You can use the KMS console to view the number
        of remaining on-demand rotations available for a KMS key. You can use GetKeyRotationStatus to identify any in
        progress on-demand rotations. You can use ListKeyRotations to identify the date that completed on-demand
        rotations were performed. You can monitor rotation of the key material for your KMS keys in CloudTrail and
        Amazon CloudWatch. On-demand key rotation is supported only on symmetric encryption KMS keys. You cannot pe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; DisabledException; KMSInvalidStateException DependencyTimeoutException
                InvalidArnException; LimitExceededException; UnsupportedOperationException KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.rotate_key_on_demand(x_amz_target, request_options=request_options))

    async def schedule_key_deletion(
        self,
        x_amz_target: XAmzTargetScheduleKeyDeletionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Schedules the deletion of a KMS key. By default, KMS applies a waiting period of 30 days, but you can specify
        a waiting period of 7-30 days. When this operation is successful, the key state of the KMS key changes to
        PendingDeletion and the key can't be used in any cryptographic operations. It remains in this state for the
        duration of the waiting period. Before the waiting period ends, you can use CancelKeyDeletion to cancel the
        deletion of the KMS key. After the waiting period ends, KMS deletes the KMS key, its key material, and all KMS
        data associated with it, including all aliases that refer to it. Deleting a KMS key is a destructive and
        potentially dangerous operation. When a KMS key is deleted, all data that was encrypted under the KMS key is
        unrecoverable. (The only exception is a multi-Region replica key, or an asymmetric or HMAC KMS key with imported
        key material.) To prevent the use of a KMS key without deleting it, use DisableKey. You can schedule the
        deletion of a multi-Region primary key and its replica keys at any time. However, KMS will not delete a
        multi-Region primary key with existing replica keys. If you schedule the deletion of a primary key with
        replicas, its key

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.schedule_key_deletion(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncKeysWithRawResponse:
        return self._with_raw_response


class KeysWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_key(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceKeysApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateKeyErrorBody]:
        """Creates a unique customer managed KMS key in your Amazon Web Services account and Region. You can use a KMS
        key in cryptographic operations, such as encryption and signing. Some Amazon Web Services services let you use
        KMS keys that you create and manage to protect your service resources. A KMS key is a logical representation of
        a cryptographic key. In addition to the key material used in cryptographic operations, a KMS key includes
        metadata, such as the key ID, key policy, creation date, description, and key state. Use the parameters of
        CreateKey to specify the type of KMS key, the source of its key material, its key policy, description, tags, and
        other properties. KMS has replaced the term customer master key (CMK) with Key Management Service key and KMS
        key. The concept has not changed. To prevent breaking changes, KMS is keeping some variations of this term. To
        create different types of KMS keys, use the following guidance: Symmetric encryption KMS key By default,
        CreateKey creates a symmetric encryption KMS key with key material that KMS generates. This is the basic and
        most widely used type of KMS key, and provides the best performance. To create a symmetric encryption KMS ke

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateKey"),
            headers=[
                param[XAmzTargetAwsKeyManagementServiceKeysApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_key_error_mapper,
            request_options=request_options,
        )

    def describe_key(
        self, x_amz_target: XAmzTargetDescribeKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeKeyErrorBody]:
        """Provides detailed information about a KMS key. You can run DescribeKey on a customer managed key or an Amazon
        Web Services managed key. This detailed information includes the key ARN, creation date (and deletion date, if
        applicable), the key state, and the origin and expiration date (if any) of the key material. It includes fields,
        like KeySpec, that help you distinguish different types of KMS keys. It also displays the key usage (encryption,
        signing, or generating and verifying MACs) and the algorithms that the KMS key supports. For multi-Region keys,
        DescribeKey displays the primary key and all related replica keys. For KMS keys in CloudHSM key stores, it
        includes information about the key store, such as the key store ID and the CloudHSM cluster ID. For KMS keys in
        external key stores, it includes the custom key store ID and the ID of the external key. DescribeKey does not
        return the following information: Aliases associated with the KMS key. To get this information, use ListAliases.
        Whether automatic key rotation is enabled on the KMS key. To get this information, use GetKeyRotationStatus.
        Also, some key states prevent a KMS key from being automatically rotated. For details, see

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeKey"),
            headers=[
                param[XAmzTargetDescribeKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_key_error_mapper,
            request_options=request_options,
        )

    def disable_key(
        self, x_amz_target: XAmzTargetDisableKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableKeyErrorBody]:
        """Sets the state of a KMS key to disabled. This change temporarily prevents use of the KMS key for
        cryptographic operations. The KMS key that you use for this operation must be in a compatible key state. For
        more information about how key state affects the use of a KMS key, see Key states of KMS keys in the Key
        Management Service Developer Guide . Cross-account use: No. You cannot perform this operation on a KMS key in a
        different Amazon Web Services account. Required permissions: kms:DisableKey (key policy) Related operations:
        EnableKey Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS
        eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableKey"),
            headers=[
                param[XAmzTargetDisableKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_key_error_mapper,
            request_options=request_options,
        )

    def enable_key(
        self, x_amz_target: XAmzTargetEnableKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableKeyErrorBody]:
        """Sets the key state of a KMS key to enabled. This allows you to use the KMS key for cryptographic operations.
        The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of
        KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot perform this operation
        on a KMS key in a different Amazon Web Services account. Required permissions: kms:EnableKey (key policy)
        Related operations: DisableKey Eventual consistency: The KMS API follows an eventual consistency model. For more
        information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableKey"),
            headers=[
                param[XAmzTargetEnableKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_key_error_mapper,
            request_options=request_options,
        )

    def list_keys(
        self, x_amz_target: XAmzTargetListKeysOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListKeysErrorBody]:
        """Gets a list of all KMS keys in the caller's Amazon Web Services account and Region. Cross-account use: No.
        You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions:
        kms:ListKeys (IAM policy) Related operations: CreateKey DescribeKey ListAliases ListResourceTags Eventual
        consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual
        consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListKeys"),
            headers=[
                param[XAmzTargetListKeysOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_keys_error_mapper,
            request_options=request_options,
        )

    def replicate_key(
        self, x_amz_target: XAmzTargetReplicateKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReplicateKeyErrorBody]:
        """Replicates a multi-Region key into the specified Region. This operation creates a multi-Region replica key
        based on a multi-Region primary key in a different Region of the same Amazon Web Services partition. You can
        create multiple replicas of a primary key, but each must be in a different Region. To create a multi-Region
        primary key, use the CreateKey operation. This operation supports multi-Region keys, an KMS feature that lets
        you create multiple interoperable KMS keys in different Amazon Web Services Regions. Because these KMS keys have
        the same key ID, key material, and other metadata, you can use them interchangeably to encrypt data in one
        Amazon Web Services Region and decrypt it in a different Amazon Web Services Region without re-encrypting the
        data or making a cross-Region call. For more information about multi-Region keys, see Multi-Region keys in KMS
        in the Key Management Service Developer Guide. A replica key is a fully-functional KMS key that can be used
        independently of its primary and peer replica keys. A primary key and its replica keys share properties that
        make them interoperable. They have the same key ID and key material. They also have the same key spec, key u

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReplicateKey"),
            headers=[
                param[XAmzTargetReplicateKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=replicate_key_error_mapper,
            request_options=request_options,
        )

    def rotate_key_on_demand(
        self, x_amz_target: XAmzTargetRotateKeyOnDemandOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RotateKeyOnDemandErrorBody]:
        """Immediately initiates rotation of the key material of the specified symmetric encryption KMS key. You can
        perform on-demand rotation of the key material in customer managed KMS keys, regardless of whether or not
        automatic key rotation is enabled. On-demand rotations do not change existing automatic rotation schedules. For
        example, consider a KMS key that has automatic key rotation enabled with a rotation period of 730 days. If the
        key is scheduled to automatically rotate on April 14, 2024, and you perform an on-demand rotation on April 10,
        2024, the key will automatically rotate, as scheduled, on April 14, 2024 and every 730 days thereafter. You can
        perform on-demand key rotation a maximum of 25 times per KMS key. You can use the KMS console to view the number
        of remaining on-demand rotations available for a KMS key. You can use GetKeyRotationStatus to identify any in
        progress on-demand rotations. You can use ListKeyRotations to identify the date that completed on-demand
        rotations were performed. You can monitor rotation of the key material for your KMS keys in CloudTrail and
        Amazon CloudWatch. On-demand key rotation is supported only on symmetric encryption KMS keys. You cannot pe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RotateKeyOnDemand"),
            headers=[
                param[XAmzTargetRotateKeyOnDemandOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=rotate_key_on_demand_error_mapper,
            request_options=request_options,
        )

    def schedule_key_deletion(
        self, x_amz_target: XAmzTargetScheduleKeyDeletionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ScheduleKeyDeletionErrorBody]:
        """Schedules the deletion of a KMS key. By default, KMS applies a waiting period of 30 days, but you can specify
        a waiting period of 7-30 days. When this operation is successful, the key state of the KMS key changes to
        PendingDeletion and the key can't be used in any cryptographic operations. It remains in this state for the
        duration of the waiting period. Before the waiting period ends, you can use CancelKeyDeletion to cancel the
        deletion of the KMS key. After the waiting period ends, KMS deletes the KMS key, its key material, and all KMS
        data associated with it, including all aliases that refer to it. Deleting a KMS key is a destructive and
        potentially dangerous operation. When a KMS key is deleted, all data that was encrypted under the KMS key is
        unrecoverable. (The only exception is a multi-Region replica key, or an asymmetric or HMAC KMS key with imported
        key material.) To prevent the use of a KMS key without deleting it, use DisableKey. You can schedule the
        deletion of a multi-Region primary key and its replica keys at any time. However, KMS will not delete a
        multi-Region primary key with existing replica keys. If you schedule the deletion of a primary key with
        replicas, its key

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ScheduleKeyDeletion"),
            headers=[
                param[XAmzTargetScheduleKeyDeletionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=schedule_key_deletion_error_mapper,
            request_options=request_options,
        )


class AsyncKeysWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_key(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceKeysApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateKeyErrorBody]:
        """Creates a unique customer managed KMS key in your Amazon Web Services account and Region. You can use a KMS
        key in cryptographic operations, such as encryption and signing. Some Amazon Web Services services let you use
        KMS keys that you create and manage to protect your service resources. A KMS key is a logical representation of
        a cryptographic key. In addition to the key material used in cryptographic operations, a KMS key includes
        metadata, such as the key ID, key policy, creation date, description, and key state. Use the parameters of
        CreateKey to specify the type of KMS key, the source of its key material, its key policy, description, tags, and
        other properties. KMS has replaced the term customer master key (CMK) with Key Management Service key and KMS
        key. The concept has not changed. To prevent breaking changes, KMS is keeping some variations of this term. To
        create different types of KMS keys, use the following guidance: Symmetric encryption KMS key By default,
        CreateKey creates a symmetric encryption KMS key with key material that KMS generates. This is the basic and
        most widely used type of KMS key, and provides the best performance. To create a symmetric encryption KMS ke

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateKey"),
            headers=[
                param[XAmzTargetAwsKeyManagementServiceKeysApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_key_error_mapper,
            request_options=request_options,
        )

    async def describe_key(
        self, x_amz_target: XAmzTargetDescribeKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeKeyErrorBody]:
        """Provides detailed information about a KMS key. You can run DescribeKey on a customer managed key or an Amazon
        Web Services managed key. This detailed information includes the key ARN, creation date (and deletion date, if
        applicable), the key state, and the origin and expiration date (if any) of the key material. It includes fields,
        like KeySpec, that help you distinguish different types of KMS keys. It also displays the key usage (encryption,
        signing, or generating and verifying MACs) and the algorithms that the KMS key supports. For multi-Region keys,
        DescribeKey displays the primary key and all related replica keys. For KMS keys in CloudHSM key stores, it
        includes information about the key store, such as the key store ID and the CloudHSM cluster ID. For KMS keys in
        external key stores, it includes the custom key store ID and the ID of the external key. DescribeKey does not
        return the following information: Aliases associated with the KMS key. To get this information, use ListAliases.
        Whether automatic key rotation is enabled on the KMS key. To get this information, use GetKeyRotationStatus.
        Also, some key states prevent a KMS key from being automatically rotated. For details, see

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeKey"),
            headers=[
                param[XAmzTargetDescribeKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_key_error_mapper,
            request_options=request_options,
        )

    async def disable_key(
        self, x_amz_target: XAmzTargetDisableKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisableKeyErrorBody]:
        """Sets the state of a KMS key to disabled. This change temporarily prevents use of the KMS key for
        cryptographic operations. The KMS key that you use for this operation must be in a compatible key state. For
        more information about how key state affects the use of a KMS key, see Key states of KMS keys in the Key
        Management Service Developer Guide . Cross-account use: No. You cannot perform this operation on a KMS key in a
        different Amazon Web Services account. Required permissions: kms:DisableKey (key policy) Related operations:
        EnableKey Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS
        eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableKey"),
            headers=[
                param[XAmzTargetDisableKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_key_error_mapper,
            request_options=request_options,
        )

    async def enable_key(
        self, x_amz_target: XAmzTargetEnableKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableKeyErrorBody]:
        """Sets the key state of a KMS key to enabled. This allows you to use the KMS key for cryptographic operations.
        The KMS key that you use for this operation must be in a compatible key state. For details, see Key states of
        KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot perform this operation
        on a KMS key in a different Amazon Web Services account. Required permissions: kms:EnableKey (key policy)
        Related operations: DisableKey Eventual consistency: The KMS API follows an eventual consistency model. For more
        information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableKey"),
            headers=[
                param[XAmzTargetEnableKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_key_error_mapper,
            request_options=request_options,
        )

    async def list_keys(
        self, x_amz_target: XAmzTargetListKeysOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListKeysErrorBody]:
        """Gets a list of all KMS keys in the caller's Amazon Web Services account and Region. Cross-account use: No.
        You cannot perform this operation on a KMS key in a different Amazon Web Services account. Required permissions:
        kms:ListKeys (IAM policy) Related operations: CreateKey DescribeKey ListAliases ListResourceTags Eventual
        consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual
        consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListKeys"),
            headers=[
                param[XAmzTargetListKeysOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_keys_error_mapper,
            request_options=request_options,
        )

    async def replicate_key(
        self, x_amz_target: XAmzTargetReplicateKeyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ReplicateKeyErrorBody]:
        """Replicates a multi-Region key into the specified Region. This operation creates a multi-Region replica key
        based on a multi-Region primary key in a different Region of the same Amazon Web Services partition. You can
        create multiple replicas of a primary key, but each must be in a different Region. To create a multi-Region
        primary key, use the CreateKey operation. This operation supports multi-Region keys, an KMS feature that lets
        you create multiple interoperable KMS keys in different Amazon Web Services Regions. Because these KMS keys have
        the same key ID, key material, and other metadata, you can use them interchangeably to encrypt data in one
        Amazon Web Services Region and decrypt it in a different Amazon Web Services Region without re-encrypting the
        data or making a cross-Region call. For more information about multi-Region keys, see Multi-Region keys in KMS
        in the Key Management Service Developer Guide. A replica key is a fully-functional KMS key that can be used
        independently of its primary and peer replica keys. A primary key and its replica keys share properties that
        make them interoperable. They have the same key ID and key material. They also have the same key spec, key u

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ReplicateKey"),
            headers=[
                param[XAmzTargetReplicateKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=replicate_key_error_mapper,
            request_options=request_options,
        )

    async def rotate_key_on_demand(
        self,
        x_amz_target: XAmzTargetRotateKeyOnDemandOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RotateKeyOnDemandErrorBody]:
        """Immediately initiates rotation of the key material of the specified symmetric encryption KMS key. You can
        perform on-demand rotation of the key material in customer managed KMS keys, regardless of whether or not
        automatic key rotation is enabled. On-demand rotations do not change existing automatic rotation schedules. For
        example, consider a KMS key that has automatic key rotation enabled with a rotation period of 730 days. If the
        key is scheduled to automatically rotate on April 14, 2024, and you perform an on-demand rotation on April 10,
        2024, the key will automatically rotate, as scheduled, on April 14, 2024 and every 730 days thereafter. You can
        perform on-demand key rotation a maximum of 25 times per KMS key. You can use the KMS console to view the number
        of remaining on-demand rotations available for a KMS key. You can use GetKeyRotationStatus to identify any in
        progress on-demand rotations. You can use ListKeyRotations to identify the date that completed on-demand
        rotations were performed. You can monitor rotation of the key material for your KMS keys in CloudTrail and
        Amazon CloudWatch. On-demand key rotation is supported only on symmetric encryption KMS keys. You cannot pe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RotateKeyOnDemand"),
            headers=[
                param[XAmzTargetRotateKeyOnDemandOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=rotate_key_on_demand_error_mapper,
            request_options=request_options,
        )

    async def schedule_key_deletion(
        self,
        x_amz_target: XAmzTargetScheduleKeyDeletionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ScheduleKeyDeletionErrorBody]:
        """Schedules the deletion of a KMS key. By default, KMS applies a waiting period of 30 days, but you can specify
        a waiting period of 7-30 days. When this operation is successful, the key state of the KMS key changes to
        PendingDeletion and the key can't be used in any cryptographic operations. It remains in this state for the
        duration of the waiting period. Before the waiting period ends, you can use CancelKeyDeletion to cancel the
        deletion of the KMS key. After the waiting period ends, KMS deletes the KMS key, its key material, and all KMS
        data associated with it, including all aliases that refer to it. Deleting a KMS key is a destructive and
        potentially dangerous operation. When a KMS key is deleted, all data that was encrypted under the KMS key is
        unrecoverable. (The only exception is a multi-Region replica key, or an asymmetric or HMAC KMS key with imported
        key material.) To prevent the use of a KMS key without deleting it, use DisableKey. You can schedule the
        deletion of a multi-Region primary key and its replica keys at any time. However, KMS will not delete a
        multi-Region primary key with existing replica keys. If you schedule the deletion of a primary key with
        replicas, its key

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ScheduleKeyDeletion"),
            headers=[
                param[XAmzTargetScheduleKeyDeletionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=schedule_key_deletion_error_mapper,
            request_options=request_options,
        )
