from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Origin(str, Enum):
    """The source of the key material for the KMS key. You cannot change the origin after you create the KMS key. The
    default is AWS_KMS, which means that KMS creates the key material. To create a KMS key with no key material (for
    imported key material), set this value to EXTERNAL. For more information about importing key material into KMS, see
    Importing Key Material in the Key Management Service Developer Guide. The EXTERNAL origin value is valid only for
    symmetric KMS keys. To create a KMS key in an CloudHSM key store and create its key material in the associated
    CloudHSM cluster, set this value to"""

    AWS_KMS = "AWS_KMS"
    EXTERNAL = "EXTERNAL"
    AWS_CLOUDHSM = "AWS_CLOUDHSM"
    EXTERNAL_KEY_STORE = "EXTERNAL_KEY_STORE"

    __str__ = str.__str__


OriginOrStr: TypeAlias = Annotated[Origin | str, open_enum_validator(Origin)]
