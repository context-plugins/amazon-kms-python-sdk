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
from ..errors.get_key_policy_error import GetKeyPolicyErrorBody, get_key_policy_error_mapper
from ..errors.list_key_policies_error import ListKeyPoliciesErrorBody, list_key_policies_error_mapper
from ..errors.put_key_policy_error import PutKeyPolicyErrorBody, put_key_policy_error_mapper
from ..models.enums.x_amz_target_aws_key_management_service_key_policy_api import (
    XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr,
)
from ..models.enums.x_amz_target_list_key_policies import XAmzTargetListKeyPoliciesOrStr
from ..models.enums.x_amz_target_put_key_policy import XAmzTargetPutKeyPolicyOrStr
from ..server.server import Server


class KeyPolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = KeyPolicyWithRawResponse(client, server, auth)

    def get_key_policy(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a key policy attached to the specified KMS key. Cross-account use: No. You cannot perform this operation
        on a KMS key in a different Amazon Web Services account. Required permissions: kms:GetKeyPolicy (key policy)
        Related operations: PutKeyPolicy Eventual consistency: The KMS API follows an eventual consistency model. For
        more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_key_policy(x_amz_target, request_options=request_options))

    def list_key_policies(
        self, x_amz_target: XAmzTargetListKeyPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets the names of the key policies that are attached to a KMS key. This operation is designed to get policy
        names that you can use in a GetKeyPolicy operation. However, the only valid policy name is default.
        Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services
        account. Required permissions: kms:ListKeyPolicies (key policy) Related operations: GetKeyPolicy PutKeyPolicy
        Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual
        consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_key_policies(x_amz_target, request_options=request_options))

    def put_key_policy(
        self, x_amz_target: XAmzTargetPutKeyPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Attaches a key policy to the specified KMS key. For more information about key policies, see Key Policies in
        the Key Management Service Developer Guide. For help writing and formatting a JSON policy document, see the IAM
        JSON Policy Reference in the Identity and Access Management User Guide . For examples of adding a key policy in
        multiple programming languages, see Use PutKeyPolicy with an Amazon Web Services SDK or CLI in the Key
        Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a
        different Amazon Web Services account. Required permissions: kms:PutKeyPolicy (key policy) Related operations:
        GetKeyPolicy Eventual consistency: The KMS API follows an eventual consistency model. For more information, see
        KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; LimitExceededException;
                MalformedPolicyDocumentException; UnsupportedOperationException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_key_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> KeyPolicyWithRawResponse:
        return self._with_raw_response


class AsyncKeyPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncKeyPolicyWithRawResponse(client, server, auth)

    async def get_key_policy(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a key policy attached to the specified KMS key. Cross-account use: No. You cannot perform this operation
        on a KMS key in a different Amazon Web Services account. Required permissions: kms:GetKeyPolicy (key policy)
        Related operations: PutKeyPolicy Eventual consistency: The KMS API follows an eventual consistency model. For
        more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_key_policy(x_amz_target, request_options=request_options))

    async def list_key_policies(
        self, x_amz_target: XAmzTargetListKeyPoliciesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets the names of the key policies that are attached to a KMS key. This operation is designed to get policy
        names that you can use in a GetKeyPolicy operation. However, the only valid policy name is default.
        Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services
        account. Required permissions: kms:ListKeyPolicies (key policy) Related operations: GetKeyPolicy PutKeyPolicy
        Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual
        consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException KMSInternalException KMSInvalidStateException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_key_policies(x_amz_target, request_options=request_options))

    async def put_key_policy(
        self, x_amz_target: XAmzTargetPutKeyPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Attaches a key policy to the specified KMS key. For more information about key policies, see Key Policies in
        the Key Management Service Developer Guide. For help writing and formatting a JSON policy document, see the IAM
        JSON Policy Reference in the Identity and Access Management User Guide . For examples of adding a key policy in
        multiple programming languages, see Use PutKeyPolicy with an Amazon Web Services SDK or CLI in the Key
        Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a
        different Amazon Web Services account. Required permissions: kms:PutKeyPolicy (key policy) Related operations:
        GetKeyPolicy Eventual consistency: The KMS API follows an eventual consistency model. For more information, see
        KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DependencyTimeoutException InvalidArnException; LimitExceededException;
                MalformedPolicyDocumentException; UnsupportedOperationException KMSInternalException
                KMSInvalidStateException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_key_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncKeyPolicyWithRawResponse:
        return self._with_raw_response


class KeyPolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_key_policy(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetKeyPolicyErrorBody]:
        """Gets a key policy attached to the specified KMS key. Cross-account use: No. You cannot perform this operation
        on a KMS key in a different Amazon Web Services account. Required permissions: kms:GetKeyPolicy (key policy)
        Related operations: PutKeyPolicy Eventual consistency: The KMS API follows an eventual consistency model. For
        more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKeyPolicy"),
            headers=[
                param[XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_key_policy_error_mapper,
            request_options=request_options,
        )

    def list_key_policies(
        self, x_amz_target: XAmzTargetListKeyPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListKeyPoliciesErrorBody]:
        """Gets the names of the key policies that are attached to a KMS key. This operation is designed to get policy
        names that you can use in a GetKeyPolicy operation. However, the only valid policy name is default.
        Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services
        account. Required permissions: kms:ListKeyPolicies (key policy) Related operations: GetKeyPolicy PutKeyPolicy
        Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual
        consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListKeyPolicies"),
            headers=[
                param[XAmzTargetListKeyPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_key_policies_error_mapper,
            request_options=request_options,
        )

    def put_key_policy(
        self, x_amz_target: XAmzTargetPutKeyPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutKeyPolicyErrorBody]:
        """Attaches a key policy to the specified KMS key. For more information about key policies, see Key Policies in
        the Key Management Service Developer Guide. For help writing and formatting a JSON policy document, see the IAM
        JSON Policy Reference in the Identity and Access Management User Guide . For examples of adding a key policy in
        multiple programming languages, see Use PutKeyPolicy with an Amazon Web Services SDK or CLI in the Key
        Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a
        different Amazon Web Services account. Required permissions: kms:PutKeyPolicy (key policy) Related operations:
        GetKeyPolicy Eventual consistency: The KMS API follows an eventual consistency model. For more information, see
        KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutKeyPolicy"),
            headers=[
                param[XAmzTargetPutKeyPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_key_policy_error_mapper,
            request_options=request_options,
        )


class AsyncKeyPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_key_policy(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetKeyPolicyErrorBody]:
        """Gets a key policy attached to the specified KMS key. Cross-account use: No. You cannot perform this operation
        on a KMS key in a different Amazon Web Services account. Required permissions: kms:GetKeyPolicy (key policy)
        Related operations: PutKeyPolicy Eventual consistency: The KMS API follows an eventual consistency model. For
        more information, see KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKeyPolicy"),
            headers=[
                param[XAmzTargetAwsKeyManagementServiceKeyPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_key_policy_error_mapper,
            request_options=request_options,
        )

    async def list_key_policies(
        self, x_amz_target: XAmzTargetListKeyPoliciesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListKeyPoliciesErrorBody]:
        """Gets the names of the key policies that are attached to a KMS key. This operation is designed to get policy
        names that you can use in a GetKeyPolicy operation. However, the only valid policy name is default.
        Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services
        account. Required permissions: kms:ListKeyPolicies (key policy) Related operations: GetKeyPolicy PutKeyPolicy
        Eventual consistency: The KMS API follows an eventual consistency model. For more information, see KMS eventual
        consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListKeyPolicies"),
            headers=[
                param[XAmzTargetListKeyPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_key_policies_error_mapper,
            request_options=request_options,
        )

    async def put_key_policy(
        self, x_amz_target: XAmzTargetPutKeyPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutKeyPolicyErrorBody]:
        """Attaches a key policy to the specified KMS key. For more information about key policies, see Key Policies in
        the Key Management Service Developer Guide. For help writing and formatting a JSON policy document, see the IAM
        JSON Policy Reference in the Identity and Access Management User Guide . For examples of adding a key policy in
        multiple programming languages, see Use PutKeyPolicy with an Amazon Web Services SDK or CLI in the Key
        Management Service Developer Guide. Cross-account use: No. You cannot perform this operation on a KMS key in a
        different Amazon Web Services account. Required permissions: kms:PutKeyPolicy (key policy) Related operations:
        GetKeyPolicy Eventual consistency: The KMS API follows an eventual consistency model. For more information, see
        KMS eventual consistency.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutKeyPolicy"),
            headers=[
                param[XAmzTargetPutKeyPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_key_policy_error_mapper,
            request_options=request_options,
        )
