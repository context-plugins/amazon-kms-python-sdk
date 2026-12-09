from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mac_algorithm_aws_key_management_service_operations_api import (
    MacAlgorithmAwsKeyManagementServiceOperationsApiOrStr,
)


class GenerateMacRequest(SdkBaseModel):
    message: str = Field(alias="Message")
    """The message to be hashed. Specify a message of up to 4,096 bytes. GenerateMac and VerifyMac do not provide
    special handling for message digests. If you generate an HMAC for a hash digest of a message, you must verify the
    HMAC of the same hash digest."""

    key_id: str = Field(alias="KeyId")
    """The HMAC KMS key to use in the operation. The MAC algorithm computes the HMAC for the message and the key as
    described in RFC 2104. To identify an HMAC KMS key, use the DescribeKey operation and see the KeySpec field in the
    response."""

    mac_algorithm: MacAlgorithmAwsKeyManagementServiceOperationsApiOrStr = Field(alias="MacAlgorithm")
    """The MAC algorithm used in the operation. The algorithm must be compatible with the HMAC KMS key that you specify.
    To find the MAC algorithms that your HMAC KMS key supports, use the DescribeKey operation and see the MacAlgorithms
    field in the DescribeKey response."""

    grant_tokens: Optional[list[str]] = Field(default=UNSET, alias="GrantTokens")
    """A list of grant tokens. Use a grant token when your permission to call this operation comes from a new grant that
    has not yet achieved eventual consistency. For more information, see Grant token and Using a grant token in the Key
    Management Service Developer Guide."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks if your request will succeed. DryRun is an optional parameter. To learn more about how to use this
    parameter, see Testing your permissions in the Key Management Service Developer Guide."""


class GenerateMacRequestDict(TypedDict):
    message: str
    key_id: str
    mac_algorithm: MacAlgorithmAwsKeyManagementServiceOperationsApiOrStr
    grant_tokens: NotRequired[list[str]]
    dry_run: NotRequired[bool]
