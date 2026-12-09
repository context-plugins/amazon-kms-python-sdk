from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class XksProxyAuthenticationCredentialType(SdkBaseModel):
    access_key_id: str = Field(alias="AccessKeyId")
    """A unique identifier for the raw secret access key."""

    raw_secret_access_key: str = Field(alias="RawSecretAccessKey")
    """A secret string of 43-64 characters. Valid characters are a-z, A-Z, 0-9, /, +, and =."""


class XksProxyAuthenticationCredentialTypeDict(TypedDict):
    access_key_id: str
    raw_secret_access_key: str
