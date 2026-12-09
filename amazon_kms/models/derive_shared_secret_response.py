from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_agreement_algorithm import KeyAgreementAlgorithmOrStr
from .enums.key_origin import KeyOriginOrStr


class DeriveSharedSecretResponse(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """Identifies the KMS key used to derive the shared secret."""

    shared_secret: Optional[str] = Field(default=UNSET, alias="SharedSecret")
    """The raw secret derived from the specified key agreement algorithm, private key in the asymmetric KMS key, and
    your peer's public key. If the response includes the CiphertextForRecipient field, the SharedSecret field is null or
    empty."""

    ciphertext_for_recipient: Optional[str] = Field(default=UNSET, alias="CiphertextForRecipient")
    """The plaintext shared secret encrypted with the public key from the attestation document. This ciphertext can be
    decrypted only by using a private key from the attested environment. This field is included in the response only
    when the Recipient parameter in the request includes a valid attestation document from an Amazon Web Services Nitro
    enclave or NitroTPM. For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or
    Amazon Web Services NitroTPM, see Cryptographic attestation support in KMS in the Key Management Service Developer
    Guide."""

    key_agreement_algorithm: Optional[KeyAgreementAlgorithmOrStr] = Field(default=UNSET, alias="KeyAgreementAlgorithm")
    """Identifies the key agreement algorithm used to derive the shared secret."""

    key_origin: Optional[KeyOriginOrStr] = Field(default=UNSET, alias="KeyOrigin")
    """The source of the key material for the specified KMS key. When this value is AWS_KMS, KMS created the key
    material. When this value is EXTERNAL, the key material was imported or the KMS key doesn't have any key material.
    The only valid values for DeriveSharedSecret are AWS_KMS and EXTERNAL. DeriveSharedSecret does not support KMS keys
    with a KeyOrigin value of AWS_CLOUDHSM or EXTERNAL_KEY_STORE."""


class DeriveSharedSecretResponseDict(TypedDict):
    key_id: NotRequired[str]
    shared_secret: NotRequired[str]
    ciphertext_for_recipient: NotRequired[str]
    key_agreement_algorithm: NotRequired[KeyAgreementAlgorithmOrStr]
    key_origin: NotRequired[KeyOriginOrStr]
