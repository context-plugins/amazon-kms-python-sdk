from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GenerateDataKeyWithoutPlaintextResponse(SdkBaseModel):
    ciphertext_blob: Optional[str] = Field(default=UNSET, alias="CiphertextBlob")
    """The encrypted data key. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded.
    Otherwise, it is not Base64-encoded."""

    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The Amazon Resource Name (key ARN) of the KMS key that encrypted the data key."""

    key_material_id: Optional[str] = Field(default=UNSET, alias="KeyMaterialId")
    """The identifier of the key material used to encrypt the data key."""


class GenerateDataKeyWithoutPlaintextResponseDict(TypedDict):
    ciphertext_blob: NotRequired[str]
    key_id: NotRequired[str]
    key_material_id: NotRequired[str]
