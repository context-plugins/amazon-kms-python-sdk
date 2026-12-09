from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisconnectCustomKeyStoreRequest(SdkBaseModel):
    custom_key_store_id: str = Field(alias="CustomKeyStoreId")
    """Enter the ID of the custom key store you want to disconnect. To find the ID of a custom key store, use the
    DescribeCustomKeyStores operation."""


class DisconnectCustomKeyStoreRequestDict(TypedDict):
    custom_key_store_id: str
