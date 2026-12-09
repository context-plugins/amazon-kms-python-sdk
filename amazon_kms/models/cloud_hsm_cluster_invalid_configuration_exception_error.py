from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudHsmClusterInvalidConfigurationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class CloudHsmClusterInvalidConfigurationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
