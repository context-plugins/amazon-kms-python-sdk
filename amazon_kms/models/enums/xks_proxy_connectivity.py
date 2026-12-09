from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XksProxyConnectivity(str, Enum):
    """Indicates how KMS communicates with the external key store proxy. This parameter is required for custom key
    stores with a CustomKeyStoreType of EXTERNAL_KEY_STORE. If the external key store proxy uses a public endpoint,
    specify PUBLIC_ENDPOINT. If the external key store proxy uses a Amazon VPC endpoint service for communication with
    KMS, specify VPC_ENDPOINT_SERVICE. For help making this choice, see Choosing a connectivity option in the Key
    Management Service Developer Guide. An Amazon VPC endpoint service keeps your communication with KMS in a private
    address space entirely within Amazon Web"""

    PUBLIC_ENDPOINT = "PUBLIC_ENDPOINT"
    VPC_ENDPOINT_SERVICE = "VPC_ENDPOINT_SERVICE"

    __str__ = str.__str__


XksProxyConnectivityOrStr: TypeAlias = Annotated[XksProxyConnectivity | str, open_enum_validator(XksProxyConnectivity)]
