from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.destination_encryption_algorithm import DestinationEncryptionAlgorithmOrStr
from .enums.dry_run_modifier import DryRunModifierOrStr
from .enums.source_encryption_algorithm import SourceEncryptionAlgorithmOrStr


class ReEncryptRequest(SdkBaseModel):
    ciphertext_blob: Optional[str] = Field(default=UNSET, alias="CiphertextBlob")
    """Ciphertext of the data to reencrypt. This parameter is required in all cases except when DryRun is true and
    DryRunModifiers is set to IGNORE_CIPHERTEXT."""

    source_encryption_context: Optional[dict[str, str]] = Field(default=UNSET, alias="SourceEncryptionContext")
    """Specifies the encryption context to use to decrypt the ciphertext. Enter the same encryption context that was
    used to encrypt the ciphertext. An encryption context is a collection of non-secret key-value pairs that represent
    additional authenticated data. When you use an encryption context to encrypt data, you must specify the same (an
    exact case-sensitive match) encryption context to decrypt the data. An encryption context is supported only on
    operations with symmetric encryption KMS keys. On operations with symmetric encryption KMS keys, an encryption
    context is optional, but it is strongly"""

    source_key_id: Optional[str] = Field(default=UNSET, alias="SourceKeyId")
    """Specifies the KMS key that KMS will use to decrypt the ciphertext before it is re-encrypted. Enter a key ID of
    the KMS key that was used to encrypt the ciphertext. If you identify a different KMS key, the ReEncrypt operation
    throws an IncorrectKeyException. This parameter is required only when the ciphertext was encrypted under an
    asymmetric KMS key or when DryRun is true and DryRunModifiers is set to IGNORE_CIPHERTEXT. If you used a symmetric
    encryption KMS key, KMS can get the KMS key from metadata that it adds to the symmetric ciphertext blob. However, it
    is always recommended as a best pra"""

    destination_key_id: str = Field(alias="DestinationKeyId")
    """A unique identifier for the KMS key that is used to reencrypt the data. Specify a symmetric encryption KMS key or
    an asymmetric KMS key with a KeyUsage value of ENCRYPT_DECRYPT. To find the KeyUsage value of a KMS key, use the
    DescribeKey operation. To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias
    name, prefix it with "alias/". To specify a KMS key in a different Amazon Web Services account, you must use the key
    ARN or alias ARN. For example: Key ID: 1234abcd-12ab-34cd-56ef-1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34"""

    destination_encryption_context: Optional[dict[str, str]] = Field(
        default=UNSET, alias="DestinationEncryptionContext"
    )
    """Specifies that encryption context to use when the reencrypting the data. Do not include confidential or sensitive
    information in this field. This field may be displayed in plaintext in CloudTrail logs and other output. A
    destination encryption context is valid only when the destination KMS key is a symmetric encryption KMS key. The
    standard ciphertext format for asymmetric KMS keys does not include fields for metadata. An encryption context is a
    collection of non-secret key-value pairs that represent additional authenticated data. When you use an encryption
    context to encrypt data, you must sp"""

    source_encryption_algorithm: Optional[SourceEncryptionAlgorithmOrStr] = Field(
        default=UNSET, alias="SourceEncryptionAlgorithm"
    )
    """Specifies the encryption algorithm that KMS will use to decrypt the ciphertext before it is reencrypted. The
    default value, SYMMETRIC_DEFAULT, represents the algorithm used for symmetric encryption KMS keys. Specify the same
    algorithm that was used to encrypt the ciphertext. If you specify a different algorithm, the decrypt attempt fails.
    This parameter is required only when the ciphertext was encrypted under an asymmetric KMS key."""

    destination_encryption_algorithm: Optional[DestinationEncryptionAlgorithmOrStr] = Field(
        default=UNSET, alias="DestinationEncryptionAlgorithm"
    )
    """Specifies the encryption algorithm that KMS will use to reecrypt the data after it has decrypted it. The default
    value, SYMMETRIC_DEFAULT, represents the encryption algorithm used for symmetric encryption KMS keys. This parameter
    is required only when the destination KMS key is an asymmetric KMS key."""

    grant_tokens: Optional[list[str]] = Field(default=UNSET, alias="GrantTokens")
    """A list of grant tokens. Use a grant token when your permission to call this operation comes from a new grant that
    has not yet achieved eventual consistency. For more information, see Grant token and Using a grant token in the Key
    Management Service Developer Guide."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks if your request will succeed. DryRun is an optional parameter. To learn more about how to use this
    parameter, see Testing your permissions in the Key Management Service Developer Guide."""

    dry_run_modifiers: Optional[list[DryRunModifierOrStr]] = Field(default=UNSET, alias="DryRunModifiers")
    """Specifies the modifiers to apply to the dry run operation. DryRunModifiers is an optional parameter that only
    applies when DryRun is set to true. When set to IGNORE_CIPHERTEXT, KMS performs only authorization validation
    without ciphertext validation. This allows you to test permissions without requiring a valid ciphertext blob. To
    learn more about how to use this parameter, see Testing your permissions in the Key Management Service Developer
    Guide."""


class ReEncryptRequestDict(TypedDict):
    ciphertext_blob: NotRequired[str]
    source_encryption_context: NotRequired[dict[str, str]]
    source_key_id: NotRequired[str]
    destination_key_id: str
    destination_encryption_context: NotRequired[dict[str, str]]
    source_encryption_algorithm: NotRequired[SourceEncryptionAlgorithmOrStr]
    destination_encryption_algorithm: NotRequired[DestinationEncryptionAlgorithmOrStr]
    grant_tokens: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    dry_run_modifiers: NotRequired[list[DryRunModifierOrStr]]
