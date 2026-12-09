from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_pair_spec_variant_fbrtgy import KeyPairSpecVariantFbrtgyOrStr


class GenerateDataKeyPairWithoutPlaintextResponse(SdkBaseModel):
    private_key_ciphertext_blob: Optional[str] = Field(default=UNSET, alias="PrivateKeyCiphertextBlob")
    """The encrypted copy of the private key. When you use the HTTP API or the Amazon Web Services CLI, the value is
    Base64-encoded. Otherwise, it is not Base64-encoded."""

    public_key: Optional[str] = Field(default=UNSET, alias="PublicKey")
    """The public key (in plaintext). When you use the HTTP API or the Amazon Web Services CLI, the value is
    Base64-encoded. Otherwise, it is not Base64-encoded."""

    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The Amazon Resource Name (key ARN) of the KMS key that encrypted the private key."""

    key_pair_spec: Optional[KeyPairSpecVariantFbrtgyOrStr] = Field(default=UNSET, alias="KeyPairSpec")
    """The type of data key pair that was generated."""

    key_material_id: Optional[str] = Field(default=UNSET, alias="KeyMaterialId")
    """The identifier of the key material used to encrypt the private key."""


class GenerateDataKeyPairWithoutPlaintextResponseDict(TypedDict):
    private_key_ciphertext_blob: NotRequired[str]
    public_key: NotRequired[str]
    key_id: NotRequired[str]
    key_pair_spec: NotRequired[KeyPairSpecVariantFbrtgyOrStr]
    key_material_id: NotRequired[str]
