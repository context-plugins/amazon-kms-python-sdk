from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudHsmClusterInvalidConfigurationException(SdkBaseModel):
    message: Optional[str] = UNSET


class CloudHsmClusterInvalidConfigurationExceptionDict(TypedDict):
    message: NotRequired[str]
