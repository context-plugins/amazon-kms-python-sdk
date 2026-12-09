from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.operation_grant_list_entry import OperationGrantListEntryOrStr
from .grant_constraints import GrantConstraints, GrantConstraintsDict


class GrantListEntryAwsKeyManagementServiceOperationsApi(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The unique identifier for the KMS key to which the grant applies."""

    grant_id: Optional[str] = Field(default=UNSET, alias="GrantId")
    """The unique identifier for the grant."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The friendly name that identifies the grant. If a name was provided in the CreateGrant request, that name is
    returned. Otherwise this value is null."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date and time when the grant was created."""

    grantee_principal: Optional[str] = Field(default=UNSET, alias="GranteePrincipal")
    """The identity that gets the permissions in the grant. When a grant is created with the GranteePrincipal field, the
    ListGrants response usually contains the user or role designated as the grantee principal in the grant. However, if
    the grantee principal is an Amazon Web Services service, the GranteePrincipal field contains an Amazon Web Services
    service principal, which might correspond to several different grantee principals, such as an IAM user, IAM role, or
    Amazon Web Services account."""

    retiring_principal: Optional[str] = Field(default=UNSET, alias="RetiringPrincipal")
    """The principal that can retire the grant."""

    issuing_account: Optional[str] = Field(default=UNSET, alias="IssuingAccount")
    """The Amazon Web Services account under which the grant was issued."""

    operations: Optional[list[OperationGrantListEntryOrStr]] = Field(default=UNSET, alias="Operations")
    """The list of operations permitted by the grant."""

    constraints: Optional[GrantConstraints] = Field(default=UNSET, alias="Constraints")
    grantee_service_principal: Optional[str] = Field(default=UNSET, alias="GranteeServicePrincipal")
    """The Amazon Web Services service principal that gets the permissions in the grant."""

    retiring_service_principal: Optional[str] = Field(default=UNSET, alias="RetiringServicePrincipal")
    """The Amazon Web Services service principal that can retire the grant."""


class GrantListEntryAwsKeyManagementServiceOperationsApiDict(TypedDict):
    key_id: NotRequired[str]
    grant_id: NotRequired[str]
    name: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    grantee_principal: NotRequired[str]
    retiring_principal: NotRequired[str]
    issuing_account: NotRequired[str]
    operations: NotRequired[list[OperationGrantListEntryOrStr]]
    constraints: NotRequired[GrantConstraintsDict]
    grantee_service_principal: NotRequired[str]
    retiring_service_principal: NotRequired[str]
