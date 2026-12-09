from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomKeyStoreType(str, Enum):
    """Specifies the type of custom key store. The default value is AWS_CLOUDHSM. For a custom key store backed by an
    CloudHSM cluster, omit the parameter or enter AWS_CLOUDHSM. For a custom key store backed by an external key manager
    outside of Amazon Web Services, enter EXTERNAL_KEY_STORE. You cannot change this property after the key store is
    created."""

    AWS_CLOUDHSM = "AWS_CLOUDHSM"
    EXTERNAL_KEY_STORE = "EXTERNAL_KEY_STORE"

    __str__ = str.__str__


CustomKeyStoreTypeOrStr: TypeAlias = Annotated[CustomKeyStoreType | str, open_enum_validator(CustomKeyStoreType)]
