from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteImportedKeyMaterialResponse(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The Amazon Resource Name (key ARN) of the KMS key from which the key material was deleted."""

    key_material_id: Optional[str] = Field(default=UNSET, alias="KeyMaterialId")
    """Identifies the deleted key material."""


class DeleteImportedKeyMaterialResponseDict(TypedDict):
    key_id: NotRequired[str]
    key_material_id: NotRequired[str]
