from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.expiration_model import ExpirationModelOrStr
from .enums.import_state import ImportStateOrStr
from .enums.key_material_state import KeyMaterialStateOrStr
from .enums.rotation_type import RotationTypeOrStr


class RotationsListEntry(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """Unique identifier of the key."""

    key_material_id: Optional[str] = Field(default=UNSET, alias="KeyMaterialId")
    """Unique identifier of the key material."""

    key_material_description: Optional[str] = Field(default=UNSET, alias="KeyMaterialDescription")
    """User-specified description of the key material. This field is only present for symmetric encryption KMS keys with
    EXTERNAL origin."""

    import_state: Optional[ImportStateOrStr] = Field(default=UNSET, alias="ImportState")
    """Indicates if the key material is currently imported into KMS. It has two possible values: IMPORTED or
    PENDING_IMPORT. This field is only present for symmetric encryption KMS keys with EXTERNAL origin."""

    key_material_state: Optional[KeyMaterialStateOrStr] = Field(default=UNSET, alias="KeyMaterialState")
    """There are four possible values for this field: CURRENT, NON_CURRENT, PENDING_MULTI_REGION_IMPORT_AND_ROTATION and
    PENDING_ROTATION. KMS uses CURRENT key material for both encryption and decryption and NON_CURRENT key material only
    for decryption. PENDING_ROTATION identifies key material that has been imported for on-demand key rotation but the
    rotation hasn't completed. The key material state PENDING_MULTI_REGION_IMPORT_AND_ROTATION is unique to
    multi-region, symmetric encryption keys with imported key material. It indicates key material that has been imported
    into the primary Region key but n"""

    expiration_model: Optional[ExpirationModelOrStr] = Field(default=UNSET, alias="ExpirationModel")
    """Indicates if the key material is configured to automatically expire. There are two possible values for this
    field: KEY_MATERIAL_EXPIRES and KEY_MATERIAL_DOES_NOT_EXPIRE. For any key material that expires, the expiration date
    and time is indicated in ValidTo. This field is only present for symmetric encryption KMS keys with EXTERNAL
    origin."""

    valid_to: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidTo")
    """Date and time at which the key material expires. This field is only present for symmetric encryption KMS keys
    with EXTERNAL origin in rotation list entries with an ExpirationModel value of KEY_MATERIAL_EXPIRES."""

    rotation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RotationDate")
    """Date and time that the key material rotation completed. Formatted as Unix time. This field is not present for the
    first key material or an imported key material in PENDING_ROTATION state."""

    rotation_type: Optional[RotationTypeOrStr] = Field(default=UNSET, alias="RotationType")
    """Identifies whether the key material rotation was a scheduled automatic rotation or an on-demand rotation. This
    field is not present for the first key material or an imported key material in PENDING_ROTATION state."""


class RotationsListEntryDict(TypedDict):
    key_id: NotRequired[str]
    key_material_id: NotRequired[str]
    key_material_description: NotRequired[str]
    import_state: NotRequired[ImportStateOrStr]
    key_material_state: NotRequired[KeyMaterialStateOrStr]
    expiration_model: NotRequired[ExpirationModelOrStr]
    valid_to: NotRequired[RFC3339DateTime]
    rotation_date: NotRequired[RFC3339DateTime]
    rotation_type: NotRequired[RotationTypeOrStr]
