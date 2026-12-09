from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomerMasterKeySpecAwsKeyManagementServiceOperationsApi(str, Enum):
    """Instead, use the KeySpec field in the GetPublicKey response. The KeySpec and CustomerMasterKeySpec fields have
    the same value. We recommend that you use the KeySpec field in your code. However, to avoid breaking changes, KMS
    supports both fields."""

    RSA_2048 = "RSA_2048"
    RSA_3072 = "RSA_3072"
    RSA_4096 = "RSA_4096"
    ECC_NIST_P256 = "ECC_NIST_P256"
    ECC_NIST_P384 = "ECC_NIST_P384"
    ECC_NIST_P521 = "ECC_NIST_P521"
    ECC_SECG_P256_K1 = "ECC_SECG_P256K1"
    SYMMETRIC_DEFAULT = "SYMMETRIC_DEFAULT"
    HMAC_224 = "HMAC_224"
    HMAC_256 = "HMAC_256"
    HMAC_384 = "HMAC_384"
    HMAC_512 = "HMAC_512"
    SM2 = "SM2"

    __str__ = str.__str__


CustomerMasterKeySpecAwsKeyManagementServiceOperationsApiOrStr: TypeAlias = Annotated[
    CustomerMasterKeySpecAwsKeyManagementServiceOperationsApi | str,
    open_enum_validator(CustomerMasterKeySpecAwsKeyManagementServiceOperationsApi),
]
