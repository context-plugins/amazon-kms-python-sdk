from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeKeyRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """Describes the specified KMS key. If you specify a predefined Amazon Web Services alias (an Amazon Web Services
    alias with no key ID), KMS associates the alias with an Amazon Web Services managed key and returns its KeyId and
    Arn in the response. To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias
    name, prefix it with "alias/". To specify a KMS key in a different Amazon Web Services account, you must use the key
    ARN or alias ARN. For example: Key ID: 1234abcd-12ab-34cd-56ef-1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-5"""

    grant_tokens: Optional[list[str]] = Field(default=UNSET, alias="GrantTokens")
    """A list of grant tokens. Use a grant token when your permission to call this operation comes from a new grant that
    has not yet achieved eventual consistency. For more information, see Grant token and Using a grant token in the Key
    Management Service Developer Guide."""


class DescribeKeyRequestDict(TypedDict):
    key_id: str
    grant_tokens: NotRequired[list[str]]
