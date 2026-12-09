from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DecapsulateRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """Identifies the asymmetric ML-KEM KMS key whose public key was used to produce the encapsulated shared secret. KMS
    uses the private key in the specified key pair to decapsulate the shared secret. To specify a KMS key, use its key
    ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with "alias/". To specify a KMS key in a
    different Amazon Web Services account, you must use the key ARN or alias ARN. For example: Key ID:
    1234abcd-12ab-34cd-56ef-1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab Alias name: alias/ExampleAlias Ali"""

    shared_secret_ciphertext_blob: str = Field(alias="SharedSecretCiphertextBlob")
    """The encapsulated (ciphertext) form of the shared secret to recover. This is the SharedSecretCiphertextBlob value
    that the Encapsulate operation returns. When you use the HTTP API or the Amazon Web Services CLI, the value is
    Base64-encoded. Otherwise, it is not Base64-encoded."""

    encapsulation_algorithm: Literal["ML_KEM"] = Field(default="ML_KEM", alias="EncapsulationAlgorithm")
    """Specifies the key encapsulation algorithm used to recover the shared secret. The only valid value is ML_KEM."""

    grant_tokens: Optional[list[str]] = Field(default=UNSET, alias="GrantTokens")
    """A list of grant tokens. Use a grant token when your permission to call this operation comes from a new grant that
    has not yet achieved eventual consistency. For more information, see Grant token and Using a grant token in the Key
    Management Service Developer Guide."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks if your request will succeed. DryRun is an optional parameter. To learn more about how to use this
    parameter, see Testing your permissions in the Key Management Service Developer Guide."""


class DecapsulateRequestDict(TypedDict):
    key_id: str
    shared_secret_ciphertext_blob: str
    encapsulation_algorithm: Literal["ML_KEM"]
    grant_tokens: NotRequired[list[str]]
    dry_run: NotRequired[bool]
