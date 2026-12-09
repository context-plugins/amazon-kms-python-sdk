from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomKeyStoreTypeCustomKeyStoresListEntry(str, Enum):
    """Indicates the type of the custom key store. AWS_CLOUDHSM indicates a custom key store backed by an CloudHSM
    cluster. EXTERNAL_KEY_STORE indicates a custom key store backed by an external key store proxy and external key
    manager outside of Amazon Web Services."""

    AWS_CLOUDHSM = "AWS_CLOUDHSM"
    EXTERNAL_KEY_STORE = "EXTERNAL_KEY_STORE"

    __str__ = str.__str__


CustomKeyStoreTypeCustomKeyStoresListEntryOrStr: TypeAlias = Annotated[
    CustomKeyStoreTypeCustomKeyStoresListEntry | str, open_enum_validator(CustomKeyStoreTypeCustomKeyStoresListEntry)
]
