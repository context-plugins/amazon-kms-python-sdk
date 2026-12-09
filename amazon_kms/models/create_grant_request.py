from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operation import OperationOrStr
from .grant_constraints import GrantConstraints, GrantConstraintsDict


class CreateGrantRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """Identifies the KMS key for the grant. The grant gives principals permission to use this KMS key. Specify the key
    ID or key ARN of the KMS key. To specify a KMS key in a different Amazon Web Services account, you must use the key
    ARN. For example: Key ID: 1234abcd-12ab-34cd-56ef-1234567890ab Key ARN:
    arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab To get the key ID and key ARN for a KMS
    key, use ListKeys or DescribeKey."""

    grantee_principal: Optional[str] = Field(default=UNSET, alias="GranteePrincipal")
    """The identity that gets the permissions specified in the grant. To specify the grantee principal, use the Amazon
    Resource Name (ARN) of an Amazon Web Services principal. Valid principals include Amazon Web Services accounts, IAM
    users, IAM roles, federated users, and assumed role users. For help with the ARN syntax for a principal, see IAM
    ARNs in the Identity and Access Management User Guide . You must specify either GranteePrincipal or
    GranteeServicePrincipal, but not both."""

    retiring_principal: Optional[str] = Field(default=UNSET, alias="RetiringPrincipal")
    """The principal that has permission to use the RetireGrant operation to retire the grant. To specify the principal,
    use the Amazon Resource Name (ARN) of an Amazon Web Services principal. Valid principals include Amazon Web Services
    accounts, IAM users, IAM roles, federated users, and assumed role users. For help with the ARN syntax for a
    principal, see IAM ARNs in the Identity and Access Management User Guide . The grant determines the retiring
    principal. Other principals might have permission to retire the grant or revoke the grant. For details, see
    RevokeGrant and Retiring and revoking grants"""

    operations: list[OperationOrStr] = Field(alias="Operations")
    """A list of operations that the grant permits. This list must include only operations that are permitted in a
    grant. Also, the operation must be supported on the KMS key. For example, you cannot create a grant for a symmetric
    encryption KMS key that allows the Sign operation, or a grant for an asymmetric KMS key that allows the
    GenerateDataKey operation. If you try, KMS returns a ValidationError exception. For details, see Grant operations in
    the Key Management Service Developer Guide."""

    constraints: Optional[GrantConstraints] = Field(default=UNSET, alias="Constraints")
    grant_tokens: Optional[list[str]] = Field(default=UNSET, alias="GrantTokens")
    """A list of grant tokens. Use a grant token when your permission to call this operation comes from a new grant that
    has not yet achieved eventual consistency. For more information, see Grant token and Using a grant token in the Key
    Management Service Developer Guide."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A friendly name for the grant. Use this value to prevent the unintended creation of duplicate grants when
    retrying this request. Do not include confidential or sensitive information in this field. This field may be
    displayed in plaintext in CloudTrail logs and other output. When this value is absent, all CreateGrant requests
    result in a new grant with a unique GrantId even if all the supplied parameters are identical. This can result in
    unintended duplicates when you retry the CreateGrant request. When this value is present, you can retry a
    CreateGrant request with identical parameters; if the"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks if your request will succeed. DryRun is an optional parameter. To learn more about how to use this
    parameter, see Testing your permissions in the Key Management Service Developer Guide."""

    grantee_service_principal: Optional[str] = Field(default=UNSET, alias="GranteeServicePrincipal")
    """The Amazon Web Services service principal that gets the permissions specified in the grant. When you specify a
    GranteeServicePrincipal, you must also specify a SourceArn grant constraint. In addition, you must specify either a
    RetiringPrincipal or a RetiringServicePrincipal. You must specify either GranteePrincipal or
    GranteeServicePrincipal, but not both."""

    retiring_service_principal: Optional[str] = Field(default=UNSET, alias="RetiringServicePrincipal")
    """The Amazon Web Services service principal that has permission to use the RetireGrant operation to retire the
    grant. You can specify either RetiringPrincipal or RetiringServicePrincipal, but not both."""


class CreateGrantRequestDict(TypedDict):
    key_id: str
    grantee_principal: NotRequired[str]
    retiring_principal: NotRequired[str]
    operations: list[OperationOrStr]
    constraints: NotRequired[GrantConstraintsDict]
    grant_tokens: NotRequired[list[str]]
    name: NotRequired[str]
    dry_run: NotRequired[bool]
    grantee_service_principal: NotRequired[str]
    retiring_service_principal: NotRequired[str]
