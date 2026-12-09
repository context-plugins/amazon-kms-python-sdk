from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.operation_aws_key_management_service_operations_api import (
    OperationAwsKeyManagementServiceOperationsApiOrStr,
)


class KeyLastUsageData(SdkBaseModel):
    operation: Optional[OperationAwsKeyManagementServiceOperationsApiOrStr] = Field(default=UNSET, alias="Operation")
    """The last successful cryptographic operation the KMS key was used for. Absent if the key has not been used since
    KMS began tracking."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The date and time when the KMS key was most recently used for a successful cryptographic operation. Absent if the
    key has not been used since KMS began tracking."""

    cloud_trail_event_id: Optional[str] = Field(default=UNSET, alias="CloudTrailEventId")
    """The CloudTrail eventId associated with the last successful cryptographic operation. Absent if the key has not
    been used since KMS began tracking."""

    kms_request_id: Optional[str] = Field(default=UNSET, alias="KmsRequestId")
    """The KMS request ID associated with the last successful cryptographic operation. Absent if the key has not been
    used since KMS began tracking."""


class KeyLastUsageDataDict(TypedDict):
    operation: NotRequired[OperationAwsKeyManagementServiceOperationsApiOrStr]
    timestamp: NotRequired[RFC3339DateTime]
    cloud_trail_event_id: NotRequired[str]
    kms_request_id: NotRequired[str]
