from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyState(str, Enum):
    """The current status of the KMS key. For more information about how key state affects the use of a KMS key, see Key
    states of KMS keys in the Key Management Service Developer Guide."""

    CREATING = "Creating"
    ENABLED = "Enabled"
    DISABLED = "Disabled"
    PENDING_DELETION = "PendingDeletion"
    PENDING_IMPORT = "PendingImport"
    PENDING_REPLICA_DELETION = "PendingReplicaDeletion"
    UNAVAILABLE = "Unavailable"
    UPDATING = "Updating"

    __str__ = str.__str__


KeyStateOrStr: TypeAlias = Annotated[KeyState | str, open_enum_validator(KeyState)]
