from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Connectivity(str, Enum):
    """Indicates whether the external key store proxy uses a public endpoint or an Amazon VPC endpoint service to
    communicate with KMS."""

    PUBLIC_ENDPOINT = "PUBLIC_ENDPOINT"
    VPC_ENDPOINT_SERVICE = "VPC_ENDPOINT_SERVICE"

    __str__ = str.__str__


ConnectivityOrStr: TypeAlias = Annotated[Connectivity | str, open_enum_validator(Connectivity)]
