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
from ..errors.disable_key_rotation_error import DisableKeyRotationErrorBody, disable_key_rotation_error_mapper
from ..errors.enable_key_rotation_error import EnableKeyRotationErrorBody, enable_key_rotation_error_mapper
from ..errors.list_key_rotations_error import ListKeyRotationsErrorBody, list_key_rotations_error_mapper
from ..models.enums.x_amz_target_aws_key_management_service_key_rotation_api import (
    XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr,
)
from ..models.enums.x_amz_target_enable_key_rotation import XAmzTargetEnableKeyRotationOrStr
from ..models.enums.x_amz_target_list_key_rotations import XAmzTargetListKeyRotationsOrStr
from ..server.server import Server


class KeyRotation:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = KeyRotationWithRawResponse(client, server, auth)

    def disable_key_rotation(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables automatic rotation of the key material of the specified symmetric encryption KMS key. Automatic key
        rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic rotation of asymmetric
        KMS keys, HMAC KMS keys, KMS keys with imported key material, or KMS keys in a custom key store. To enable or
        disable automatic rotation of a set of related multi-Region keys, set the property on the primary key. You can
        enable (EnableKeyRotation) and disable automatic rotation of the key material in customer managed KMS keys. Key
        material rotation of Amazon Web Services managed KMS keys is not configurable. KMS always rotates the key
        material for every year. Rotation of Amazon Web Services owned KMS keys varies. In May 2022, KMS changed the
        rotation schedule for Amazon Web Services managed keys from every three years to every year. For details, see
        EnableKeyRotation. The KMS key that you use for this operation must be in a compatible key state. For details,
        see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot
        perform this operation on a KMS key in a different Amazon Web Services account. Required permissions:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException InvalidArnException;
                UnsupportedOperationException KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_key_rotation(x_amz_target, request_options=request_options))

    def enable_key_rotation(
        self, x_amz_target: XAmzTargetEnableKeyRotationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Enables automatic rotation of the key material of the specified symmetric encryption KMS key. By default,
        when you enable automatic rotation of a customer managed KMS key, KMS rotates the key material of the KMS key
        one year (approximately 365 days) from the enable date and every year thereafter. You can use the optional
        RotationPeriodInDays parameter to specify a custom rotation period when you enable key rotation, or you can use
        RotationPeriodInDays to modify the rotation period of a key that you previously enabled automatic key rotation
        on. You can monitor rotation of the key material for your KMS keys in CloudTrail and Amazon CloudWatch. To
        disable rotation of the key material in a customer managed KMS key, use the DisableKeyRotation operation. You
        can use the GetKeyRotationStatus operation to identify any in progress rotations. You can use the
        ListKeyRotations operation to view the details of completed rotations. Automatic key rotation is supported only
        on symmetric encryption KMS keys. You cannot enable automatic rotation of asymmetric KMS keys, HMAC KMS keys,
        KMS keys with imported key material, or KMS keys in a custom key store. To enable or disable automatic rotation
        of a

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException InvalidArnException;
                UnsupportedOperationException KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_key_rotation(x_amz_target, request_options=request_options))

    def list_key_rotations(
        self, x_amz_target: XAmzTargetListKeyRotationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the key materials associated with the specified KMS key. You can use the optional
        IncludeKeyMaterial parameter to control which key materials are included in the response. You must specify the
        KMS key in all requests. You can refine the key rotations list by limiting the number of rotations returned. For
        detailed information about automatic and on-demand key rotations, see Rotate KMS keys in the Key Management
        Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different
        Amazon Web Services account. Required permissions: kms:ListKeyRotations (key policy) Related operations:
        EnableKeyRotation DeleteImportedKeyMaterial DisableKeyRotation GetKeyRotationStatus ImportKeyMaterial
        RotateKeyOnDemand Eventual consistency: The KMS API follows an eventual consistency model. For more information,
        see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArnException; InvalidMarkerException; UnsupportedOperationException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_key_rotations(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> KeyRotationWithRawResponse:
        return self._with_raw_response


class AsyncKeyRotation:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncKeyRotationWithRawResponse(client, server, auth)

    async def disable_key_rotation(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables automatic rotation of the key material of the specified symmetric encryption KMS key. Automatic key
        rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic rotation of asymmetric
        KMS keys, HMAC KMS keys, KMS keys with imported key material, or KMS keys in a custom key store. To enable or
        disable automatic rotation of a set of related multi-Region keys, set the property on the primary key. You can
        enable (EnableKeyRotation) and disable automatic rotation of the key material in customer managed KMS keys. Key
        material rotation of Amazon Web Services managed KMS keys is not configurable. KMS always rotates the key
        material for every year. Rotation of Amazon Web Services owned KMS keys varies. In May 2022, KMS changed the
        rotation schedule for Amazon Web Services managed keys from every three years to every year. For details, see
        EnableKeyRotation. The KMS key that you use for this operation must be in a compatible key state. For details,
        see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot
        perform this operation on a KMS key in a different Amazon Web Services account. Required permissions:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException InvalidArnException;
                UnsupportedOperationException KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disable_key_rotation(x_amz_target, request_options=request_options))

    async def enable_key_rotation(
        self,
        x_amz_target: XAmzTargetEnableKeyRotationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables automatic rotation of the key material of the specified symmetric encryption KMS key. By default,
        when you enable automatic rotation of a customer managed KMS key, KMS rotates the key material of the KMS key
        one year (approximately 365 days) from the enable date and every year thereafter. You can use the optional
        RotationPeriodInDays parameter to specify a custom rotation period when you enable key rotation, or you can use
        RotationPeriodInDays to modify the rotation period of a key that you previously enabled automatic key rotation
        on. You can monitor rotation of the key material for your KMS keys in CloudTrail and Amazon CloudWatch. To
        disable rotation of the key material in a customer managed KMS key, use the DisableKeyRotation operation. You
        can use the GetKeyRotationStatus operation to identify any in progress rotations. You can use the
        ListKeyRotations operation to view the details of completed rotations. Automatic key rotation is supported only
        on symmetric encryption KMS keys. You cannot enable automatic rotation of asymmetric KMS keys, HMAC KMS keys,
        KMS keys with imported key material, or KMS keys in a custom key store. To enable or disable automatic rotation
        of a

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException InvalidArnException;
                UnsupportedOperationException KMSInternalException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_key_rotation(x_amz_target, request_options=request_options))

    async def list_key_rotations(
        self, x_amz_target: XAmzTargetListKeyRotationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the key materials associated with the specified KMS key. You can use the optional
        IncludeKeyMaterial parameter to control which key materials are included in the response. You must specify the
        KMS key in all requests. You can refine the key rotations list by limiting the number of rotations returned. For
        detailed information about automatic and on-demand key rotations, see Rotate KMS keys in the Key Management
        Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different
        Amazon Web Services account. Required permissions: kms:ListKeyRotations (key policy) Related operations:
        EnableKeyRotation DeleteImportedKeyMaterial DisableKeyRotation GetKeyRotationStatus ImportKeyMaterial
        RotateKeyOnDemand Eventual consistency: The KMS API follows an eventual consistency model. For more information,
        see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArnException; InvalidMarkerException; UnsupportedOperationException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_key_rotations(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncKeyRotationWithRawResponse:
        return self._with_raw_response


class KeyRotationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def disable_key_rotation(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableKeyRotationErrorBody]:
        """Disables automatic rotation of the key material of the specified symmetric encryption KMS key. Automatic key
        rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic rotation of asymmetric
        KMS keys, HMAC KMS keys, KMS keys with imported key material, or KMS keys in a custom key store. To enable or
        disable automatic rotation of a set of related multi-Region keys, set the property on the primary key. You can
        enable (EnableKeyRotation) and disable automatic rotation of the key material in customer managed KMS keys. Key
        material rotation of Amazon Web Services managed KMS keys is not configurable. KMS always rotates the key
        material for every year. Rotation of Amazon Web Services owned KMS keys varies. In May 2022, KMS changed the
        rotation schedule for Amazon Web Services managed keys from every three years to every year. For details, see
        EnableKeyRotation. The KMS key that you use for this operation must be in a compatible key state. For details,
        see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot
        perform this operation on a KMS key in a different Amazon Web Services account. Required permissions:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableKeyRotation"),
            headers=[
                param[XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_key_rotation_error_mapper,
            request_options=request_options,
        )

    def enable_key_rotation(
        self, x_amz_target: XAmzTargetEnableKeyRotationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableKeyRotationErrorBody]:
        """Enables automatic rotation of the key material of the specified symmetric encryption KMS key. By default,
        when you enable automatic rotation of a customer managed KMS key, KMS rotates the key material of the KMS key
        one year (approximately 365 days) from the enable date and every year thereafter. You can use the optional
        RotationPeriodInDays parameter to specify a custom rotation period when you enable key rotation, or you can use
        RotationPeriodInDays to modify the rotation period of a key that you previously enabled automatic key rotation
        on. You can monitor rotation of the key material for your KMS keys in CloudTrail and Amazon CloudWatch. To
        disable rotation of the key material in a customer managed KMS key, use the DisableKeyRotation operation. You
        can use the GetKeyRotationStatus operation to identify any in progress rotations. You can use the
        ListKeyRotations operation to view the details of completed rotations. Automatic key rotation is supported only
        on symmetric encryption KMS keys. You cannot enable automatic rotation of asymmetric KMS keys, HMAC KMS keys,
        KMS keys with imported key material, or KMS keys in a custom key store. To enable or disable automatic rotation
        of a

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableKeyRotation"),
            headers=[
                param[XAmzTargetEnableKeyRotationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_key_rotation_error_mapper,
            request_options=request_options,
        )

    def list_key_rotations(
        self, x_amz_target: XAmzTargetListKeyRotationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListKeyRotationsErrorBody]:
        """Returns information about the key materials associated with the specified KMS key. You can use the optional
        IncludeKeyMaterial parameter to control which key materials are included in the response. You must specify the
        KMS key in all requests. You can refine the key rotations list by limiting the number of rotations returned. For
        detailed information about automatic and on-demand key rotations, see Rotate KMS keys in the Key Management
        Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different
        Amazon Web Services account. Required permissions: kms:ListKeyRotations (key policy) Related operations:
        EnableKeyRotation DeleteImportedKeyMaterial DisableKeyRotation GetKeyRotationStatus ImportKeyMaterial
        RotateKeyOnDemand Eventual consistency: The KMS API follows an eventual consistency model. For more information,
        see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListKeyRotations"),
            headers=[
                param[XAmzTargetListKeyRotationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_key_rotations_error_mapper,
            request_options=request_options,
        )


class AsyncKeyRotationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def disable_key_rotation(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableKeyRotationErrorBody]:
        """Disables automatic rotation of the key material of the specified symmetric encryption KMS key. Automatic key
        rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic rotation of asymmetric
        KMS keys, HMAC KMS keys, KMS keys with imported key material, or KMS keys in a custom key store. To enable or
        disable automatic rotation of a set of related multi-Region keys, set the property on the primary key. You can
        enable (EnableKeyRotation) and disable automatic rotation of the key material in customer managed KMS keys. Key
        material rotation of Amazon Web Services managed KMS keys is not configurable. KMS always rotates the key
        material for every year. Rotation of Amazon Web Services owned KMS keys varies. In May 2022, KMS changed the
        rotation schedule for Amazon Web Services managed keys from every three years to every year. For details, see
        EnableKeyRotation. The KMS key that you use for this operation must be in a compatible key state. For details,
        see Key states of KMS keys in the Key Management Service Developer Guide. Cross-account use: No. You cannot
        perform this operation on a KMS key in a different Amazon Web Services account. Required permissions:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableKeyRotation"),
            headers=[
                param[XAmzTargetAwsKeyManagementServiceKeyRotationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_key_rotation_error_mapper,
            request_options=request_options,
        )

    async def enable_key_rotation(
        self,
        x_amz_target: XAmzTargetEnableKeyRotationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableKeyRotationErrorBody]:
        """Enables automatic rotation of the key material of the specified symmetric encryption KMS key. By default,
        when you enable automatic rotation of a customer managed KMS key, KMS rotates the key material of the KMS key
        one year (approximately 365 days) from the enable date and every year thereafter. You can use the optional
        RotationPeriodInDays parameter to specify a custom rotation period when you enable key rotation, or you can use
        RotationPeriodInDays to modify the rotation period of a key that you previously enabled automatic key rotation
        on. You can monitor rotation of the key material for your KMS keys in CloudTrail and Amazon CloudWatch. To
        disable rotation of the key material in a customer managed KMS key, use the DisableKeyRotation operation. You
        can use the GetKeyRotationStatus operation to identify any in progress rotations. You can use the
        ListKeyRotations operation to view the details of completed rotations. Automatic key rotation is supported only
        on symmetric encryption KMS keys. You cannot enable automatic rotation of asymmetric KMS keys, HMAC KMS keys,
        KMS keys with imported key material, or KMS keys in a custom key store. To enable or disable automatic rotation
        of a

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableKeyRotation"),
            headers=[
                param[XAmzTargetEnableKeyRotationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_key_rotation_error_mapper,
            request_options=request_options,
        )

    async def list_key_rotations(
        self, x_amz_target: XAmzTargetListKeyRotationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListKeyRotationsErrorBody]:
        """Returns information about the key materials associated with the specified KMS key. You can use the optional
        IncludeKeyMaterial parameter to control which key materials are included in the response. You must specify the
        KMS key in all requests. You can refine the key rotations list by limiting the number of rotations returned. For
        detailed information about automatic and on-demand key rotations, see Rotate KMS keys in the Key Management
        Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a different
        Amazon Web Services account. Required permissions: kms:ListKeyRotations (key policy) Related operations:
        EnableKeyRotation DeleteImportedKeyMaterial DisableKeyRotation GetKeyRotationStatus ImportKeyMaterial
        RotateKeyOnDemand Eventual consistency: The KMS API follows an eventual consistency model. For more information,
        see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListKeyRotations"),
            headers=[
                param[XAmzTargetListKeyRotationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_key_rotations_error_mapper,
            request_options=request_options,
        )
