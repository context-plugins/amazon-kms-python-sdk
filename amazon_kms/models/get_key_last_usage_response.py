from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .key_last_usage_data import KeyLastUsageData, KeyLastUsageDataDict


class GetKeyLastUsageResponse(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The globally unique identifier for the KMS key."""

    key_last_usage: Optional[KeyLastUsageData] = Field(default=UNSET, alias="KeyLastUsage")
    tracking_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TrackingStartDate")
    """The date from which KMS began recording cryptographic activity for this key, or the date the KMS key was created,
    whichever is later."""

    key_creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="KeyCreationDate")
    """The date and time when the KMS key was created."""


class GetKeyLastUsageResponseDict(TypedDict):
    key_id: NotRequired[str]
    key_last_usage: NotRequired[KeyLastUsageDataDict]
    tracking_start_date: NotRequired[RFC3339DateTime]
    key_creation_date: NotRequired[RFC3339DateTime]
