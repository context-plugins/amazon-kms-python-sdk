from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConnectCustomKeyStoreRequest(SdkBaseModel):
    custom_key_store_id: str = Field(alias="CustomKeyStoreId")
    """Enter the key store ID of the custom key store that you want to connect. To find the ID of a custom key store,
    use the DescribeCustomKeyStores operation."""


class ConnectCustomKeyStoreRequestDict(TypedDict):
    custom_key_store_id: str
