from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_pair_spec_variant_fbrtgy import KeyPairSpecVariantFbrtgyOrStr


class GenerateDataKeyPairResponse(SdkBaseModel):
    private_key_ciphertext_blob: Optional[str] = Field(default=UNSET, alias="PrivateKeyCiphertextBlob")
    """The encrypted copy of the private key. When you use the HTTP API or the Amazon Web Services CLI, the value is
    Base64-encoded. Otherwise, it is not Base64-encoded."""

    private_key_plaintext: Optional[str] = Field(default=UNSET, alias="PrivateKeyPlaintext")
    """The plaintext copy of the private key. When you use the HTTP API or the Amazon Web Services CLI, the value is
    Base64-encoded. Otherwise, it is not Base64-encoded. If the response includes the CiphertextForRecipient field, the
    PrivateKeyPlaintext field is null or empty."""

    public_key: Optional[str] = Field(default=UNSET, alias="PublicKey")
    """The public key (in plaintext). When you use the HTTP API or the Amazon Web Services CLI, the value is
    Base64-encoded. Otherwise, it is not Base64-encoded."""

    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The Amazon Resource Name (key ARN) of the KMS key that encrypted the private key."""

    key_pair_spec: Optional[KeyPairSpecVariantFbrtgyOrStr] = Field(default=UNSET, alias="KeyPairSpec")
    """The type of data key pair that was generated."""

    ciphertext_for_recipient: Optional[str] = Field(default=UNSET, alias="CiphertextForRecipient")
    """The plaintext private data key encrypted with the public key from the attestation document. This ciphertext can
    be decrypted only by using a private key from the attested environment. This field is included in the response only
    when the Recipient parameter in the request includes a valid attestation document from an Amazon Web Services Nitro
    enclave or NitroTPM. For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or
    Amazon Web Services NitroTPM, see Cryptographic attestation support in KMS in the Key Management Service Developer
    Guide."""

    key_material_id: Optional[str] = Field(default=UNSET, alias="KeyMaterialId")
    """The identifier of the key material used to encrypt the private key."""


class GenerateDataKeyPairResponseDict(TypedDict):
    private_key_ciphertext_blob: NotRequired[str]
    private_key_plaintext: NotRequired[str]
    public_key: NotRequired[str]
    key_id: NotRequired[str]
    key_pair_spec: NotRequired[KeyPairSpecVariantFbrtgyOrStr]
    ciphertext_for_recipient: NotRequired[str]
    key_material_id: NotRequired[str]
