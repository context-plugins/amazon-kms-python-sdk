from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mac_algorithm_verify_mac_response import MacAlgorithmVerifyMacResponseOrStr


class VerifyMacResponse(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The HMAC KMS key used in the verification."""

    mac_valid: Optional[bool] = Field(default=UNSET, alias="MacValid")
    """A Boolean value that indicates whether the HMAC was verified. A value of True indicates that the HMAC (Mac) was
    generated with the specified Message, HMAC KMS key (KeyID) and MacAlgorithm.. If the HMAC is not verified, the
    VerifyMac operation fails with a KMSInvalidMacException exception. This exception indicates that one or more of the
    inputs changed since the HMAC was computed."""

    mac_algorithm: Optional[MacAlgorithmVerifyMacResponseOrStr] = Field(default=UNSET, alias="MacAlgorithm")
    """The MAC algorithm used in the verification."""


class VerifyMacResponseDict(TypedDict):
    key_id: NotRequired[str]
    mac_valid: NotRequired[bool]
    mac_algorithm: NotRequired[MacAlgorithmVerifyMacResponseOrStr]
