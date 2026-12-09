from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetKeyRotationStatusResponse(SdkBaseModel):
    key_rotation_enabled: Optional[bool] = Field(default=UNSET, alias="KeyRotationEnabled")
    """A Boolean value that specifies whether key rotation is enabled."""

    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """Identifies the specified symmetric encryption KMS key."""

    rotation_period_in_days: Optional[int] = Field(default=UNSET, alias="RotationPeriodInDays")
    """The number of days between each automatic rotation. The default value is 365 days."""

    next_rotation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NextRotationDate")
    """The next date that KMS will automatically rotate the key material."""

    on_demand_rotation_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="OnDemandRotationStartDate")
    """Identifies the date and time that an in progress on-demand rotation was initiated. KMS uses a background process
    to perform rotations. As a result, there might be a slight delay between initiating on-demand key rotation and the
    rotation's completion. Once the on-demand rotation is complete, KMS removes this field from the response. You can
    use ListKeyRotations to view the details of the completed on-demand rotation."""


class GetKeyRotationStatusResponseDict(TypedDict):
    key_rotation_enabled: NotRequired[bool]
    key_id: NotRequired[str]
    rotation_period_in_days: NotRequired[int]
    next_rotation_date: NotRequired[RFC3339DateTime]
    on_demand_rotation_start_date: NotRequired[RFC3339DateTime]
