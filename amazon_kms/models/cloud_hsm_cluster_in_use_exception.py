from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudHsmClusterInUseException(SdkBaseModel):
    message: Optional[str] = UNSET


class CloudHsmClusterInUseExceptionDict(TypedDict):
    message: NotRequired[str]
