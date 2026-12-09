from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encapsulation_algorithm import EncapsulationAlgorithmOrStr


class DecapsulateResponse(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The identifier of the ML-KEM KMS key used to decapsulate the shared secret."""

    shared_secret: Optional[str] = Field(default=UNSET, alias="SharedSecret")
    """The plaintext shared secret recovered from the encapsulated form. It is a 32-byte value that matches the shared
    secret held by the encapsulating party. When you use the HTTP API or the Amazon Web Services CLI, the value is
    Base64-encoded. Otherwise, it is not Base64-encoded."""

    encapsulation_algorithm: Optional[EncapsulationAlgorithmOrStr] = Field(
        default=UNSET, alias="EncapsulationAlgorithm"
    )
    """The key encapsulation algorithm used to recover the shared secret."""


class DecapsulateResponseDict(TypedDict):
    key_id: NotRequired[str]
    shared_secret: NotRequired[str]
    encapsulation_algorithm: NotRequired[EncapsulationAlgorithmOrStr]
