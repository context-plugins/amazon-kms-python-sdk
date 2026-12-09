from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListRetirableGrantsRequest(SdkBaseModel):
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """Use this parameter to specify the maximum number of items to return. When this value is present, KMS does not
    return more than the specified number of items, but it might return fewer. This value is optional. If you include a
    value, it must be between 1 and 100, inclusive. If you do not include a value, it defaults to 50."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the
    value of NextMarker from the truncated response you just received."""

    retiring_principal: Optional[str] = Field(default=UNSET, alias="RetiringPrincipal")
    """The retiring principal for which to list grants. Enter a principal in your Amazon Web Services account. To
    specify the retiring principal, use the Amazon Resource Name (ARN) of an Amazon Web Services principal. Valid
    principals include Amazon Web Services accounts, IAM users, IAM roles, federated users, and assumed role users. For
    help with the ARN syntax for a principal, see IAM ARNs in the Identity and Access Management User Guide . You must
    specify either RetiringPrincipal or RetiringServicePrincipal, but not both."""

    retiring_service_principal: Optional[str] = Field(default=UNSET, alias="RetiringServicePrincipal")
    """The retiring service principal for which to list grants. This filter is only usable by callers in a service
    principal. You must specify either RetiringPrincipal or RetiringServicePrincipal, but not both."""


class ListRetirableGrantsRequestDict(TypedDict):
    limit: NotRequired[int]
    marker: NotRequired[str]
    retiring_principal: NotRequired[str]
    retiring_service_principal: NotRequired[str]
