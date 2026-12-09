from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_algorithm_encrypt_request import EncryptionAlgorithmEncryptRequestOrStr


class EncryptRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """Identifies the KMS key to use in the encryption operation. The KMS key must have a KeyUsage of ENCRYPT_DECRYPT.
    To find the KeyUsage of a KMS key, use the DescribeKey operation. To specify a KMS key, use its key ID, key ARN,
    alias name, or alias ARN. When using an alias name, prefix it with "alias/". To specify a KMS key in a different
    Amazon Web Services account, you must use the key ARN or alias ARN. For example: Key ID:
    1234abcd-12ab-34cd-56ef-1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab Alias name: alias/ExampleAlias Alias
    ARN: arn:aws:k"""

    plaintext: str = Field(alias="Plaintext")
    """Data to be encrypted."""

    encryption_context: Optional[dict[str, str]] = Field(default=UNSET, alias="EncryptionContext")
    """Specifies the encryption context that will be used to encrypt the data. An encryption context is valid only for
    cryptographic operations with a symmetric encryption KMS key. The standard asymmetric encryption algorithms and HMAC
    algorithms that KMS uses do not support an encryption context. Do not include confidential or sensitive information
    in this field. This field may be displayed in plaintext in CloudTrail logs and other output. An encryption context
    is a collection of non-secret key-value pairs that represent additional authenticated data. When you use an
    encryption context to encrypt da"""

    grant_tokens: Optional[list[str]] = Field(default=UNSET, alias="GrantTokens")
    """A list of grant tokens. Use a grant token when your permission to call this operation comes from a new grant that
    has not yet achieved eventual consistency. For more information, see Grant token and Using a grant token in the Key
    Management Service Developer Guide."""

    encryption_algorithm: Optional[EncryptionAlgorithmEncryptRequestOrStr] = Field(
        default=UNSET, alias="EncryptionAlgorithm"
    )
    """Specifies the encryption algorithm that KMS will use to encrypt the plaintext message. The algorithm must be
    compatible with the KMS key that you specify. This parameter is required only for asymmetric KMS keys. The default
    value, SYMMETRIC_DEFAULT, is the algorithm used for symmetric encryption KMS keys. If you are using an asymmetric
    KMS key, we recommend RSAES_OAEP_SHA_256. The SM2PKE algorithm is only available in China Regions."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks if your request will succeed. DryRun is an optional parameter. To learn more about how to use this
    parameter, see Testing your permissions in the Key Management Service Developer Guide."""


class EncryptRequestDict(TypedDict):
    key_id: str
    plaintext: str
    encryption_context: NotRequired[dict[str, str]]
    grant_tokens: NotRequired[list[str]]
    encryption_algorithm: NotRequired[EncryptionAlgorithmEncryptRequestOrStr]
    dry_run: NotRequired[bool]
