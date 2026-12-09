from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RotateKeyOnDemandResponse(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """Identifies the symmetric encryption KMS key that you initiated on-demand rotation on."""


class RotateKeyOnDemandResponseDict(TypedDict):
    key_id: NotRequired[str]
