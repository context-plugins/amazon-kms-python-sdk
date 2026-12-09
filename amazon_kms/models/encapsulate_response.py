from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encapsulation_algorithm_encapsulate_response import EncapsulationAlgorithmEncapsulateResponseOrStr


class EncapsulateResponse(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The identifier of the ML-KEM KMS key used to encapsulate the shared secret."""

    shared_secret: Optional[str] = Field(default=UNSET, alias="SharedSecret")
    """The plaintext shared secret. It is a 32-byte cryptographically random value that both parties can use directly as
    key material or pass through a key derivation function to generate multiple keys and nonces. When you use the HTTP
    API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded."""

    shared_secret_ciphertext_blob: Optional[str] = Field(default=UNSET, alias="SharedSecretCiphertextBlob")
    """The encapsulated form of the shared secret. Pass this value to the Decapsulate operation to recover the shared
    secret. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not
    Base64-encoded. The length of SharedSecretCiphertextBlob depends on the ML-KEM key spec. Before Base64 encoding, the
    encapsulated shared secret is 768 bytes for ML_KEM_512, 1088 bytes for ML_KEM_768, and 1568 bytes for
    ML_KEM_1024."""

    encapsulation_algorithm: Optional[EncapsulationAlgorithmEncapsulateResponseOrStr] = Field(
        default=UNSET, alias="EncapsulationAlgorithm"
    )
    """The key encapsulation algorithm used to generate the shared secret."""


class EncapsulateResponseDict(TypedDict):
    key_id: NotRequired[str]
    shared_secret: NotRequired[str]
    shared_secret_ciphertext_blob: NotRequired[str]
    encapsulation_algorithm: NotRequired[EncapsulationAlgorithmEncapsulateResponseOrStr]
