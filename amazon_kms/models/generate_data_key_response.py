from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GenerateDataKeyResponse(SdkBaseModel):
    ciphertext_blob: Optional[str] = Field(default=UNSET, alias="CiphertextBlob")
    """The encrypted copy of the data key. When you use the HTTP API or the Amazon Web Services CLI, the value is
    Base64-encoded. Otherwise, it is not Base64-encoded."""

    plaintext: Optional[str] = Field(default=UNSET, alias="Plaintext")
    """The plaintext data key. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded.
    Otherwise, it is not Base64-encoded. Use this data key to encrypt your data outside of KMS. Then, remove it from
    memory as soon as possible. If the response includes the CiphertextForRecipient field, the Plaintext field is null
    or empty."""

    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The Amazon Resource Name (key ARN) of the KMS key that encrypted the data key."""

    ciphertext_for_recipient: Optional[str] = Field(default=UNSET, alias="CiphertextForRecipient")
    """The plaintext data key encrypted with the public key from the attestation document. This ciphertext can be
    decrypted only by using a private key from the attested environment. This field is included in the response only
    when the Recipient parameter in the request includes a valid attestation document from an Amazon Web Services Nitro
    enclave or NitroTPM. For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or
    Amazon Web Services NitroTPM, see Cryptographic attestation support in KMS in the Key Management Service Developer
    Guide."""

    key_material_id: Optional[str] = Field(default=UNSET, alias="KeyMaterialId")
    """The identifier of the key material used to encrypt the data key. This field is omitted if the request includes
    the Recipient parameter."""


class GenerateDataKeyResponseDict(TypedDict):
    ciphertext_blob: NotRequired[str]
    plaintext: NotRequired[str]
    key_id: NotRequired[str]
    ciphertext_for_recipient: NotRequired[str]
    key_material_id: NotRequired[str]
