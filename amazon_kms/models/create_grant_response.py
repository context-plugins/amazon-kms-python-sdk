from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateGrantResponse(SdkBaseModel):
    grant_token: Optional[str] = Field(default=UNSET, alias="GrantToken")
    """The grant token. Use a grant token when your permission to call this operation comes from a new grant that has
    not yet achieved eventual consistency. For more information, see Grant token and Using a grant token in the Key
    Management Service Developer Guide."""

    grant_id: Optional[str] = Field(default=UNSET, alias="GrantId")
    """The unique identifier for the grant. You can use the GrantId in a ListGrants, RetireGrant, or RevokeGrant
    operation."""


class CreateGrantResponseDict(TypedDict):
    grant_token: NotRequired[str]
    grant_id: NotRequired[str]
