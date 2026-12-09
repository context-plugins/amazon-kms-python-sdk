from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AliasListEntry(SdkBaseModel):
    alias_name: Optional[str] = Field(default=UNSET, alias="AliasName")
    """String that contains the alias. This value begins with alias/."""

    alias_arn: Optional[str] = Field(default=UNSET, alias="AliasArn")
    """String that contains the key ARN."""

    target_key_id: Optional[str] = Field(default=UNSET, alias="TargetKeyId")
    """String that contains the key identifier of the KMS key associated with the alias."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """Date and time that the alias was most recently created in the account and Region. Formatted as Unix time."""

    last_updated_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedDate")
    """Date and time that the alias was most recently associated with a KMS key in the account and Region. Formatted as
    Unix time."""


class AliasListEntryDict(TypedDict):
    alias_name: NotRequired[str]
    alias_arn: NotRequired[str]
    target_key_id: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_updated_date: NotRequired[RFC3339DateTime]
