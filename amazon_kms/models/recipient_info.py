from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_encryption_algorithm import KeyEncryptionAlgorithmOrStr


class RecipientInfo(SdkBaseModel):
    key_encryption_algorithm: Optional[KeyEncryptionAlgorithmOrStr] = Field(
        default=UNSET, alias="KeyEncryptionAlgorithm"
    )
    """The encryption algorithm that KMS should use with the public key for an Amazon Web Services Nitro Enclave or
    NitroTPM to encrypt plaintext values for the response. The only valid value is RSAES_OAEP_SHA_256."""

    attestation_document: Optional[str] = Field(default=UNSET, alias="AttestationDocument")
    """The attestation document for an Amazon Web Services Nitro Enclave or a NitroTPM. This document includes the
    enclave's public key."""


class RecipientInfoDict(TypedDict):
    key_encryption_algorithm: NotRequired[KeyEncryptionAlgorithmOrStr]
    attestation_document: NotRequired[str]
