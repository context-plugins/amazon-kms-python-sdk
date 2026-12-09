from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.key_state import KeyStateOrStr


class ScheduleKeyDeletionResponse(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The Amazon Resource Name (key ARN) of the KMS key whose deletion is scheduled."""

    deletion_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeletionDate")
    """The date and time after which KMS deletes the KMS key. If the KMS key is a multi-Region primary key with replica
    keys, this field does not appear. The deletion date for the primary key isn't known until its last replica key is
    deleted."""

    key_state: Optional[KeyStateOrStr] = Field(default=UNSET, alias="KeyState")
    """The current status of the KMS key. For more information about how key state affects the use of a KMS key, see Key
    states of KMS keys in the Key Management Service Developer Guide."""

    pending_window_in_days: Optional[int] = Field(default=UNSET, alias="PendingWindowInDays")
    """The waiting period before the KMS key is deleted. If the KMS key is a multi-Region primary key with replicas, the
    waiting period begins when the last of its replica keys is deleted. Otherwise, the waiting period begins
    immediately."""


class ScheduleKeyDeletionResponseDict(TypedDict):
    key_id: NotRequired[str]
    deletion_date: NotRequired[RFC3339DateTime]
    key_state: NotRequired[KeyStateOrStr]
    pending_window_in_days: NotRequired[int]
