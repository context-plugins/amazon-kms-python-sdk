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
from ..errors.create_alias_error import CreateAliasErrorBody, create_alias_error_mapper
from ..errors.delete_alias_error import DeleteAliasErrorBody, delete_alias_error_mapper
from ..errors.update_alias_error import UpdateAliasErrorBody, update_alias_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_alias import XAmzTargetDeleteAliasOrStr
from ..models.enums.x_amz_target_update_alias import XAmzTargetUpdateAliasOrStr
from ..server.server import Server


class Alias:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AliasWithRawResponse(client, server, auth)

    def create_alias(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a friendly name for a KMS key. Adding, deleting, or updating an alias can allow or deny permission to
        the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide. You can use an alias
        to identify a KMS key in the KMS console, in the DescribeKey operation and in cryptographic operations, such as
        Encrypt and GenerateDataKey. You can also change the KMS key that's associated with the alias (UpdateAlias) or
        delete the alias (DeleteAlias) at any time. These operations don't affect the underlying KMS key. You can
        associate the alias with any customer managed key in the same Amazon Web Services Region. Each alias is
        associated with only one KMS key at a time, but a KMS key can have multiple aliases. A valid KMS key is
        required. You can't create an alias without a KMS key. The alias must be unique in the account and Region, but
        you can have aliases with the same name in different Regions. For detailed information about aliases, see
        Aliases in KMS in the Key Management Service Developer Guide. This operation does not return a response. To get
        the alias that you created, use the ListAliases operation. The KMS key that you use for this operation must be
        in

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsException; KMSInvalidStateException DependencyTimeoutException
                InvalidAliasNameException; LimitExceededException KMSInternalException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_alias(x_amz_target, request_options=request_options))

    def delete_alias(
        self, x_amz_target: XAmzTargetDeleteAliasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified alias. Adding, deleting, or updating an alias can allow or deny permission to the KMS
        key. For details, see ABAC for KMS in the Key Management Service Developer Guide. Because an alias is not a
        property of a KMS key, you can delete and change the aliases of a KMS key without affecting the KMS key. Also,
        aliases do not appear in the response from the DescribeKey operation. To get the aliases of all KMS keys, use
        the ListAliases operation. Each KMS key can have multiple aliases. To change the alias of a KMS key, use
        DeleteAlias to delete the current alias and CreateAlias to create a new alias. To associate an existing alias
        with a different KMS key, call UpdateAlias. Cross-account use: No. You cannot perform this operation on an alias
        in a different Amazon Web Services account. Required permissions kms:DeleteAlias on the alias (IAM policy).
        kms:DeleteAlias on the KMS key (key policy). For details, see Controlling access to aliases in the Key
        Management Service Developer Guide. Related operations: CreateAlias ListAliases UpdateAlias Eventual
        consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual
        consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException KMSInternalException KMSInvalidStateException NotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_alias(x_amz_target, request_options=request_options))

    def update_alias(
        self, x_amz_target: XAmzTargetUpdateAliasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Associates an existing KMS alias with a different KMS key. Each alias is associated with only one KMS key at
        a time, although a KMS key can have multiple aliases. The alias and the KMS key must be in the same Amazon Web
        Services account and Region. Adding, deleting, or updating an alias can allow or deny permission to the KMS key.
        For details, see ABAC for KMS in the Key Management Service Developer Guide. The current and new KMS key must be
        the same type (both symmetric or both asymmetric or both HMAC), and they must have the same key usage. This
        restriction prevents errors in code that uses aliases. If you must assign an alias to a different type of KMS
        key, use DeleteAlias to delete the old alias and CreateAlias to create a new alias. You cannot use UpdateAlias
        to change an alias name. To change an alias name, use DeleteAlias to delete the old alias and CreateAlias to
        create a new alias. Because an alias is not a property of a KMS key, you can create, update, and delete the
        aliases of a KMS key without affecting the KMS key. Also, aliases do not appear in the response from the
        DescribeKey operation. To get the aliases of all KMS keys in the account, use the ListAliases operation

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException KMSInternalException KMSInvalidStateException LimitExceededException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_alias(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AliasWithRawResponse:
        return self._with_raw_response


class AsyncAlias:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAliasWithRawResponse(client, server, auth)

    async def create_alias(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a friendly name for a KMS key. Adding, deleting, or updating an alias can allow or deny permission to
        the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide. You can use an alias
        to identify a KMS key in the KMS console, in the DescribeKey operation and in cryptographic operations, such as
        Encrypt and GenerateDataKey. You can also change the KMS key that's associated with the alias (UpdateAlias) or
        delete the alias (DeleteAlias) at any time. These operations don't affect the underlying KMS key. You can
        associate the alias with any customer managed key in the same Amazon Web Services Region. Each alias is
        associated with only one KMS key at a time, but a KMS key can have multiple aliases. A valid KMS key is
        required. You can't create an alias without a KMS key. The alias must be unique in the account and Region, but
        you can have aliases with the same name in different Regions. For detailed information about aliases, see
        Aliases in KMS in the Key Management Service Developer Guide. This operation does not return a response. To get
        the alias that you created, use the ListAliases operation. The KMS key that you use for this operation must be
        in

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyExistsException; KMSInvalidStateException DependencyTimeoutException
                InvalidAliasNameException; LimitExceededException KMSInternalException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_alias(x_amz_target, request_options=request_options))

    async def delete_alias(
        self, x_amz_target: XAmzTargetDeleteAliasOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified alias. Adding, deleting, or updating an alias can allow or deny permission to the KMS
        key. For details, see ABAC for KMS in the Key Management Service Developer Guide. Because an alias is not a
        property of a KMS key, you can delete and change the aliases of a KMS key without affecting the KMS key. Also,
        aliases do not appear in the response from the DescribeKey operation. To get the aliases of all KMS keys, use
        the ListAliases operation. Each KMS key can have multiple aliases. To change the alias of a KMS key, use
        DeleteAlias to delete the current alias and CreateAlias to create a new alias. To associate an existing alias
        with a different KMS key, call UpdateAlias. Cross-account use: No. You cannot perform this operation on an alias
        in a different Amazon Web Services account. Required permissions kms:DeleteAlias on the alias (IAM policy).
        kms:DeleteAlias on the KMS key (key policy). For details, see Controlling access to aliases in the Key
        Management Service Developer Guide. Related operations: CreateAlias ListAliases UpdateAlias Eventual
        consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual
        consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException KMSInternalException KMSInvalidStateException NotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_alias(x_amz_target, request_options=request_options))

    async def update_alias(
        self, x_amz_target: XAmzTargetUpdateAliasOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Associates an existing KMS alias with a different KMS key. Each alias is associated with only one KMS key at
        a time, although a KMS key can have multiple aliases. The alias and the KMS key must be in the same Amazon Web
        Services account and Region. Adding, deleting, or updating an alias can allow or deny permission to the KMS key.
        For details, see ABAC for KMS in the Key Management Service Developer Guide. The current and new KMS key must be
        the same type (both symmetric or both asymmetric or both HMAC), and they must have the same key usage. This
        restriction prevents errors in code that uses aliases. If you must assign an alias to a different type of KMS
        key, use DeleteAlias to delete the old alias and CreateAlias to create a new alias. You cannot use UpdateAlias
        to change an alias name. To change an alias name, use DeleteAlias to delete the old alias and CreateAlias to
        create a new alias. Because an alias is not a property of a KMS key, you can create, update, and delete the
        aliases of a KMS key without affecting the KMS key. Also, aliases do not appear in the response from the
        DescribeKey operation. To get the aliases of all KMS keys in the account, use the ListAliases operation

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException KMSInternalException KMSInvalidStateException LimitExceededException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_alias(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAliasWithRawResponse:
        return self._with_raw_response


class AliasWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_alias(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAliasErrorBody]:
        """Creates a friendly name for a KMS key. Adding, deleting, or updating an alias can allow or deny permission to
        the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide. You can use an alias
        to identify a KMS key in the KMS console, in the DescribeKey operation and in cryptographic operations, such as
        Encrypt and GenerateDataKey. You can also change the KMS key that's associated with the alias (UpdateAlias) or
        delete the alias (DeleteAlias) at any time. These operations don't affect the underlying KMS key. You can
        associate the alias with any customer managed key in the same Amazon Web Services Region. Each alias is
        associated with only one KMS key at a time, but a KMS key can have multiple aliases. A valid KMS key is
        required. You can't create an alias without a KMS key. The alias must be unique in the account and Region, but
        you can have aliases with the same name in different Regions. For detailed information about aliases, see
        Aliases in KMS in the Key Management Service Developer Guide. This operation does not return a response. To get
        the alias that you created, use the ListAliases operation. The KMS key that you use for this operation must be
        in

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAlias"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_alias_error_mapper,
            request_options=request_options,
        )

    def delete_alias(
        self, x_amz_target: XAmzTargetDeleteAliasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAliasErrorBody]:
        """Deletes the specified alias. Adding, deleting, or updating an alias can allow or deny permission to the KMS
        key. For details, see ABAC for KMS in the Key Management Service Developer Guide. Because an alias is not a
        property of a KMS key, you can delete and change the aliases of a KMS key without affecting the KMS key. Also,
        aliases do not appear in the response from the DescribeKey operation. To get the aliases of all KMS keys, use
        the ListAliases operation. Each KMS key can have multiple aliases. To change the alias of a KMS key, use
        DeleteAlias to delete the current alias and CreateAlias to create a new alias. To associate an existing alias
        with a different KMS key, call UpdateAlias. Cross-account use: No. You cannot perform this operation on an alias
        in a different Amazon Web Services account. Required permissions kms:DeleteAlias on the alias (IAM policy).
        kms:DeleteAlias on the KMS key (key policy). For details, see Controlling access to aliases in the Key
        Management Service Developer Guide. Related operations: CreateAlias ListAliases UpdateAlias Eventual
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
            url_template=self._server.default("/#DeleteAlias"),
            headers=[
                param[XAmzTargetDeleteAliasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_alias_error_mapper,
            request_options=request_options,
        )

    def update_alias(
        self, x_amz_target: XAmzTargetUpdateAliasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateAliasErrorBody]:
        """Associates an existing KMS alias with a different KMS key. Each alias is associated with only one KMS key at
        a time, although a KMS key can have multiple aliases. The alias and the KMS key must be in the same Amazon Web
        Services account and Region. Adding, deleting, or updating an alias can allow or deny permission to the KMS key.
        For details, see ABAC for KMS in the Key Management Service Developer Guide. The current and new KMS key must be
        the same type (both symmetric or both asymmetric or both HMAC), and they must have the same key usage. This
        restriction prevents errors in code that uses aliases. If you must assign an alias to a different type of KMS
        key, use DeleteAlias to delete the old alias and CreateAlias to create a new alias. You cannot use UpdateAlias
        to change an alias name. To change an alias name, use DeleteAlias to delete the old alias and CreateAlias to
        create a new alias. Because an alias is not a property of a KMS key, you can create, update, and delete the
        aliases of a KMS key without affecting the KMS key. Also, aliases do not appear in the response from the
        DescribeKey operation. To get the aliases of all KMS keys in the account, use the ListAliases operation

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAlias"),
            headers=[
                param[XAmzTargetUpdateAliasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_alias_error_mapper,
            request_options=request_options,
        )


class AsyncAliasWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_alias(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAliasErrorBody]:
        """Creates a friendly name for a KMS key. Adding, deleting, or updating an alias can allow or deny permission to
        the KMS key. For details, see ABAC for KMS in the Key Management Service Developer Guide. You can use an alias
        to identify a KMS key in the KMS console, in the DescribeKey operation and in cryptographic operations, such as
        Encrypt and GenerateDataKey. You can also change the KMS key that's associated with the alias (UpdateAlias) or
        delete the alias (DeleteAlias) at any time. These operations don't affect the underlying KMS key. You can
        associate the alias with any customer managed key in the same Amazon Web Services Region. Each alias is
        associated with only one KMS key at a time, but a KMS key can have multiple aliases. A valid KMS key is
        required. You can't create an alias without a KMS key. The alias must be unique in the account and Region, but
        you can have aliases with the same name in different Regions. For detailed information about aliases, see
        Aliases in KMS in the Key Management Service Developer Guide. This operation does not return a response. To get
        the alias that you created, use the ListAliases operation. The KMS key that you use for this operation must be
        in

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAlias"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_alias_error_mapper,
            request_options=request_options,
        )

    async def delete_alias(
        self, x_amz_target: XAmzTargetDeleteAliasOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAliasErrorBody]:
        """Deletes the specified alias. Adding, deleting, or updating an alias can allow or deny permission to the KMS
        key. For details, see ABAC for KMS in the Key Management Service Developer Guide. Because an alias is not a
        property of a KMS key, you can delete and change the aliases of a KMS key without affecting the KMS key. Also,
        aliases do not appear in the response from the DescribeKey operation. To get the aliases of all KMS keys, use
        the ListAliases operation. Each KMS key can have multiple aliases. To change the alias of a KMS key, use
        DeleteAlias to delete the current alias and CreateAlias to create a new alias. To associate an existing alias
        with a different KMS key, call UpdateAlias. Cross-account use: No. You cannot perform this operation on an alias
        in a different Amazon Web Services account. Required permissions kms:DeleteAlias on the alias (IAM policy).
        kms:DeleteAlias on the KMS key (key policy). For details, see Controlling access to aliases in the Key
        Management Service Developer Guide. Related operations: CreateAlias ListAliases UpdateAlias Eventual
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
            url_template=self._server.default("/#DeleteAlias"),
            headers=[
                param[XAmzTargetDeleteAliasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_alias_error_mapper,
            request_options=request_options,
        )

    async def update_alias(
        self, x_amz_target: XAmzTargetUpdateAliasOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateAliasErrorBody]:
        """Associates an existing KMS alias with a different KMS key. Each alias is associated with only one KMS key at
        a time, although a KMS key can have multiple aliases. The alias and the KMS key must be in the same Amazon Web
        Services account and Region. Adding, deleting, or updating an alias can allow or deny permission to the KMS key.
        For details, see ABAC for KMS in the Key Management Service Developer Guide. The current and new KMS key must be
        the same type (both symmetric or both asymmetric or both HMAC), and they must have the same key usage. This
        restriction prevents errors in code that uses aliases. If you must assign an alias to a different type of KMS
        key, use DeleteAlias to delete the old alias and CreateAlias to create a new alias. You cannot use UpdateAlias
        to change an alias name. To change an alias name, use DeleteAlias to delete the old alias and CreateAlias to
        create a new alias. Because an alias is not a property of a KMS key, you can create, update, and delete the
        aliases of a KMS key without affecting the KMS key. Also, aliases do not appear in the response from the
        DescribeKey operation. To get the aliases of all KMS keys in the account, use the ListAliases operation

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAlias"),
            headers=[
                param[XAmzTargetUpdateAliasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_alias_error_mapper,
            request_options=request_options,
        )
