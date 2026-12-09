from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetKeyPolicyResponse(SdkBaseModel):
    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """A key policy document in JSON format."""

    policy_name: Optional[str] = Field(default=UNSET, alias="PolicyName")
    """The name of the key policy. The only valid value is default."""


class GetKeyPolicyResponseDict(TypedDict):
    policy: NotRequired[str]
    policy_name: NotRequired[str]
