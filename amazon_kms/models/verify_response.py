from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.signing_algorithm_verify_response import SigningAlgorithmVerifyResponseOrStr


class VerifyResponse(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The Amazon Resource Name (key ARN) of the asymmetric KMS key that was used to verify the signature."""

    signature_valid: Optional[bool] = Field(default=UNSET, alias="SignatureValid")
    """A Boolean value that indicates whether the signature was verified. A value of True indicates that the Signature
    was produced by signing the Message with the specified KeyID and SigningAlgorithm. If the signature is not verified,
    the Verify operation fails with a KMSInvalidSignatureException exception."""

    signing_algorithm: Optional[SigningAlgorithmVerifyResponseOrStr] = Field(default=UNSET, alias="SigningAlgorithm")
    """The signing algorithm that was used to verify the signature."""


class VerifyResponseDict(TypedDict):
    key_id: NotRequired[str]
    signature_valid: NotRequired[bool]
    signing_algorithm: NotRequired[SigningAlgorithmVerifyResponseOrStr]
