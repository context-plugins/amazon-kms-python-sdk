from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SigningAlgorithmVerifyRequest(str, Enum):
    """The signing algorithm that was used to sign the message. If you submit a different algorithm, the signature
    verification fails."""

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


SigningAlgorithmVerifyRequestOrStr: TypeAlias = Annotated[
    SigningAlgorithmVerifyRequest | str, open_enum_validator(SigningAlgorithmVerifyRequest)
]
