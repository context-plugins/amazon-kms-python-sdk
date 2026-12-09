from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RevokeGrantRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """A unique identifier for the KMS key associated with the grant. To get the key ID and key ARN for a KMS key, use
    ListKeys or DescribeKey. Specify the key ID or key ARN of the KMS key. To specify a KMS key in a different Amazon
    Web Services account, you must use the key ARN. For example: Key ID: 1234abcd-12ab-34cd-56ef-1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab To get the key ID and key ARN for a KMS
    key, use ListKeys or DescribeKey."""

    grant_id: str = Field(alias="GrantId")
    """Identifies the grant to revoke. To get the grant ID, use CreateGrant, ListGrants, or ListRetirableGrants."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks if your request will succeed. DryRun is an optional parameter. To learn more about how to use this
    parameter, see Testing your permissions in the Key Management Service Developer Guide."""


class RevokeGrantRequestDict(TypedDict):
    key_id: str
    grant_id: str
    dry_run: NotRequired[bool]
