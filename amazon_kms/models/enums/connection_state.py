from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionState(str, Enum):
    """Indicates whether the custom key store is connected to its backing key store. For an CloudHSM key store, the
    ConnectionState indicates whether it is connected to its CloudHSM cluster. For an external key store, the
    ConnectionState indicates whether it is connected to the external key store proxy that communicates with your
    external key manager. You can create and use KMS keys in your custom key stores only when its ConnectionState is
    CONNECTED. The ConnectionState value is DISCONNECTED only if the key store has never been connected or you use the
    DisconnectCustomKeyStore operation to disconnec"""

    CONNECTED = "CONNECTED"
    CONNECTING = "CONNECTING"
    FAILED = "FAILED"
    DISCONNECTED = "DISCONNECTED"
    DISCONNECTING = "DISCONNECTING"

    __str__ = str.__str__


ConnectionStateOrStr: TypeAlias = Annotated[ConnectionState | str, open_enum_validator(ConnectionState)]
