from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.xks_proxy_connectivity_update_custom_key_store_request import (
    XksProxyConnectivityUpdateCustomKeyStoreRequestOrStr,
)
from .xks_proxy_authentication_credential_type import (
    XksProxyAuthenticationCredentialType,
    XksProxyAuthenticationCredentialTypeDict,
)


class UpdateCustomKeyStoreRequest(SdkBaseModel):
    custom_key_store_id: str = Field(alias="CustomKeyStoreId")
    """Identifies the custom key store that you want to update. Enter the ID of the custom key store. To find the ID of
    a custom key store, use the DescribeCustomKeyStores operation."""

    new_custom_key_store_name: Optional[str] = Field(default=UNSET, alias="NewCustomKeyStoreName")
    """Changes the friendly name of the custom key store to the value that you specify. The custom key store name must
    be unique in the Amazon Web Services account. Do not include confidential or sensitive information in this field.
    This field may be displayed in plaintext in CloudTrail logs and other output. To change this value, the custom key
    store can be connected or disconnected."""

    key_store_password: Optional[str] = Field(default=UNSET, alias="KeyStorePassword")
    """Enter the current password of the kmsuser crypto user (CU) in the CloudHSM cluster that is associated with the
    custom key store. This parameter is valid only for custom key stores with a CustomKeyStoreType of AWS_CLOUDHSM. This
    parameter tells KMS the current password of the kmsuser crypto user (CU). It does not set or change the password of
    any users in the CloudHSM cluster. To change this value, the CloudHSM key store must be disconnected."""

    cloud_hsm_cluster_id: Optional[str] = Field(default=UNSET, alias="CloudHsmClusterId")
    """Associates the custom key store with a related CloudHSM cluster. This parameter is valid only for custom key
    stores with a CustomKeyStoreType of AWS_CLOUDHSM. Enter the cluster ID of the cluster that you used to create the
    custom key store or a cluster that shares a backup history and has the same cluster certificate as the original
    cluster. You cannot use this parameter to associate a custom key store with an unrelated cluster. In addition, the
    replacement cluster must fulfill the requirements for a cluster associated with a custom key store. To view the
    cluster certificate of a cluster, use"""

    xks_proxy_uri_endpoint: Optional[str] = Field(default=UNSET, alias="XksProxyUriEndpoint")
    """Changes the URI endpoint that KMS uses to connect to your external key store proxy (XKS proxy). This parameter is
    valid only for custom key stores with a CustomKeyStoreType of EXTERNAL_KEY_STORE. For external key stores with an
    XksProxyConnectivity value of PUBLIC_ENDPOINT, the protocol must be HTTPS. For external key stores with an
    XksProxyConnectivity value of VPC_ENDPOINT_SERVICE, specify https:// followed by the private DNS name associated
    with the VPC endpoint service. Each external key store must use a different private DNS name. The combined
    XksProxyUriEndpoint and XksProxyUriPath value"""

    xks_proxy_uri_path: Optional[str] = Field(default=UNSET, alias="XksProxyUriPath")
    """Changes the base path to the proxy APIs for this external key store. To find this value, see the documentation
    for your external key manager and external key store proxy (XKS proxy). This parameter is valid only for custom key
    stores with a CustomKeyStoreType of EXTERNAL_KEY_STORE. The value must start with / and must end with /kms/xks/v1,
    where v1 represents the version of the KMS external key store proxy API. You can include an optional prefix between
    the required elements such as /example/kms/xks/v1. The combined XksProxyUriEndpoint and XksProxyUriPath values must
    be unique in the Amazon We"""

    xks_proxy_vpc_endpoint_service_name: Optional[str] = Field(default=UNSET, alias="XksProxyVpcEndpointServiceName")
    """Changes the name that KMS uses to identify the Amazon VPC endpoint service for your external key store proxy (XKS
    proxy). This parameter is valid when the CustomKeyStoreType is EXTERNAL_KEY_STORE and the XksProxyConnectivity is
    VPC_ENDPOINT_SERVICE. To change this value, the external key store must be disconnected."""

    xks_proxy_vpc_endpoint_service_owner: Optional[str] = Field(default=UNSET, alias="XksProxyVpcEndpointServiceOwner")
    """Changes the Amazon Web Services account ID that KMS uses to identify the Amazon VPC endpoint service for your
    external key store proxy (XKS proxy). This parameter is optional. If not specified, the current Amazon Web Services
    account ID for the VPC endpoint service will not be updated. To change this value, the external key store must be
    disconnected."""

    xks_proxy_authentication_credential: Optional[XksProxyAuthenticationCredentialType] = Field(
        default=UNSET, alias="XksProxyAuthenticationCredential"
    )
    xks_proxy_connectivity: Optional[XksProxyConnectivityUpdateCustomKeyStoreRequestOrStr] = Field(
        default=UNSET, alias="XksProxyConnectivity"
    )
    """Changes the connectivity setting for the external key store. To indicate that the external key store proxy uses a
    Amazon VPC endpoint service to communicate with KMS, specify VPC_ENDPOINT_SERVICE. Otherwise, specify
    PUBLIC_ENDPOINT. If you change the XksProxyConnectivity to VPC_ENDPOINT_SERVICE, you must also change the
    XksProxyUriEndpoint and add an XksProxyVpcEndpointServiceName value. If you change the XksProxyConnectivity to
    PUBLIC_ENDPOINT, you must also change the XksProxyUriEndpoint and specify a null or empty string for the
    XksProxyVpcEndpointServiceName value. To change this value, th"""


class UpdateCustomKeyStoreRequestDict(TypedDict):
    custom_key_store_id: str
    new_custom_key_store_name: NotRequired[str]
    key_store_password: NotRequired[str]
    cloud_hsm_cluster_id: NotRequired[str]
    xks_proxy_uri_endpoint: NotRequired[str]
    xks_proxy_uri_path: NotRequired[str]
    xks_proxy_vpc_endpoint_service_name: NotRequired[str]
    xks_proxy_vpc_endpoint_service_owner: NotRequired[str]
    xks_proxy_authentication_credential: NotRequired[XksProxyAuthenticationCredentialTypeDict]
    xks_proxy_connectivity: NotRequired[XksProxyConnectivityUpdateCustomKeyStoreRequestOrStr]
