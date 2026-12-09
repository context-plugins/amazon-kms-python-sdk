from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetireGrantRequest(SdkBaseModel):
    grant_token: Optional[str] = Field(default=UNSET, alias="GrantToken")
    """Identifies the grant to be retired. You can use a grant token to identify a new grant even before it has achieved
    eventual consistency. Only the CreateGrant operation returns a grant token. For details, see Grant token and
    Eventual consistency in the Key Management Service Developer Guide."""

    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The key ARN KMS key associated with the grant. To find the key ARN, use the ListKeys operation. For example:
    arn:aws:kms:us-east-2:444455556666:key/1234abcd-12ab-34cd-56ef-1234567890ab"""

    grant_id: Optional[str] = Field(default=UNSET, alias="GrantId")
    """Identifies the grant to retire. To get the grant ID, use CreateGrant, ListGrants, or ListRetirableGrants. Grant
    ID Example - 0123456789012345678901234567890123456789012345678901234567890123"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks if your request will succeed. DryRun is an optional parameter. To learn more about how to use this
    parameter, see Testing your permissions in the Key Management Service Developer Guide."""


class RetireGrantRequestDict(TypedDict):
    grant_token: NotRequired[str]
    key_id: NotRequired[str]
    grant_id: NotRequired[str]
    dry_run: NotRequired[bool]
