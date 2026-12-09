from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAliasRequest(SdkBaseModel):
    alias_name: str = Field(alias="AliasName")
    """The alias to be deleted. The alias name must begin with alias/ followed by the alias name, such as
    alias/ExampleAlias."""


class DeleteAliasRequestDict(TypedDict):
    alias_name: str
