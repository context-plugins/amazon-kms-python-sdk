from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeySpecAwsKeyManagementServiceKeysApi(str, Enum):
    """Specifies the type of KMS key to create. The default value, SYMMETRIC_DEFAULT, creates a KMS key with a 256-bit
    AES-GCM key that is used for encryption and decryption, except in China Regions, where it creates a 128-bit
    symmetric key that uses SM4 encryption. For a detailed description of all supported key specs, see Key spec
    reference in the Key Management Service Developer Guide . The KeySpec determines whether the KMS key contains a
    symmetric key or an asymmetric key pair. It also determines the algorithms that the KMS key supports. You can't
    change the KeySpec after the KMS key is created."""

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
    ML_DSA_44 = "ML_DSA_44"
    ML_DSA_65 = "ML_DSA_65"
    ML_DSA_87 = "ML_DSA_87"
    ECC_NIST_EDWARDS25519 = "ECC_NIST_EDWARDS25519"
    ML_KEM_512 = "ML_KEM_512"
    ML_KEM_768 = "ML_KEM_768"
    ML_KEM_1024 = "ML_KEM_1024"

    __str__ = str.__str__


KeySpecAwsKeyManagementServiceKeysApiOrStr: TypeAlias = Annotated[
    KeySpecAwsKeyManagementServiceKeysApi | str, open_enum_validator(KeySpecAwsKeyManagementServiceKeysApi)
]
