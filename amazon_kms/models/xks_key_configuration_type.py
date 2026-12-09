from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class XksKeyConfigurationType(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the external key in its external key manager. This is the ID that the external key store proxy uses to
    identify the external key."""


class XksKeyConfigurationTypeDict(TypedDict):
    id: NotRequired[str]
