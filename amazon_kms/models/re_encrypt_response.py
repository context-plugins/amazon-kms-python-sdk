from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.destination_encryption_algorithm_re_encrypt_response import (
    DestinationEncryptionAlgorithmReEncryptResponseOrStr,
)
from .enums.source_encryption_algorithm_re_encrypt_response import SourceEncryptionAlgorithmReEncryptResponseOrStr


class ReEncryptResponse(SdkBaseModel):
    ciphertext_blob: Optional[str] = Field(default=UNSET, alias="CiphertextBlob")
    """The reencrypted data. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded.
    Otherwise, it is not Base64-encoded."""

    source_key_id: Optional[str] = Field(default=UNSET, alias="SourceKeyId")
    """Unique identifier of the KMS key used to originally encrypt the data."""

    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The Amazon Resource Name (key ARN) of the KMS key that was used to reencrypt the data."""

    source_encryption_algorithm: Optional[SourceEncryptionAlgorithmReEncryptResponseOrStr] = Field(
        default=UNSET, alias="SourceEncryptionAlgorithm"
    )
    """The encryption algorithm that was used to decrypt the ciphertext before it was reencrypted."""

    destination_encryption_algorithm: Optional[DestinationEncryptionAlgorithmReEncryptResponseOrStr] = Field(
        default=UNSET, alias="DestinationEncryptionAlgorithm"
    )
    """The encryption algorithm that was used to reencrypt the data."""

    source_key_material_id: Optional[str] = Field(default=UNSET, alias="SourceKeyMaterialId")
    """The identifier of the key material used to originally encrypt the data. This field is present only when the
    original encryption used a symmetric encryption KMS key."""

    destination_key_material_id: Optional[str] = Field(default=UNSET, alias="DestinationKeyMaterialId")
    """The identifier of the key material used to reencrypt the data. This field is present only when data is
    reencrypted using a symmetric encryption KMS key."""


class ReEncryptResponseDict(TypedDict):
    ciphertext_blob: NotRequired[str]
    source_key_id: NotRequired[str]
    key_id: NotRequired[str]
    source_encryption_algorithm: NotRequired[SourceEncryptionAlgorithmReEncryptResponseOrStr]
    destination_encryption_algorithm: NotRequired[DestinationEncryptionAlgorithmReEncryptResponseOrStr]
    source_key_material_id: NotRequired[str]
    destination_key_material_id: NotRequired[str]
