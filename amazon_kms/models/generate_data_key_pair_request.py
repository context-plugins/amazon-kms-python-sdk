from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_pair_spec import KeyPairSpecOrStr
from .recipient_info import RecipientInfo, RecipientInfoDict


class GenerateDataKeyPairRequest(SdkBaseModel):
    encryption_context: Optional[dict[str, str]] = Field(default=UNSET, alias="EncryptionContext")
    """Specifies the encryption context that will be used when encrypting the private key in the data key pair. Do not
    include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail
    logs and other output. An encryption context is a collection of non-secret key-value pairs that represent additional
    authenticated data. When you use an encryption context to encrypt data, you must specify the same (an exact
    case-sensitive match) encryption context to decrypt the data. An encryption context is supported only on operations
    with symmetric encryption KMS k"""

    key_id: str = Field(alias="KeyId")
    """Specifies the symmetric encryption KMS key that encrypts the private key in the data key pair. You cannot specify
    an asymmetric KMS key or a KMS key in a custom key store. To get the type and origin of your KMS key, use the
    DescribeKey operation. To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias
    name, prefix it with "alias/". To specify a KMS key in a different Amazon Web Services account, you must use the key
    ARN or alias ARN. For example: Key ID: 1234abcd-12ab-34cd-56ef-1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-"""

    key_pair_spec: KeyPairSpecOrStr = Field(alias="KeyPairSpec")
    """Determines the type of data key pair that is generated. The KMS rule that restricts the use of asymmetric RSA and
    SM2 KMS keys to encrypt and decrypt or to sign and verify (but not both), the rule that permits you to use ECC KMS
    keys only to sign and verify, and the rule that permits you to use ML-DSA key pairs to sign and verify only are not
    effective on data key pairs, which are used outside of KMS. The SM2 key spec is only available in China Regions. The
    ML-KEM key specs are not available in China Regions."""

    grant_tokens: Optional[list[str]] = Field(default=UNSET, alias="GrantTokens")
    """A list of grant tokens. Use a grant token when your permission to call this operation comes from a new grant that
    has not yet achieved eventual consistency. For more information, see Grant token and Using a grant token in the Key
    Management Service Developer Guide."""

    recipient: Optional[RecipientInfo] = Field(default=UNSET, alias="Recipient")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks if your request will succeed. DryRun is an optional parameter. To learn more about how to use this
    parameter, see Testing your permissions in the Key Management Service Developer Guide."""


class GenerateDataKeyPairRequestDict(TypedDict):
    encryption_context: NotRequired[dict[str, str]]
    key_id: str
    key_pair_spec: KeyPairSpecOrStr
    grant_tokens: NotRequired[list[str]]
    recipient: NotRequired[RecipientInfoDict]
    dry_run: NotRequired[bool]
