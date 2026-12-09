from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyPairSpec(str, Enum):
    """Determines the type of data key pair that is generated. The KMS rule that restricts the use of asymmetric RSA and
    SM2 KMS keys to encrypt and decrypt or to sign and verify (but not both), the rule that permits you to use ECC KMS
    keys only to sign and verify, and the rule that permits you to use ML-DSA key pairs to sign and verify only are not
    effective on data key pairs, which are used outside of KMS. The SM2 key spec is only available in China Regions. The
    ML-KEM key specs are not available in China Regions."""

    RSA_2048 = "RSA_2048"
    RSA_3072 = "RSA_3072"
    RSA_4096 = "RSA_4096"
    ECC_NIST_P256 = "ECC_NIST_P256"
    ECC_NIST_P384 = "ECC_NIST_P384"
    ECC_NIST_P521 = "ECC_NIST_P521"
    ECC_SECG_P256_K1 = "ECC_SECG_P256K1"
    SM2 = "SM2"
    ECC_NIST_EDWARDS25519 = "ECC_NIST_EDWARDS25519"
    ML_KEM_512 = "ML_KEM_512"
    ML_KEM_768 = "ML_KEM_768"
    ML_KEM_1024 = "ML_KEM_1024"

    __str__ = str.__str__


KeyPairSpecOrStr: TypeAlias = Annotated[KeyPairSpec | str, open_enum_validator(KeyPairSpec)]
