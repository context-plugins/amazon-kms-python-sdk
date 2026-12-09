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
from ..errors.create_grant_error import CreateGrantErrorBody, create_grant_error_mapper
from ..errors.list_grants_error import ListGrantsErrorBody, list_grants_error_mapper
from ..errors.retire_grant_error import RetireGrantErrorBody, retire_grant_error_mapper
from ..errors.revoke_grant_error import RevokeGrantErrorBody, revoke_grant_error_mapper
from ..models.enums.x_amz_target_aws_key_management_service_grant_api import (
    XAmzTargetAwsKeyManagementServiceGrantApiOrStr,
)
from ..models.enums.x_amz_target_list_grants import XAmzTargetListGrantsOrStr
from ..models.enums.x_amz_target_retire_grant import XAmzTargetRetireGrantOrStr
from ..models.enums.x_amz_target_revoke_grant import XAmzTargetRevokeGrantOrStr
from ..server.server import Server


class Grant:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GrantWithRawResponse(client, server, auth)

    def create_grant(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceGrantApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a grant to a KMS key. A grant is a policy instrument that allows Amazon Web Services principals to use
        KMS keys in cryptographic operations. It also can allow them to view a KMS key (DescribeKey) and create and
        manage grants. When authorizing access to a KMS key, grants are considered along with key policies and IAM
        policies. Grants are often used for temporary permissions because you can create one, use its permissions, and
        delete it without changing your key policies or IAM policies. You can create a grant for an Amazon Web Services
        principal (IAM user, IAM role, or Amazon Web Services account) by specifying the GranteePrincipal parameter. You
        can also create a grant for an Amazon Web Services service principal by specifying the GranteeServicePrincipal
        parameter. For detailed information about grants, including grant terminology, see Grants in KMS in the Key
        Management Service Developer Guide . For examples of creating grants in several programming languages, see Use
        CreateGrant with an Amazon Web Services SDK or CLI. The CreateGrant operation returns a GrantToken and a
        GrantId. When you create, retire, or revoke a grant, there might be a brief delay, usually less than five

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidArnException; InvalidGrantTokenException; LimitExceededException KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_grant(x_amz_target, request_options=request_options))

    def list_grants(
        self, x_amz_target: XAmzTargetListGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of all grants for the specified KMS key. You must specify the KMS key in all requests. You can
        filter the grant list by grant ID, grantee principal, or grantee service principal. For detailed information
        about grants, including grant terminology, see Grants in KMS in the Key Management Service Developer Guide . For
        examples of creating grants in several programming languages, see Use CreateGrant with an Amazon Web Services
        SDK or CLI. When a grant is created with the GranteePrincipal field, the ListGrants response usually contains
        the user or role designated as the grantee principal in the grant. However, if the grantee principal is an
        Amazon Web Services service, the GranteePrincipal field contains an Amazon Web Services service principal, which
        might correspond to several different grantee principals, such as an IAM user, IAM role, or Amazon Web Services
        account. When a grant is created with the GranteeServicePrincipal field, the ListGrants response always includes
        a GranteeServicePrincipal that indicates the grantee is actually an Amazon Web Services service principal.
        Cross-account use: Yes. To perform this operation on a KMS key in a different Amazon Web Services a

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; InvalidGrantIdException; InvalidMarkerException
                KMSInternalException KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_grants(x_amz_target, request_options=request_options))

    def retire_grant(
        self, x_amz_target: XAmzTargetRetireGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a grant. Typically, you retire a grant when you no longer need its permissions. To identify the grant
        to retire, use a grant token, or both the grant ID and a key identifier (key ID or key ARN) of the KMS key. The
        CreateGrant operation returns both values. This operation can be called by the retiring principal for a grant,
        by the grantee principal if the grant allows the RetireGrant operation, and by the Amazon Web Services account
        in which the grant is created. It can also be called by principals to whom permission for retiring a grant is
        delegated. For detailed information about grants, including grant terminology, see Grants in KMS in the Key
        Management Service Developer Guide . For examples of creating grants in several programming languages, see Use
        CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: Yes. You can retire a grant on a KMS key
        in a different Amazon Web Services account. Required permissions: Permission to retire a grant is determined
        primarily by the grant. For details, see Retiring and revoking grants in the Key Management Service Developer
        Guide. Related operations: CreateGrant ListGrants ListRetirableGrants RevokeGrant Eventual consi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DryRunOperationException InvalidArnException; InvalidGrantIdException;
                InvalidGrantTokenException KMSInternalException KMSInvalidStateException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.retire_grant(x_amz_target, request_options=request_options))

    def revoke_grant(
        self, x_amz_target: XAmzTargetRevokeGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified grant. You revoke a grant to terminate the permissions that the grant allows. For more
        information, see Retiring and revoking grants in the Key Management Service Developer Guide . When you create,
        retire, or revoke a grant, there might be a brief delay, usually less than five minutes, until the grant is
        available throughout KMS. This state is known as eventual consistency. For details, see Eventual consistency in
        the Key Management Service Developer Guide . For detailed information about grants, including grant terminology,
        see Grants in KMS in the Key Management Service Developer Guide . For examples of creating grants in several
        programming languages, see Use CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: Yes. To
        perform this operation on a KMS key in a different Amazon Web Services account, specify the key ARN in the value
        of the KeyId parameter. Required permissions: kms:RevokeGrant (key policy). Related operations: CreateGrant
        ListGrants ListRetirableGrants RetireGrant Eventual consistency: The KMS API follows an eventual consistency
        model. For more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DryRunOperationException InvalidArnException; InvalidGrantIdException
                KMSInternalException KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.revoke_grant(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> GrantWithRawResponse:
        return self._with_raw_response


class AsyncGrant:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGrantWithRawResponse(client, server, auth)

    async def create_grant(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceGrantApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a grant to a KMS key. A grant is a policy instrument that allows Amazon Web Services principals to use
        KMS keys in cryptographic operations. It also can allow them to view a KMS key (DescribeKey) and create and
        manage grants. When authorizing access to a KMS key, grants are considered along with key policies and IAM
        policies. Grants are often used for temporary permissions because you can create one, use its permissions, and
        delete it without changing your key policies or IAM policies. You can create a grant for an Amazon Web Services
        principal (IAM user, IAM role, or Amazon Web Services account) by specifying the GranteePrincipal parameter. You
        can also create a grant for an Amazon Web Services service principal by specifying the GranteeServicePrincipal
        parameter. For detailed information about grants, including grant terminology, see Grants in KMS in the Key
        Management Service Developer Guide . For examples of creating grants in several programming languages, see Use
        CreateGrant with an Amazon Web Services SDK or CLI. The CreateGrant operation returns a GrantToken and a
        GrantId. When you create, retire, or revoke a grant, there might be a brief delay, usually less than five

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DisabledException; KMSInvalidStateException DryRunOperationException
                InvalidArnException; InvalidGrantTokenException; LimitExceededException KMSInternalException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_grant(x_amz_target, request_options=request_options))

    async def list_grants(
        self, x_amz_target: XAmzTargetListGrantsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of all grants for the specified KMS key. You must specify the KMS key in all requests. You can
        filter the grant list by grant ID, grantee principal, or grantee service principal. For detailed information
        about grants, including grant terminology, see Grants in KMS in the Key Management Service Developer Guide . For
        examples of creating grants in several programming languages, see Use CreateGrant with an Amazon Web Services
        SDK or CLI. When a grant is created with the GranteePrincipal field, the ListGrants response usually contains
        the user or role designated as the grantee principal in the grant. However, if the grantee principal is an
        Amazon Web Services service, the GranteePrincipal field contains an Amazon Web Services service principal, which
        might correspond to several different grantee principals, such as an IAM user, IAM role, or Amazon Web Services
        account. When a grant is created with the GranteeServicePrincipal field, the ListGrants response always includes
        a GranteeServicePrincipal that indicates the grantee is actually an Amazon Web Services service principal.
        Cross-account use: Yes. To perform this operation on a KMS key in a different Amazon Web Services a

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; InvalidGrantIdException; InvalidMarkerException
                KMSInternalException KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_grants(x_amz_target, request_options=request_options))

    async def retire_grant(
        self, x_amz_target: XAmzTargetRetireGrantOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a grant. Typically, you retire a grant when you no longer need its permissions. To identify the grant
        to retire, use a grant token, or both the grant ID and a key identifier (key ID or key ARN) of the KMS key. The
        CreateGrant operation returns both values. This operation can be called by the retiring principal for a grant,
        by the grantee principal if the grant allows the RetireGrant operation, and by the Amazon Web Services account
        in which the grant is created. It can also be called by principals to whom permission for retiring a grant is
        delegated. For detailed information about grants, including grant terminology, see Grants in KMS in the Key
        Management Service Developer Guide . For examples of creating grants in several programming languages, see Use
        CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: Yes. You can retire a grant on a KMS key
        in a different Amazon Web Services account. Required permissions: Permission to retire a grant is determined
        primarily by the grant. For details, see Retiring and revoking grants in the Key Management Service Developer
        Guide. Related operations: CreateGrant ListGrants ListRetirableGrants RevokeGrant Eventual consi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DryRunOperationException InvalidArnException; InvalidGrantIdException;
                InvalidGrantTokenException KMSInternalException KMSInvalidStateException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.retire_grant(x_amz_target, request_options=request_options))

    async def revoke_grant(
        self, x_amz_target: XAmzTargetRevokeGrantOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified grant. You revoke a grant to terminate the permissions that the grant allows. For more
        information, see Retiring and revoking grants in the Key Management Service Developer Guide . When you create,
        retire, or revoke a grant, there might be a brief delay, usually less than five minutes, until the grant is
        available throughout KMS. This state is known as eventual consistency. For details, see Eventual consistency in
        the Key Management Service Developer Guide . For detailed information about grants, including grant terminology,
        see Grants in KMS in the Key Management Service Developer Guide . For examples of creating grants in several
        programming languages, see Use CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: Yes. To
        perform this operation on a KMS key in a different Amazon Web Services account, specify the key ARN in the value
        of the KeyId parameter. Required permissions: kms:RevokeGrant (key policy). Related operations: CreateGrant
        ListGrants ListRetirableGrants RetireGrant Eventual consistency: The KMS API follows an eventual consistency
        model. For more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException DryRunOperationException InvalidArnException; InvalidGrantIdException
                KMSInternalException KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.revoke_grant(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGrantWithRawResponse:
        return self._with_raw_response


class GrantWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_grant(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceGrantApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGrantErrorBody]:
        """Adds a grant to a KMS key. A grant is a policy instrument that allows Amazon Web Services principals to use
        KMS keys in cryptographic operations. It also can allow them to view a KMS key (DescribeKey) and create and
        manage grants. When authorizing access to a KMS key, grants are considered along with key policies and IAM
        policies. Grants are often used for temporary permissions because you can create one, use its permissions, and
        delete it without changing your key policies or IAM policies. You can create a grant for an Amazon Web Services
        principal (IAM user, IAM role, or Amazon Web Services account) by specifying the GranteePrincipal parameter. You
        can also create a grant for an Amazon Web Services service principal by specifying the GranteeServicePrincipal
        parameter. For detailed information about grants, including grant terminology, see Grants in KMS in the Key
        Management Service Developer Guide . For examples of creating grants in several programming languages, see Use
        CreateGrant with an Amazon Web Services SDK or CLI. The CreateGrant operation returns a GrantToken and a
        GrantId. When you create, retire, or revoke a grant, there might be a brief delay, usually less than five

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateGrant"),
            headers=[
                param[XAmzTargetAwsKeyManagementServiceGrantApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_grant_error_mapper,
            request_options=request_options,
        )

    def list_grants(
        self, x_amz_target: XAmzTargetListGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListGrantsErrorBody]:
        """Gets a list of all grants for the specified KMS key. You must specify the KMS key in all requests. You can
        filter the grant list by grant ID, grantee principal, or grantee service principal. For detailed information
        about grants, including grant terminology, see Grants in KMS in the Key Management Service Developer Guide . For
        examples of creating grants in several programming languages, see Use CreateGrant with an Amazon Web Services
        SDK or CLI. When a grant is created with the GranteePrincipal field, the ListGrants response usually contains
        the user or role designated as the grantee principal in the grant. However, if the grantee principal is an
        Amazon Web Services service, the GranteePrincipal field contains an Amazon Web Services service principal, which
        might correspond to several different grantee principals, such as an IAM user, IAM role, or Amazon Web Services
        account. When a grant is created with the GranteeServicePrincipal field, the ListGrants response always includes
        a GranteeServicePrincipal that indicates the grantee is actually an Amazon Web Services service principal.
        Cross-account use: Yes. To perform this operation on a KMS key in a different Amazon Web Services a

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGrants"),
            headers=[
                param[XAmzTargetListGrantsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_grants_error_mapper,
            request_options=request_options,
        )

    def retire_grant(
        self, x_amz_target: XAmzTargetRetireGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RetireGrantErrorBody]:
        """Deletes a grant. Typically, you retire a grant when you no longer need its permissions. To identify the grant
        to retire, use a grant token, or both the grant ID and a key identifier (key ID or key ARN) of the KMS key. The
        CreateGrant operation returns both values. This operation can be called by the retiring principal for a grant,
        by the grantee principal if the grant allows the RetireGrant operation, and by the Amazon Web Services account
        in which the grant is created. It can also be called by principals to whom permission for retiring a grant is
        delegated. For detailed information about grants, including grant terminology, see Grants in KMS in the Key
        Management Service Developer Guide . For examples of creating grants in several programming languages, see Use
        CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: Yes. You can retire a grant on a KMS key
        in a different Amazon Web Services account. Required permissions: Permission to retire a grant is determined
        primarily by the grant. For details, see Retiring and revoking grants in the Key Management Service Developer
        Guide. Related operations: CreateGrant ListGrants ListRetirableGrants RevokeGrant Eventual consi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RetireGrant"),
            headers=[
                param[XAmzTargetRetireGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=retire_grant_error_mapper,
            request_options=request_options,
        )

    def revoke_grant(
        self, x_amz_target: XAmzTargetRevokeGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RevokeGrantErrorBody]:
        """Deletes the specified grant. You revoke a grant to terminate the permissions that the grant allows. For more
        information, see Retiring and revoking grants in the Key Management Service Developer Guide . When you create,
        retire, or revoke a grant, there might be a brief delay, usually less than five minutes, until the grant is
        available throughout KMS. This state is known as eventual consistency. For details, see Eventual consistency in
        the Key Management Service Developer Guide . For detailed information about grants, including grant terminology,
        see Grants in KMS in the Key Management Service Developer Guide . For examples of creating grants in several
        programming languages, see Use CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: Yes. To
        perform this operation on a KMS key in a different Amazon Web Services account, specify the key ARN in the value
        of the KeyId parameter. Required permissions: kms:RevokeGrant (key policy). Related operations: CreateGrant
        ListGrants ListRetirableGrants RetireGrant Eventual consistency: The KMS API follows an eventual consistency
        model. For more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RevokeGrant"),
            headers=[
                param[XAmzTargetRevokeGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=revoke_grant_error_mapper,
            request_options=request_options,
        )


class AsyncGrantWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_grant(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceGrantApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGrantErrorBody]:
        """Adds a grant to a KMS key. A grant is a policy instrument that allows Amazon Web Services principals to use
        KMS keys in cryptographic operations. It also can allow them to view a KMS key (DescribeKey) and create and
        manage grants. When authorizing access to a KMS key, grants are considered along with key policies and IAM
        policies. Grants are often used for temporary permissions because you can create one, use its permissions, and
        delete it without changing your key policies or IAM policies. You can create a grant for an Amazon Web Services
        principal (IAM user, IAM role, or Amazon Web Services account) by specifying the GranteePrincipal parameter. You
        can also create a grant for an Amazon Web Services service principal by specifying the GranteeServicePrincipal
        parameter. For detailed information about grants, including grant terminology, see Grants in KMS in the Key
        Management Service Developer Guide . For examples of creating grants in several programming languages, see Use
        CreateGrant with an Amazon Web Services SDK or CLI. The CreateGrant operation returns a GrantToken and a
        GrantId. When you create, retire, or revoke a grant, there might be a brief delay, usually less than five

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateGrant"),
            headers=[
                param[XAmzTargetAwsKeyManagementServiceGrantApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_grant_error_mapper,
            request_options=request_options,
        )

    async def list_grants(
        self, x_amz_target: XAmzTargetListGrantsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListGrantsErrorBody]:
        """Gets a list of all grants for the specified KMS key. You must specify the KMS key in all requests. You can
        filter the grant list by grant ID, grantee principal, or grantee service principal. For detailed information
        about grants, including grant terminology, see Grants in KMS in the Key Management Service Developer Guide . For
        examples of creating grants in several programming languages, see Use CreateGrant with an Amazon Web Services
        SDK or CLI. When a grant is created with the GranteePrincipal field, the ListGrants response usually contains
        the user or role designated as the grantee principal in the grant. However, if the grantee principal is an
        Amazon Web Services service, the GranteePrincipal field contains an Amazon Web Services service principal, which
        might correspond to several different grantee principals, such as an IAM user, IAM role, or Amazon Web Services
        account. When a grant is created with the GranteeServicePrincipal field, the ListGrants response always includes
        a GranteeServicePrincipal that indicates the grantee is actually an Amazon Web Services service principal.
        Cross-account use: Yes. To perform this operation on a KMS key in a different Amazon Web Services a

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGrants"),
            headers=[
                param[XAmzTargetListGrantsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_grants_error_mapper,
            request_options=request_options,
        )

    async def retire_grant(
        self, x_amz_target: XAmzTargetRetireGrantOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RetireGrantErrorBody]:
        """Deletes a grant. Typically, you retire a grant when you no longer need its permissions. To identify the grant
        to retire, use a grant token, or both the grant ID and a key identifier (key ID or key ARN) of the KMS key. The
        CreateGrant operation returns both values. This operation can be called by the retiring principal for a grant,
        by the grantee principal if the grant allows the RetireGrant operation, and by the Amazon Web Services account
        in which the grant is created. It can also be called by principals to whom permission for retiring a grant is
        delegated. For detailed information about grants, including grant terminology, see Grants in KMS in the Key
        Management Service Developer Guide . For examples of creating grants in several programming languages, see Use
        CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: Yes. You can retire a grant on a KMS key
        in a different Amazon Web Services account. Required permissions: Permission to retire a grant is determined
        primarily by the grant. For details, see Retiring and revoking grants in the Key Management Service Developer
        Guide. Related operations: CreateGrant ListGrants ListRetirableGrants RevokeGrant Eventual consi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RetireGrant"),
            headers=[
                param[XAmzTargetRetireGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=retire_grant_error_mapper,
            request_options=request_options,
        )

    async def revoke_grant(
        self, x_amz_target: XAmzTargetRevokeGrantOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RevokeGrantErrorBody]:
        """Deletes the specified grant. You revoke a grant to terminate the permissions that the grant allows. For more
        information, see Retiring and revoking grants in the Key Management Service Developer Guide . When you create,
        retire, or revoke a grant, there might be a brief delay, usually less than five minutes, until the grant is
        available throughout KMS. This state is known as eventual consistency. For details, see Eventual consistency in
        the Key Management Service Developer Guide . For detailed information about grants, including grant terminology,
        see Grants in KMS in the Key Management Service Developer Guide . For examples of creating grants in several
        programming languages, see Use CreateGrant with an Amazon Web Services SDK or CLI. Cross-account use: Yes. To
        perform this operation on a KMS key in a different Amazon Web Services account, specify the key ARN in the value
        of the KeyId parameter. Required permissions: kms:RevokeGrant (key policy). Related operations: CreateGrant
        ListGrants ListRetirableGrants RetireGrant Eventual consistency: The KMS API follows an eventual consistency
        model. For more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RevokeGrant"),
            headers=[
                param[XAmzTargetRevokeGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=revoke_grant_error_mapper,
            request_options=request_options,
        )
