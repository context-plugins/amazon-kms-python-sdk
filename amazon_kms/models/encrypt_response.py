from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_algorithm_encrypt_response import EncryptionAlgorithmEncryptResponseOrStr


class EncryptResponse(SdkBaseModel):
    ciphertext_blob: Optional[str] = Field(default=UNSET, alias="CiphertextBlob")
    """The encrypted plaintext. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded.
    Otherwise, it is not Base64-encoded."""

    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The Amazon Resource Name (key ARN) of the KMS key that was used to encrypt the plaintext."""

    encryption_algorithm: Optional[EncryptionAlgorithmEncryptResponseOrStr] = Field(
        default=UNSET, alias="EncryptionAlgorithm"
    )
    """The encryption algorithm that was used to encrypt the plaintext."""


class EncryptResponseDict(TypedDict):
    ciphertext_blob: NotRequired[str]
    key_id: NotRequired[str]
    encryption_algorithm: NotRequired[EncryptionAlgorithmEncryptResponseOrStr]
