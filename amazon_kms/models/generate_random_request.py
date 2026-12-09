from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recipient_info import RecipientInfo, RecipientInfoDict


class GenerateRandomRequest(SdkBaseModel):
    number_of_bytes: Optional[int] = Field(default=UNSET, alias="NumberOfBytes")
    """The length of the random byte string. This parameter is required."""

    custom_key_store_id: Optional[str] = Field(default=UNSET, alias="CustomKeyStoreId")
    """Generates the random byte string in the CloudHSM cluster that is associated with the specified CloudHSM key
    store. To find the ID of a custom key store, use the DescribeCustomKeyStores operation. External key store IDs are
    not valid for this parameter. If you specify the ID of an external key store, GenerateRandom throws an
    UnsupportedOperationException."""

    recipient: Optional[RecipientInfo] = Field(default=UNSET, alias="Recipient")


class GenerateRandomRequestDict(TypedDict):
    number_of_bytes: NotRequired[int]
    custom_key_store_id: NotRequired[str]
    recipient: NotRequired[RecipientInfoDict]
