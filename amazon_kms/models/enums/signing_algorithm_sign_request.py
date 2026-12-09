from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SigningAlgorithmSignRequest(str, Enum):
    """Specifies the signing algorithm to use when signing the message. Choose an algorithm that is compatible with the
    type and size of the specified asymmetric KMS key. When signing with RSA key pairs, RSASSA-PSS algorithms are
    preferred. We include RSASSA-PKCS1-v1_5 algorithms for compatibility with existing applications."""

    RSASSA_PSS_SHA_256 = "RSASSA_PSS_SHA_256"
    RSASSA_PSS_SHA_384 = "RSASSA_PSS_SHA_384"
    RSASSA_PSS_SHA_512 = "RSASSA_PSS_SHA_512"
    RSASSA_PKCS1_V1_5_SHA_256 = "RSASSA_PKCS1_V1_5_SHA_256"
    RSASSA_PKCS1_V1_5_SHA_384 = "RSASSA_PKCS1_V1_5_SHA_384"
    RSASSA_PKCS1_V1_5_SHA_512 = "RSASSA_PKCS1_V1_5_SHA_512"
    ECDSA_SHA_256 = "ECDSA_SHA_256"
    ECDSA_SHA_384 = "ECDSA_SHA_384"
    ECDSA_SHA_512 = "ECDSA_SHA_512"
    SM2_DSA = "SM2DSA"
    ML_DSA_SHAKE_256 = "ML_DSA_SHAKE_256"
    ED25519_SHA_512 = "ED25519_SHA_512"
    ED25519_PH_SHA_512 = "ED25519_PH_SHA_512"

    __str__ = str.__str__


SigningAlgorithmSignRequestOrStr: TypeAlias = Annotated[
    SigningAlgorithmSignRequest | str, open_enum_validator(SigningAlgorithmSignRequest)
]
