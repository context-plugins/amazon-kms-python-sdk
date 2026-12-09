from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.signing_algorithm_sign_response import SigningAlgorithmSignResponseOrStr


class SignResponse(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The Amazon Resource Name (key ARN) of the asymmetric KMS key that was used to sign the message."""

    signature: Optional[str] = Field(default=UNSET, alias="Signature")
    """The cryptographic signature that was generated for the message. When used with the supported RSA signing
    algorithms, the encoding of this value is defined by PKCS #1 in RFC 8017. When used with the ECDSA_SHA_256,
    ECDSA_SHA_384, or ECDSA_SHA_512 signing algorithms, this value is a DER-encoded object as defined by ANSI X9.62–2005
    and RFC 3279 Section 2.2.3. This is the most commonly used signature format and is appropriate for most uses. When
    you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not
    Base64-encoded."""

    signing_algorithm: Optional[SigningAlgorithmSignResponseOrStr] = Field(default=UNSET, alias="SigningAlgorithm")
    """The signing algorithm that was used to sign the message."""


class SignResponseDict(TypedDict):
    key_id: NotRequired[str]
    signature: NotRequired[str]
    signing_algorithm: NotRequired[SigningAlgorithmSignResponseOrStr]
