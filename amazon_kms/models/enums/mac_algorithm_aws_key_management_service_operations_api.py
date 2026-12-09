from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MacAlgorithmAwsKeyManagementServiceOperationsApi(str, Enum):
    """The MAC algorithm used in the operation. The algorithm must be compatible with the HMAC KMS key that you specify.
    To find the MAC algorithms that your HMAC KMS key supports, use the DescribeKey operation and see the MacAlgorithms
    field in the DescribeKey response."""

    HMAC_SHA_224 = "HMAC_SHA_224"
    HMAC_SHA_256 = "HMAC_SHA_256"
    HMAC_SHA_384 = "HMAC_SHA_384"
    HMAC_SHA_512 = "HMAC_SHA_512"

    __str__ = str.__str__


MacAlgorithmAwsKeyManagementServiceOperationsApiOrStr: TypeAlias = Annotated[
    MacAlgorithmAwsKeyManagementServiceOperationsApi | str,
    open_enum_validator(MacAlgorithmAwsKeyManagementServiceOperationsApi),
]
