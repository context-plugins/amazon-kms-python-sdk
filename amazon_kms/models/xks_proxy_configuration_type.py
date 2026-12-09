from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connectivity import ConnectivityOrStr


class XksProxyConfigurationType(SdkBaseModel):
    connectivity: Optional[ConnectivityOrStr] = Field(default=UNSET, alias="Connectivity")
    """Indicates whether the external key store proxy uses a public endpoint or an Amazon VPC endpoint service to
    communicate with KMS."""

    access_key_id: Optional[str] = Field(default=UNSET, alias="AccessKeyId")
    """The part of the external key store proxy authentication credential that uniquely identifies the secret access
    key."""

    uri_endpoint: Optional[str] = Field(default=UNSET, alias="UriEndpoint")
    """The URI endpoint for the external key store proxy. If the external key store proxy has a public endpoint, it is
    displayed here. If the external key store proxy uses an Amazon VPC endpoint service name, this field displays the
    private DNS name associated with the VPC endpoint service."""

    uri_path: Optional[str] = Field(default=UNSET, alias="UriPath")
    """The path to the external key store proxy APIs."""

    vpc_endpoint_service_name: Optional[str] = Field(default=UNSET, alias="VpcEndpointServiceName")
    """The Amazon VPC endpoint service used to communicate with the external key store proxy. This field appears only
    when the external key store proxy uses an Amazon VPC endpoint service to communicate with KMS."""

    vpc_endpoint_service_owner: Optional[str] = Field(default=UNSET, alias="VpcEndpointServiceOwner")
    """The Amazon Web Services account ID that owns the Amazon VPC endpoint service used to communicate with the
    external key store proxy (XKS). This field appears only when the XKS uses an VPC endpoint service to communicate
    with KMS."""


class XksProxyConfigurationTypeDict(TypedDict):
    connectivity: NotRequired[ConnectivityOrStr]
    access_key_id: NotRequired[str]
    uri_endpoint: NotRequired[str]
    uri_path: NotRequired[str]
    vpc_endpoint_service_name: NotRequired[str]
    vpc_endpoint_service_owner: NotRequired[str]
