from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteCustomKeyStoreRequest(SdkBaseModel):
    custom_key_store_id: str = Field(alias="CustomKeyStoreId")
    """Enter the ID of the custom key store you want to delete. To find the ID of a custom key store, use the
    DescribeCustomKeyStores operation."""


class DeleteCustomKeyStoreRequestDict(TypedDict):
    custom_key_store_id: str
