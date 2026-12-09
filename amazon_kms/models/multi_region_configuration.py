from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.multi_region_key_type import MultiRegionKeyTypeOrStr
from .multi_region_key import MultiRegionKey, MultiRegionKeyDict


class MultiRegionConfiguration(SdkBaseModel):
    multi_region_key_type: Optional[MultiRegionKeyTypeOrStr] = Field(default=UNSET, alias="MultiRegionKeyType")
    """Indicates whether the KMS key is a PRIMARY or REPLICA key."""

    primary_key: Optional[MultiRegionKey] = Field(default=UNSET, alias="PrimaryKey")
    replica_keys: Optional[list[MultiRegionKey]] = Field(default=UNSET, alias="ReplicaKeys")
    """displays the key ARNs and Regions of all replica keys. This field includes the current KMS key if it is a replica
    key."""


class MultiRegionConfigurationDict(TypedDict):
    multi_region_key_type: NotRequired[MultiRegionKeyTypeOrStr]
    primary_key: NotRequired[MultiRegionKeyDict]
    replica_keys: NotRequired[list[MultiRegionKeyDict]]
