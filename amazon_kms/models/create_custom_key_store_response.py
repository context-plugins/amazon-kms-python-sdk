from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCustomKeyStoreResponse(SdkBaseModel):
    custom_key_store_id: Optional[str] = Field(default=UNSET, alias="CustomKeyStoreId")
    """A unique identifier for the new custom key store."""


class CreateCustomKeyStoreResponseDict(TypedDict):
    custom_key_store_id: NotRequired[str]
