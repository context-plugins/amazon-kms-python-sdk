from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dry_run_modifier import DryRunModifierOrStr
from .enums.encryption_algorithm import EncryptionAlgorithmOrStr
from .recipient_info import RecipientInfo, RecipientInfoDict


class DecryptRequest(SdkBaseModel):
    ciphertext_blob: Optional[str] = Field(default=UNSET, alias="CiphertextBlob")
    """Ciphertext to be decrypted. The blob includes metadata. This parameter is required in all cases except when
    DryRun is true and DryRunModifiers is set to IGNORE_CIPHERTEXT."""

    encryption_context: Optional[dict[str, str]] = Field(default=UNSET, alias="EncryptionContext")
    """Specifies the encryption context to use when decrypting the data. An encryption context is valid only for
    cryptographic operations with a symmetric encryption KMS key. The standard asymmetric encryption algorithms and HMAC
    algorithms that KMS uses do not support an encryption context. An encryption context is a collection of non-secret
    key-value pairs that represent additional authenticated data. When you use an encryption context to encrypt data,
    you must specify the same (an exact case-sensitive match) encryption context to decrypt the data. An encryption
    context is supported only on operati"""

    grant_tokens: Optional[list[str]] = Field(default=UNSET, alias="GrantTokens")
    """A list of grant tokens. Use a grant token when your permission to call this operation comes from a new grant that
    has not yet achieved eventual consistency. For more information, see Grant token and Using a grant token in the Key
    Management Service Developer Guide."""

    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """Specifies the KMS key that KMS uses to decrypt the ciphertext. Enter a key ID of the KMS key that was used to
    encrypt the ciphertext. If you identify a different KMS key, the Decrypt operation throws an IncorrectKeyException.
    This parameter is required only when the ciphertext was encrypted under an asymmetric KMS key or when DryRun is true
    and DryRunModifiers is set to IGNORE_CIPHERTEXT. If you used a symmetric encryption KMS key, KMS can get the KMS key
    from metadata that it adds to the symmetric ciphertext blob. However, it is always recommended as a best practice.
    This practice ensures tha"""

    encryption_algorithm: Optional[EncryptionAlgorithmOrStr] = Field(default=UNSET, alias="EncryptionAlgorithm")
    """Specifies the encryption algorithm that will be used to decrypt the ciphertext. Specify the same algorithm that
    was used to encrypt the data. If you specify a different algorithm, the Decrypt operation fails. This parameter is
    required only when the ciphertext was encrypted under an asymmetric KMS key. The default value, SYMMETRIC_DEFAULT,
    represents the only supported algorithm that is valid for symmetric encryption KMS keys."""

    recipient: Optional[RecipientInfo] = Field(default=UNSET, alias="Recipient")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks if your request will succeed. DryRun is an optional parameter. To learn more about how to use this
    parameter, see Testing your permissions in the Key Management Service Developer Guide."""

    dry_run_modifiers: Optional[list[DryRunModifierOrStr]] = Field(default=UNSET, alias="DryRunModifiers")
    """Specifies the modifiers to apply to the dry run operation. DryRunModifiers is an optional parameter that only
    applies when DryRun is set to true. When set to IGNORE_CIPHERTEXT, KMS performs only authorization validation
    without ciphertext validation. This allows you to test permissions without requiring a valid ciphertext blob. To
    learn more about how to use this parameter, see Testing your permissions in the Key Management Service Developer
    Guide."""


class DecryptRequestDict(TypedDict):
    ciphertext_blob: NotRequired[str]
    encryption_context: NotRequired[dict[str, str]]
    grant_tokens: NotRequired[list[str]]
    key_id: NotRequired[str]
    encryption_algorithm: NotRequired[EncryptionAlgorithmOrStr]
    recipient: NotRequired[RecipientInfoDict]
    dry_run: NotRequired[bool]
    dry_run_modifiers: NotRequired[list[DryRunModifierOrStr]]
