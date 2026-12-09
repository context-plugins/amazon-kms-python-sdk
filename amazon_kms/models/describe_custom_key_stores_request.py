from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeCustomKeyStoresRequest(SdkBaseModel):
    custom_key_store_id: Optional[str] = Field(default=UNSET, alias="CustomKeyStoreId")
    """Gets only information about the specified custom key store. Enter the key store ID. By default, this operation
    gets information about all custom key stores in the account and Region. To limit the output to a particular custom
    key store, provide either the CustomKeyStoreId or CustomKeyStoreName parameter, but not both."""

    custom_key_store_name: Optional[str] = Field(default=UNSET, alias="CustomKeyStoreName")
    """Gets only information about the specified custom key store. Enter the friendly name of the custom key store. By
    default, this operation gets information about all custom key stores in the account and Region. To limit the output
    to a particular custom key store, provide either the CustomKeyStoreId or CustomKeyStoreName parameter, but not
    both."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """Use this parameter to specify the maximum number of items to return. When this value is present, KMS does not
    return more than the specified number of items, but it might return fewer."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the
    value of NextMarker from the truncated response you just received."""


class DescribeCustomKeyStoresRequestDict(TypedDict):
    custom_key_store_id: NotRequired[str]
    custom_key_store_name: NotRequired[str]
    limit: NotRequired[int]
    marker: NotRequired[str]
