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
from ..errors.connect_custom_key_store_error import (
    ConnectCustomKeyStoreErrorBody,
    connect_custom_key_store_error_mapper,
)
from ..errors.create_custom_key_store_error import CreateCustomKeyStoreErrorBody, create_custom_key_store_error_mapper
from ..errors.delete_custom_key_store_error import DeleteCustomKeyStoreErrorBody, delete_custom_key_store_error_mapper
from ..errors.describe_custom_key_stores_error import (
    DescribeCustomKeyStoresErrorBody,
    describe_custom_key_stores_error_mapper,
)
from ..errors.disconnect_custom_key_store_error import (
    DisconnectCustomKeyStoreErrorBody,
    disconnect_custom_key_store_error_mapper,
)
from ..errors.update_custom_key_store_error import UpdateCustomKeyStoreErrorBody, update_custom_key_store_error_mapper
from ..models.enums.x_amz_target_aws_key_management_service_custom_key_store_api import (
    XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr,
)
from ..models.enums.x_amz_target_create_custom_key_store import XAmzTargetCreateCustomKeyStoreOrStr
from ..models.enums.x_amz_target_delete_custom_key_store import XAmzTargetDeleteCustomKeyStoreOrStr
from ..models.enums.x_amz_target_describe_custom_key_stores import XAmzTargetDescribeCustomKeyStoresOrStr
from ..models.enums.x_amz_target_disconnect_custom_key_store import XAmzTargetDisconnectCustomKeyStoreOrStr
from ..models.enums.x_amz_target_update_custom_key_store import XAmzTargetUpdateCustomKeyStoreOrStr
from ..server.server import Server


class CustomKeyStore:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomKeyStoreWithRawResponse(client, server, auth)

    def connect_custom_key_store(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Connects or reconnects a custom key store to its backing key store. For an CloudHSM key store,
        ConnectCustomKeyStore connects the key store to its associated CloudHSM cluster. For an external key store,
        ConnectCustomKeyStore connects the key store to the external key store proxy that communicates with your
        external key manager. The custom key store must be connected before you can create KMS keys in the key store or
        use the KMS keys it contains. You can disconnect and reconnect a custom key store at any time. The connection
        process for a custom key store can take an extended amount of time to complete. This operation starts the
        connection process, but it does not wait for it to complete. When it succeeds, this operation quickly returns an
        HTTP 200 response and a JSON object with no properties. However, this response does not indicate that the custom
        key store is connected. To get the connection state of the custom key store, use the DescribeCustomKeyStores
        operation. This operation is part of the custom key stores feature in KMS, which combines the convenience and
        extensive integration of KMS with the isolation and control of a key store that you own and manage. The
        ConnectCustomKe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmClusterInvalidConfigurationException; CloudHsmClusterNotActiveException;
                CustomKeyStoreInvalidStateException; CustomKeyStoreNotFoundException KMSInternalException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.connect_custom_key_store(x_amz_target, request_options=request_options))

    def create_custom_key_store(
        self, x_amz_target: XAmzTargetCreateCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a custom key store backed by a key store that you own and manage. When you use a KMS key in a custom
        key store for a cryptographic operation, the cryptographic operation is actually performed in your key store
        using your keys. KMS supports CloudHSM key stores backed by an CloudHSM cluster and external key stores backed
        by an external key store proxy and external key manager outside of Amazon Web Services. This operation is part
        of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with
        the isolation and control of a key store that you own and manage. Before you create the custom key store, the
        required elements must be in place and operational. We recommend that you use the test tools that KMS provides
        to verify the configuration your external key store proxy. For details about the required elements and
        verification tests, see Assemble the prerequisites (for CloudHSM key stores) or Assemble the prerequisites (for
        external key stores) in the Key Management Service Developer Guide. To create a custom key store, use the
        following parameters. To create an CloudHSM key store, specify the CustomKeyStoreName, CloudHsmClusterId, Ke

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmClusterInUseException; CloudHsmClusterInvalidConfigurationException;
                CloudHsmClusterNotActiveException; CloudHsmClusterNotFoundException; CustomKeyStoreNameInUseException;
                IncorrectTrustAnchorException; LimitExceededException;
                XksProxyIncorrectAuthenticationCredentialException; XksProxyInvalidConfigurationException;
                XksProxyInvalidResponseException; XksProxyUriEndpointInUseException; XksProxyUriInUseException;
                XksProxyUriUnreachableException; XksProxyVpcEndpointServiceInUseException;
                XksProxyVpcEndpointServiceInvalidConfigurationException; XksProxyVpcEndpointServiceNotFoundException
                KMSInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_custom_key_store(x_amz_target, request_options=request_options))

    def delete_custom_key_store(
        self, x_amz_target: XAmzTargetDeleteCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a custom key store. This operation does not affect any backing elements of the custom key store. It
        does not delete the CloudHSM cluster that is associated with an CloudHSM key store, or affect any users or keys
        in the cluster. For an external key store, it does not affect the external key store proxy, external key
        manager, or any external keys. This operation is part of the custom key stores feature in KMS, which combines
        the convenience and extensive integration of KMS with the isolation and control of a key store that you own and
        manage. The custom key store that you delete cannot contain any KMS keys. Before deleting the key store, verify
        that you will never need to use any of the KMS keys in the key store for any cryptographic operations. Then, use
        ScheduleKeyDeletion to delete the KMS keys from the key store. After the required waiting period expires and all
        KMS keys are deleted from the custom key store, use DisconnectCustomKeyStore to disconnect the key store from
        KMS. Then, you can delete the custom key store. For keys in an CloudHSM key store, the ScheduleKeyDeletion
        operation makes a best effort to delete the key material from the associated cluster. However, you

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CustomKeyStoreHasCMKsException; CustomKeyStoreInvalidStateException;
                CustomKeyStoreNotFoundException KMSInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_custom_key_store(x_amz_target, request_options=request_options))

    def describe_custom_key_stores(
        self,
        x_amz_target: XAmzTargetDescribeCustomKeyStoresOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about custom key stores in the account and Region. This operation is part of the custom key
        stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and
        control of a key store that you own and manage. By default, this operation returns information about all custom
        key stores in the account and Region. To get only information about a particular custom key store, use either
        the CustomKeyStoreName or CustomKeyStoreId parameter (but not both). To determine whether the custom key store
        is connected to its CloudHSM cluster or external key store proxy, use the ConnectionState element in the
        response. If an attempt to connect the custom key store failed, the ConnectionState value is FAILED and the
        ConnectionErrorCode element in the response indicates the cause of the failure. For help interpreting the
        ConnectionErrorCode, see CustomKeyStoresListEntry. Custom key stores have a DISCONNECTED connection state if the
        key store has never been connected or you used the DisconnectCustomKeyStore operation to disconnect it.
        Otherwise, the connection state is CONNECTED. If your custom key store connection state is CONNECTED but you are

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CustomKeyStoreNotFoundException; InvalidMarkerException KMSInternalException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_custom_key_stores(x_amz_target, request_options=request_options))

    def disconnect_custom_key_store(
        self,
        x_amz_target: XAmzTargetDisconnectCustomKeyStoreOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disconnects the custom key store from its backing key store. This operation disconnects an CloudHSM key store
        from its associated CloudHSM cluster or disconnects an external key store from the external key store proxy that
        communicates with your external key manager. This operation is part of the custom key stores feature in KMS,
        which combines the convenience and extensive integration of KMS with the isolation and control of a key store
        that you own and manage. While a custom key store is disconnected, you can manage the custom key store and its
        KMS keys, but you cannot create or use its KMS keys. You can reconnect the custom key store at any time. While a
        custom key store is disconnected, all attempts to create KMS keys in the custom key store or to use existing KMS
        keys in cryptographic operations will fail. This action can prevent users from storing and accessing sensitive
        data. When you disconnect a custom key store, its ConnectionState changes to Disconnected. To find the
        connection state of a custom key store, use the DescribeCustomKeyStores operation. To reconnect a custom key
        store, use the ConnectCustomKeyStore operation. If the operation succeeds, it returns a JSON objec

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CustomKeyStoreInvalidStateException; CustomKeyStoreNotFoundException KMSInternalException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disconnect_custom_key_store(x_amz_target, request_options=request_options)
        )

    def update_custom_key_store(
        self, x_amz_target: XAmzTargetUpdateCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Changes the properties of a custom key store. You can use this operation to change the properties of an
        CloudHSM key store or an external key store. Use the required CustomKeyStoreId parameter to identify the custom
        key store. Use the remaining optional parameters to change its properties. This operation does not return any
        property values. To verify the updated property values, use the DescribeCustomKeyStores operation. This
        operation is part of the custom key stores feature in KMS, which combines the convenience and extensive
        integration of KMS with the isolation and control of a key store that you own and manage. When updating the
        properties of an external key store, verify that the updated settings connect your key store, via the external
        key store proxy, to the same external key manager as the previous settings, or to a backup or snapshot of the
        external key manager with the same cryptographic keys. If the updated connection settings fail, you can fix them
        and retry, although an extended delay might disrupt Amazon Web Services services. However, if KMS permanently
        loses its access to cryptographic keys, ciphertext encrypted under those keys is unrecoverable. For external key
        s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmClusterInvalidConfigurationException; CloudHsmClusterNotActiveException;
                CloudHsmClusterNotFoundException; CloudHsmClusterNotRelatedException;
                CustomKeyStoreInvalidStateException; CustomKeyStoreNameInUseException; CustomKeyStoreNotFoundException;
                XksProxyIncorrectAuthenticationCredentialException; XksProxyInvalidConfigurationException;
                XksProxyInvalidResponseException; XksProxyUriEndpointInUseException; XksProxyUriInUseException;
                XksProxyUriUnreachableException; XksProxyVpcEndpointServiceInUseException;
                XksProxyVpcEndpointServiceInvalidConfigurationException; XksProxyVpcEndpointServiceNotFoundException
                KMSInternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_custom_key_store(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CustomKeyStoreWithRawResponse:
        return self._with_raw_response


class AsyncCustomKeyStore:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomKeyStoreWithRawResponse(client, server, auth)

    async def connect_custom_key_store(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Connects or reconnects a custom key store to its backing key store. For an CloudHSM key store,
        ConnectCustomKeyStore connects the key store to its associated CloudHSM cluster. For an external key store,
        ConnectCustomKeyStore connects the key store to the external key store proxy that communicates with your
        external key manager. The custom key store must be connected before you can create KMS keys in the key store or
        use the KMS keys it contains. You can disconnect and reconnect a custom key store at any time. The connection
        process for a custom key store can take an extended amount of time to complete. This operation starts the
        connection process, but it does not wait for it to complete. When it succeeds, this operation quickly returns an
        HTTP 200 response and a JSON object with no properties. However, this response does not indicate that the custom
        key store is connected. To get the connection state of the custom key store, use the DescribeCustomKeyStores
        operation. This operation is part of the custom key stores feature in KMS, which combines the convenience and
        extensive integration of KMS with the isolation and control of a key store that you own and manage. The
        ConnectCustomKe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmClusterInvalidConfigurationException; CloudHsmClusterNotActiveException;
                CustomKeyStoreInvalidStateException; CustomKeyStoreNotFoundException KMSInternalException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.connect_custom_key_store(x_amz_target, request_options=request_options)
        )

    async def create_custom_key_store(
        self,
        x_amz_target: XAmzTargetCreateCustomKeyStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a custom key store backed by a key store that you own and manage. When you use a KMS key in a custom
        key store for a cryptographic operation, the cryptographic operation is actually performed in your key store
        using your keys. KMS supports CloudHSM key stores backed by an CloudHSM cluster and external key stores backed
        by an external key store proxy and external key manager outside of Amazon Web Services. This operation is part
        of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with
        the isolation and control of a key store that you own and manage. Before you create the custom key store, the
        required elements must be in place and operational. We recommend that you use the test tools that KMS provides
        to verify the configuration your external key store proxy. For details about the required elements and
        verification tests, see Assemble the prerequisites (for CloudHSM key stores) or Assemble the prerequisites (for
        external key stores) in the Key Management Service Developer Guide. To create a custom key store, use the
        following parameters. To create an CloudHSM key store, specify the CustomKeyStoreName, CloudHsmClusterId, Ke

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmClusterInUseException; CloudHsmClusterInvalidConfigurationException;
                CloudHsmClusterNotActiveException; CloudHsmClusterNotFoundException; CustomKeyStoreNameInUseException;
                IncorrectTrustAnchorException; LimitExceededException;
                XksProxyIncorrectAuthenticationCredentialException; XksProxyInvalidConfigurationException;
                XksProxyInvalidResponseException; XksProxyUriEndpointInUseException; XksProxyUriInUseException;
                XksProxyUriUnreachableException; XksProxyVpcEndpointServiceInUseException;
                XksProxyVpcEndpointServiceInvalidConfigurationException; XksProxyVpcEndpointServiceNotFoundException
                KMSInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_custom_key_store(x_amz_target, request_options=request_options)
        )

    async def delete_custom_key_store(
        self,
        x_amz_target: XAmzTargetDeleteCustomKeyStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a custom key store. This operation does not affect any backing elements of the custom key store. It
        does not delete the CloudHSM cluster that is associated with an CloudHSM key store, or affect any users or keys
        in the cluster. For an external key store, it does not affect the external key store proxy, external key
        manager, or any external keys. This operation is part of the custom key stores feature in KMS, which combines
        the convenience and extensive integration of KMS with the isolation and control of a key store that you own and
        manage. The custom key store that you delete cannot contain any KMS keys. Before deleting the key store, verify
        that you will never need to use any of the KMS keys in the key store for any cryptographic operations. Then, use
        ScheduleKeyDeletion to delete the KMS keys from the key store. After the required waiting period expires and all
        KMS keys are deleted from the custom key store, use DisconnectCustomKeyStore to disconnect the key store from
        KMS. Then, you can delete the custom key store. For keys in an CloudHSM key store, the ScheduleKeyDeletion
        operation makes a best effort to delete the key material from the associated cluster. However, you

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CustomKeyStoreHasCMKsException; CustomKeyStoreInvalidStateException;
                CustomKeyStoreNotFoundException KMSInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_custom_key_store(x_amz_target, request_options=request_options)
        )

    async def describe_custom_key_stores(
        self,
        x_amz_target: XAmzTargetDescribeCustomKeyStoresOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about custom key stores in the account and Region. This operation is part of the custom key
        stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and
        control of a key store that you own and manage. By default, this operation returns information about all custom
        key stores in the account and Region. To get only information about a particular custom key store, use either
        the CustomKeyStoreName or CustomKeyStoreId parameter (but not both). To determine whether the custom key store
        is connected to its CloudHSM cluster or external key store proxy, use the ConnectionState element in the
        response. If an attempt to connect the custom key store failed, the ConnectionState value is FAILED and the
        ConnectionErrorCode element in the response indicates the cause of the failure. For help interpreting the
        ConnectionErrorCode, see CustomKeyStoresListEntry. Custom key stores have a DISCONNECTED connection state if the
        key store has never been connected or you used the DisconnectCustomKeyStore operation to disconnect it.
        Otherwise, the connection state is CONNECTED. If your custom key store connection state is CONNECTED but you are

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CustomKeyStoreNotFoundException; InvalidMarkerException KMSInternalException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_custom_key_stores(x_amz_target, request_options=request_options)
        )

    async def disconnect_custom_key_store(
        self,
        x_amz_target: XAmzTargetDisconnectCustomKeyStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disconnects the custom key store from its backing key store. This operation disconnects an CloudHSM key store
        from its associated CloudHSM cluster or disconnects an external key store from the external key store proxy that
        communicates with your external key manager. This operation is part of the custom key stores feature in KMS,
        which combines the convenience and extensive integration of KMS with the isolation and control of a key store
        that you own and manage. While a custom key store is disconnected, you can manage the custom key store and its
        KMS keys, but you cannot create or use its KMS keys. You can reconnect the custom key store at any time. While a
        custom key store is disconnected, all attempts to create KMS keys in the custom key store or to use existing KMS
        keys in cryptographic operations will fail. This action can prevent users from storing and accessing sensitive
        data. When you disconnect a custom key store, its ConnectionState changes to Disconnected. To find the
        connection state of a custom key store, use the DescribeCustomKeyStores operation. To reconnect a custom key
        store, use the ConnectCustomKeyStore operation. If the operation succeeds, it returns a JSON objec

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CustomKeyStoreInvalidStateException; CustomKeyStoreNotFoundException KMSInternalException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disconnect_custom_key_store(x_amz_target, request_options=request_options)
        )

    async def update_custom_key_store(
        self,
        x_amz_target: XAmzTargetUpdateCustomKeyStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the properties of a custom key store. You can use this operation to change the properties of an
        CloudHSM key store or an external key store. Use the required CustomKeyStoreId parameter to identify the custom
        key store. Use the remaining optional parameters to change its properties. This operation does not return any
        property values. To verify the updated property values, use the DescribeCustomKeyStores operation. This
        operation is part of the custom key stores feature in KMS, which combines the convenience and extensive
        integration of KMS with the isolation and control of a key store that you own and manage. When updating the
        properties of an external key store, verify that the updated settings connect your key store, via the external
        key store proxy, to the same external key manager as the previous settings, or to a backup or snapshot of the
        external key manager with the same cryptographic keys. If the updated connection settings fail, you can fix them
        and retry, although an extended delay might disrupt Amazon Web Services services. However, if KMS permanently
        loses its access to cryptographic keys, ciphertext encrypted under those keys is unrecoverable. For external key
        s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmClusterInvalidConfigurationException; CloudHsmClusterNotActiveException;
                CloudHsmClusterNotFoundException; CloudHsmClusterNotRelatedException;
                CustomKeyStoreInvalidStateException; CustomKeyStoreNameInUseException; CustomKeyStoreNotFoundException;
                XksProxyIncorrectAuthenticationCredentialException; XksProxyInvalidConfigurationException;
                XksProxyInvalidResponseException; XksProxyUriEndpointInUseException; XksProxyUriInUseException;
                XksProxyUriUnreachableException; XksProxyVpcEndpointServiceInUseException;
                XksProxyVpcEndpointServiceInvalidConfigurationException; XksProxyVpcEndpointServiceNotFoundException
                KMSInternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_custom_key_store(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCustomKeyStoreWithRawResponse:
        return self._with_raw_response


class CustomKeyStoreWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def connect_custom_key_store(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ConnectCustomKeyStoreErrorBody]:
        """Connects or reconnects a custom key store to its backing key store. For an CloudHSM key store,
        ConnectCustomKeyStore connects the key store to its associated CloudHSM cluster. For an external key store,
        ConnectCustomKeyStore connects the key store to the external key store proxy that communicates with your
        external key manager. The custom key store must be connected before you can create KMS keys in the key store or
        use the KMS keys it contains. You can disconnect and reconnect a custom key store at any time. The connection
        process for a custom key store can take an extended amount of time to complete. This operation starts the
        connection process, but it does not wait for it to complete. When it succeeds, this operation quickly returns an
        HTTP 200 response and a JSON object with no properties. However, this response does not indicate that the custom
        key store is connected. To get the connection state of the custom key store, use the DescribeCustomKeyStores
        operation. This operation is part of the custom key stores feature in KMS, which combines the convenience and
        extensive integration of KMS with the isolation and control of a key store that you own and manage. The
        ConnectCustomKe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ConnectCustomKeyStore"),
            headers=[
                param[XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=connect_custom_key_store_error_mapper,
            request_options=request_options,
        )

    def create_custom_key_store(
        self, x_amz_target: XAmzTargetCreateCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateCustomKeyStoreErrorBody]:
        """Creates a custom key store backed by a key store that you own and manage. When you use a KMS key in a custom
        key store for a cryptographic operation, the cryptographic operation is actually performed in your key store
        using your keys. KMS supports CloudHSM key stores backed by an CloudHSM cluster and external key stores backed
        by an external key store proxy and external key manager outside of Amazon Web Services. This operation is part
        of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with
        the isolation and control of a key store that you own and manage. Before you create the custom key store, the
        required elements must be in place and operational. We recommend that you use the test tools that KMS provides
        to verify the configuration your external key store proxy. For details about the required elements and
        verification tests, see Assemble the prerequisites (for CloudHSM key stores) or Assemble the prerequisites (for
        external key stores) in the Key Management Service Developer Guide. To create a custom key store, use the
        following parameters. To create an CloudHSM key store, specify the CustomKeyStoreName, CloudHsmClusterId, Ke

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCustomKeyStore"),
            headers=[
                param[XAmzTargetCreateCustomKeyStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_custom_key_store_error_mapper,
            request_options=request_options,
        )

    def delete_custom_key_store(
        self, x_amz_target: XAmzTargetDeleteCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCustomKeyStoreErrorBody]:
        """Deletes a custom key store. This operation does not affect any backing elements of the custom key store. It
        does not delete the CloudHSM cluster that is associated with an CloudHSM key store, or affect any users or keys
        in the cluster. For an external key store, it does not affect the external key store proxy, external key
        manager, or any external keys. This operation is part of the custom key stores feature in KMS, which combines
        the convenience and extensive integration of KMS with the isolation and control of a key store that you own and
        manage. The custom key store that you delete cannot contain any KMS keys. Before deleting the key store, verify
        that you will never need to use any of the KMS keys in the key store for any cryptographic operations. Then, use
        ScheduleKeyDeletion to delete the KMS keys from the key store. After the required waiting period expires and all
        KMS keys are deleted from the custom key store, use DisconnectCustomKeyStore to disconnect the key store from
        KMS. Then, you can delete the custom key store. For keys in an CloudHSM key store, the ScheduleKeyDeletion
        operation makes a best effort to delete the key material from the associated cluster. However, you

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCustomKeyStore"),
            headers=[
                param[XAmzTargetDeleteCustomKeyStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_custom_key_store_error_mapper,
            request_options=request_options,
        )

    def describe_custom_key_stores(
        self,
        x_amz_target: XAmzTargetDescribeCustomKeyStoresOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCustomKeyStoresErrorBody]:
        """Gets information about custom key stores in the account and Region. This operation is part of the custom key
        stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and
        control of a key store that you own and manage. By default, this operation returns information about all custom
        key stores in the account and Region. To get only information about a particular custom key store, use either
        the CustomKeyStoreName or CustomKeyStoreId parameter (but not both). To determine whether the custom key store
        is connected to its CloudHSM cluster or external key store proxy, use the ConnectionState element in the
        response. If an attempt to connect the custom key store failed, the ConnectionState value is FAILED and the
        ConnectionErrorCode element in the response indicates the cause of the failure. For help interpreting the
        ConnectionErrorCode, see CustomKeyStoresListEntry. Custom key stores have a DISCONNECTED connection state if the
        key store has never been connected or you used the DisconnectCustomKeyStore operation to disconnect it.
        Otherwise, the connection state is CONNECTED. If your custom key store connection state is CONNECTED but you are

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeCustomKeyStores"),
            headers=[
                param[XAmzTargetDescribeCustomKeyStoresOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_custom_key_stores_error_mapper,
            request_options=request_options,
        )

    def disconnect_custom_key_store(
        self,
        x_amz_target: XAmzTargetDisconnectCustomKeyStoreOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisconnectCustomKeyStoreErrorBody]:
        """Disconnects the custom key store from its backing key store. This operation disconnects an CloudHSM key store
        from its associated CloudHSM cluster or disconnects an external key store from the external key store proxy that
        communicates with your external key manager. This operation is part of the custom key stores feature in KMS,
        which combines the convenience and extensive integration of KMS with the isolation and control of a key store
        that you own and manage. While a custom key store is disconnected, you can manage the custom key store and its
        KMS keys, but you cannot create or use its KMS keys. You can reconnect the custom key store at any time. While a
        custom key store is disconnected, all attempts to create KMS keys in the custom key store or to use existing KMS
        keys in cryptographic operations will fail. This action can prevent users from storing and accessing sensitive
        data. When you disconnect a custom key store, its ConnectionState changes to Disconnected. To find the
        connection state of a custom key store, use the DescribeCustomKeyStores operation. To reconnect a custom key
        store, use the ConnectCustomKeyStore operation. If the operation succeeds, it returns a JSON objec

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisconnectCustomKeyStore"),
            headers=[
                param[XAmzTargetDisconnectCustomKeyStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disconnect_custom_key_store_error_mapper,
            request_options=request_options,
        )

    def update_custom_key_store(
        self, x_amz_target: XAmzTargetUpdateCustomKeyStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateCustomKeyStoreErrorBody]:
        """Changes the properties of a custom key store. You can use this operation to change the properties of an
        CloudHSM key store or an external key store. Use the required CustomKeyStoreId parameter to identify the custom
        key store. Use the remaining optional parameters to change its properties. This operation does not return any
        property values. To verify the updated property values, use the DescribeCustomKeyStores operation. This
        operation is part of the custom key stores feature in KMS, which combines the convenience and extensive
        integration of KMS with the isolation and control of a key store that you own and manage. When updating the
        properties of an external key store, verify that the updated settings connect your key store, via the external
        key store proxy, to the same external key manager as the previous settings, or to a backup or snapshot of the
        external key manager with the same cryptographic keys. If the updated connection settings fail, you can fix them
        and retry, although an extended delay might disrupt Amazon Web Services services. However, if KMS permanently
        loses its access to cryptographic keys, ciphertext encrypted under those keys is unrecoverable. For external key
        s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCustomKeyStore"),
            headers=[
                param[XAmzTargetUpdateCustomKeyStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_custom_key_store_error_mapper,
            request_options=request_options,
        )


class AsyncCustomKeyStoreWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def connect_custom_key_store(
        self,
        x_amz_target: XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ConnectCustomKeyStoreErrorBody]:
        """Connects or reconnects a custom key store to its backing key store. For an CloudHSM key store,
        ConnectCustomKeyStore connects the key store to its associated CloudHSM cluster. For an external key store,
        ConnectCustomKeyStore connects the key store to the external key store proxy that communicates with your
        external key manager. The custom key store must be connected before you can create KMS keys in the key store or
        use the KMS keys it contains. You can disconnect and reconnect a custom key store at any time. The connection
        process for a custom key store can take an extended amount of time to complete. This operation starts the
        connection process, but it does not wait for it to complete. When it succeeds, this operation quickly returns an
        HTTP 200 response and a JSON object with no properties. However, this response does not indicate that the custom
        key store is connected. To get the connection state of the custom key store, use the DescribeCustomKeyStores
        operation. This operation is part of the custom key stores feature in KMS, which combines the convenience and
        extensive integration of KMS with the isolation and control of a key store that you own and manage. The
        ConnectCustomKe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ConnectCustomKeyStore"),
            headers=[
                param[XAmzTargetAwsKeyManagementServiceCustomKeyStoreApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=connect_custom_key_store_error_mapper,
            request_options=request_options,
        )

    async def create_custom_key_store(
        self,
        x_amz_target: XAmzTargetCreateCustomKeyStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCustomKeyStoreErrorBody]:
        """Creates a custom key store backed by a key store that you own and manage. When you use a KMS key in a custom
        key store for a cryptographic operation, the cryptographic operation is actually performed in your key store
        using your keys. KMS supports CloudHSM key stores backed by an CloudHSM cluster and external key stores backed
        by an external key store proxy and external key manager outside of Amazon Web Services. This operation is part
        of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with
        the isolation and control of a key store that you own and manage. Before you create the custom key store, the
        required elements must be in place and operational. We recommend that you use the test tools that KMS provides
        to verify the configuration your external key store proxy. For details about the required elements and
        verification tests, see Assemble the prerequisites (for CloudHSM key stores) or Assemble the prerequisites (for
        external key stores) in the Key Management Service Developer Guide. To create a custom key store, use the
        following parameters. To create an CloudHSM key store, specify the CustomKeyStoreName, CloudHsmClusterId, Ke

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCustomKeyStore"),
            headers=[
                param[XAmzTargetCreateCustomKeyStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_custom_key_store_error_mapper,
            request_options=request_options,
        )

    async def delete_custom_key_store(
        self,
        x_amz_target: XAmzTargetDeleteCustomKeyStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCustomKeyStoreErrorBody]:
        """Deletes a custom key store. This operation does not affect any backing elements of the custom key store. It
        does not delete the CloudHSM cluster that is associated with an CloudHSM key store, or affect any users or keys
        in the cluster. For an external key store, it does not affect the external key store proxy, external key
        manager, or any external keys. This operation is part of the custom key stores feature in KMS, which combines
        the convenience and extensive integration of KMS with the isolation and control of a key store that you own and
        manage. The custom key store that you delete cannot contain any KMS keys. Before deleting the key store, verify
        that you will never need to use any of the KMS keys in the key store for any cryptographic operations. Then, use
        ScheduleKeyDeletion to delete the KMS keys from the key store. After the required waiting period expires and all
        KMS keys are deleted from the custom key store, use DisconnectCustomKeyStore to disconnect the key store from
        KMS. Then, you can delete the custom key store. For keys in an CloudHSM key store, the ScheduleKeyDeletion
        operation makes a best effort to delete the key material from the associated cluster. However, you

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCustomKeyStore"),
            headers=[
                param[XAmzTargetDeleteCustomKeyStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_custom_key_store_error_mapper,
            request_options=request_options,
        )

    async def describe_custom_key_stores(
        self,
        x_amz_target: XAmzTargetDescribeCustomKeyStoresOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCustomKeyStoresErrorBody]:
        """Gets information about custom key stores in the account and Region. This operation is part of the custom key
        stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and
        control of a key store that you own and manage. By default, this operation returns information about all custom
        key stores in the account and Region. To get only information about a particular custom key store, use either
        the CustomKeyStoreName or CustomKeyStoreId parameter (but not both). To determine whether the custom key store
        is connected to its CloudHSM cluster or external key store proxy, use the ConnectionState element in the
        response. If an attempt to connect the custom key store failed, the ConnectionState value is FAILED and the
        ConnectionErrorCode element in the response indicates the cause of the failure. For help interpreting the
        ConnectionErrorCode, see CustomKeyStoresListEntry. Custom key stores have a DISCONNECTED connection state if the
        key store has never been connected or you used the DisconnectCustomKeyStore operation to disconnect it.
        Otherwise, the connection state is CONNECTED. If your custom key store connection state is CONNECTED but you are

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeCustomKeyStores"),
            headers=[
                param[XAmzTargetDescribeCustomKeyStoresOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_custom_key_stores_error_mapper,
            request_options=request_options,
        )

    async def disconnect_custom_key_store(
        self,
        x_amz_target: XAmzTargetDisconnectCustomKeyStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisconnectCustomKeyStoreErrorBody]:
        """Disconnects the custom key store from its backing key store. This operation disconnects an CloudHSM key store
        from its associated CloudHSM cluster or disconnects an external key store from the external key store proxy that
        communicates with your external key manager. This operation is part of the custom key stores feature in KMS,
        which combines the convenience and extensive integration of KMS with the isolation and control of a key store
        that you own and manage. While a custom key store is disconnected, you can manage the custom key store and its
        KMS keys, but you cannot create or use its KMS keys. You can reconnect the custom key store at any time. While a
        custom key store is disconnected, all attempts to create KMS keys in the custom key store or to use existing KMS
        keys in cryptographic operations will fail. This action can prevent users from storing and accessing sensitive
        data. When you disconnect a custom key store, its ConnectionState changes to Disconnected. To find the
        connection state of a custom key store, use the DescribeCustomKeyStores operation. To reconnect a custom key
        store, use the ConnectCustomKeyStore operation. If the operation succeeds, it returns a JSON objec

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisconnectCustomKeyStore"),
            headers=[
                param[XAmzTargetDisconnectCustomKeyStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disconnect_custom_key_store_error_mapper,
            request_options=request_options,
        )

    async def update_custom_key_store(
        self,
        x_amz_target: XAmzTargetUpdateCustomKeyStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCustomKeyStoreErrorBody]:
        """Changes the properties of a custom key store. You can use this operation to change the properties of an
        CloudHSM key store or an external key store. Use the required CustomKeyStoreId parameter to identify the custom
        key store. Use the remaining optional parameters to change its properties. This operation does not return any
        property values. To verify the updated property values, use the DescribeCustomKeyStores operation. This
        operation is part of the custom key stores feature in KMS, which combines the convenience and extensive
        integration of KMS with the isolation and control of a key store that you own and manage. When updating the
        properties of an external key store, verify that the updated settings connect your key store, via the external
        key store proxy, to the same external key manager as the previous settings, or to a backup or snapshot of the
        external key manager with the same cryptographic keys. If the updated connection settings fail, you can fix them
        and retry, although an extended delay might disrupt Amazon Web Services services. However, if KMS permanently
        loses its access to cryptographic keys, ciphertext encrypted under those keys is unrecoverable. For external key
        s

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCustomKeyStore"),
            headers=[
                param[XAmzTargetUpdateCustomKeyStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_custom_key_store_error_mapper,
            request_options=request_options,
        )
