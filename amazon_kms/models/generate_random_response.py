from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GenerateRandomResponse(SdkBaseModel):
    plaintext: Optional[str] = Field(default=UNSET, alias="Plaintext")
    """The random byte string. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded.
    Otherwise, it is not Base64-encoded. If the response includes the CiphertextForRecipient field, the Plaintext field
    is null or empty."""

    ciphertext_for_recipient: Optional[str] = Field(default=UNSET, alias="CiphertextForRecipient")
    """The plaintext random bytes encrypted with the public key from the attestation document. This ciphertext can be
    decrypted only by using a private key from the attested environment. This field is included in the response only
    when the Recipient parameter in the request includes a valid attestation document from an Amazon Web Services Nitro
    enclave or NitroTPM. For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or
    Amazon Web Services NitroTPM, see Cryptographic attestation support in KMS in the Key Management Service Developer
    Guide."""


class GenerateRandomResponseDict(TypedDict):
    plaintext: NotRequired[str]
    ciphertext_for_recipient: NotRequired[str]
