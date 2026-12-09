from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mac_algorithm_generate_mac_response import MacAlgorithmGenerateMacResponseOrStr


class GenerateMacResponse(SdkBaseModel):
    mac: Optional[str] = Field(default=UNSET, alias="Mac")
    """The hash-based message authentication code (HMAC) that was generated for the specified message, HMAC KMS key, and
    MAC algorithm. This is the standard, raw HMAC defined in RFC 2104."""

    mac_algorithm: Optional[MacAlgorithmGenerateMacResponseOrStr] = Field(default=UNSET, alias="MacAlgorithm")
    """The MAC algorithm that was used to generate the HMAC."""

    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The HMAC KMS key used in the operation."""


class GenerateMacResponseDict(TypedDict):
    mac: NotRequired[str]
    mac_algorithm: NotRequired[MacAlgorithmGenerateMacResponseOrStr]
    key_id: NotRequired[str]
