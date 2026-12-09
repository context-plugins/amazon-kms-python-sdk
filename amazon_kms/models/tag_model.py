from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    tag_key: str = Field(alias="TagKey")
    """The key of the tag."""

    tag_value: str = Field(alias="TagValue")
    """The value of the tag."""


class TagModelDict(TypedDict):
    tag_key: str
    tag_value: str
