from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.connection_error_code import ConnectionErrorCodeOrStr
from .enums.connection_state import ConnectionStateOrStr
from .enums.custom_key_store_type_custom_key_stores_list_entry import CustomKeyStoreTypeCustomKeyStoresListEntryOrStr
from .xks_proxy_configuration_type import XksProxyConfigurationType, XksProxyConfigurationTypeDict


class CustomKeyStoresListEntry(SdkBaseModel):
    custom_key_store_id: Optional[str] = Field(default=UNSET, alias="CustomKeyStoreId")
    """A unique identifier for the custom key store."""

    custom_key_store_name: Optional[str] = Field(default=UNSET, alias="CustomKeyStoreName")
    """The user-specified friendly name for the custom key store."""

    cloud_hsm_cluster_id: Optional[str] = Field(default=UNSET, alias="CloudHsmClusterId")
    """A unique identifier for the CloudHSM cluster that is associated with an CloudHSM key store. This field appears
    only when the CustomKeyStoreType is AWS_CLOUDHSM."""

    trust_anchor_certificate: Optional[str] = Field(default=UNSET, alias="TrustAnchorCertificate")
    """The trust anchor certificate of the CloudHSM cluster associated with an CloudHSM key store. When you initialize
    the cluster, you create this certificate and save it in the customerCA.crt file. This field appears only when the
    CustomKeyStoreType is AWS_CLOUDHSM."""

    connection_state: Optional[ConnectionStateOrStr] = Field(default=UNSET, alias="ConnectionState")
    """Indicates whether the custom key store is connected to its backing key store. For an CloudHSM key store, the
    ConnectionState indicates whether it is connected to its CloudHSM cluster. For an external key store, the
    ConnectionState indicates whether it is connected to the external key store proxy that communicates with your
    external key manager. You can create and use KMS keys in your custom key stores only when its ConnectionState is
    CONNECTED. The ConnectionState value is DISCONNECTED only if the key store has never been connected or you use the
    DisconnectCustomKeyStore operation to disconnec"""

    connection_error_code: Optional[ConnectionErrorCodeOrStr] = Field(default=UNSET, alias="ConnectionErrorCode")
    """Describes the connection error. This field appears in the response only when the ConnectionState is FAILED. Many
    failures can be resolved by updating the properties of the custom key store. To update a custom key store,
    disconnect it (DisconnectCustomKeyStore), correct the errors (UpdateCustomKeyStore), and try to connect again
    (ConnectCustomKeyStore). For additional help resolving these errors, see How to Fix a Connection Failure in Key
    Management Service Developer Guide. All custom key stores: INTERNAL_ERROR — KMS could not complete the request due
    to an internal error. Retry the request. Fo"""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date and time when the custom key store was created."""

    custom_key_store_type: Optional[CustomKeyStoreTypeCustomKeyStoresListEntryOrStr] = Field(
        default=UNSET, alias="CustomKeyStoreType"
    )
    """Indicates the type of the custom key store. AWS_CLOUDHSM indicates a custom key store backed by an CloudHSM
    cluster. EXTERNAL_KEY_STORE indicates a custom key store backed by an external key store proxy and external key
    manager outside of Amazon Web Services."""

    xks_proxy_configuration: Optional[XksProxyConfigurationType] = Field(default=UNSET, alias="XksProxyConfiguration")


class CustomKeyStoresListEntryDict(TypedDict):
    custom_key_store_id: NotRequired[str]
    custom_key_store_name: NotRequired[str]
    cloud_hsm_cluster_id: NotRequired[str]
    trust_anchor_certificate: NotRequired[str]
    connection_state: NotRequired[ConnectionStateOrStr]
    connection_error_code: NotRequired[ConnectionErrorCodeOrStr]
    creation_date: NotRequired[RFC3339DateTime]
    custom_key_store_type: NotRequired[CustomKeyStoreTypeCustomKeyStoresListEntryOrStr]
    xks_proxy_configuration: NotRequired[XksProxyConfigurationTypeDict]
