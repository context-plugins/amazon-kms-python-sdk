from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GrantConstraints(SdkBaseModel):
    encryption_context_subset: Optional[dict[str, str]] = Field(default=UNSET, alias="EncryptionContextSubset")
    """A list of key-value pairs that must be included in the encryption context of the cryptographic operation request.
    The grant allows the cryptographic operation only when the encryption context in the request includes the key-value
    pairs specified in this constraint, although it can include additional key-value pairs."""

    encryption_context_equals: Optional[dict[str, str]] = Field(default=UNSET, alias="EncryptionContextEquals")
    """A list of key-value pairs that must match the encryption context in the cryptographic operation request. The
    grant allows the operation only when the encryption context in the request is the same as the encryption context
    specified in this constraint."""

    source_arn: Optional[str] = Field(default=UNSET, alias="SourceArn")
    """The Amazon Resource Name (ARN) of an Amazon Web Services resource on behalf of which the request is made. This is
    effectively the same as having the aws:SourceArn global condition key in the grant. The SourceArn constraint ensures
    that the principal can use the KMS key only when the request is made on behalf of the specified resource."""


class GrantConstraintsDict(TypedDict):
    encryption_context_subset: NotRequired[dict[str, str]]
    encryption_context_equals: NotRequired[dict[str, str]]
    source_arn: NotRequired[str]
