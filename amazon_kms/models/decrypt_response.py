from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_algorithm_decrypt_response import EncryptionAlgorithmDecryptResponseOrStr


class DecryptResponse(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The Amazon Resource Name (key ARN) of the KMS key that was used to decrypt the ciphertext."""

    plaintext: Optional[str] = Field(default=UNSET, alias="Plaintext")
    """Decrypted plaintext data. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded.
    Otherwise, it is not Base64-encoded. If the response includes the CiphertextForRecipient field, the Plaintext field
    is null or empty."""

    encryption_algorithm: Optional[EncryptionAlgorithmDecryptResponseOrStr] = Field(
        default=UNSET, alias="EncryptionAlgorithm"
    )
    """The encryption algorithm that was used to decrypt the ciphertext."""

    ciphertext_for_recipient: Optional[str] = Field(default=UNSET, alias="CiphertextForRecipient")
    """The plaintext data encrypted with the public key from the attestation document. This ciphertext can be decrypted
    only by using a private key from the attested environment. This field is included in the response only when the
    Recipient parameter in the request includes a valid attestation document from an Amazon Web Services Nitro enclave
    or NitroTPM. For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web
    Services NitroTPM, see Cryptographic attestation support in KMS in the Key Management Service Developer Guide."""

    key_material_id: Optional[str] = Field(default=UNSET, alias="KeyMaterialId")
    """The identifier of the key material used to decrypt the ciphertext. This field is present only when the operation
    uses a symmetric encryption KMS key. This field is omitted if the request includes the Recipient parameter."""


class DecryptResponseDict(TypedDict):
    key_id: NotRequired[str]
    plaintext: NotRequired[str]
    encryption_algorithm: NotRequired[EncryptionAlgorithmDecryptResponseOrStr]
    ciphertext_for_recipient: NotRequired[str]
    key_material_id: NotRequired[str]
