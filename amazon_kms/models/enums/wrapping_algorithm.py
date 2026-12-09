from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WrappingAlgorithm(str, Enum):
    """The algorithm you will use with the RSA public key (PublicKey) in the response to protect your key material
    during import. For more information, see Select a wrapping algorithm in the Key Management Service Developer Guide.
    For RSA_AES wrapping algorithms, you encrypt your key material with an AES key that you generate, then encrypt your
    AES key with the RSA public key from KMS. For RSAES wrapping algorithms, you encrypt your key material directly with
    the RSA public key from KMS. The wrapping algorithms that you can use depend on the type of key material that you
    are importing. To import an R"""

    RSAES_PKCS1_V1_5 = "RSAES_PKCS1_V1_5"
    RSAES_OAEP_SHA_1 = "RSAES_OAEP_SHA_1"
    RSAES_OAEP_SHA_256 = "RSAES_OAEP_SHA_256"
    RSA_AES_KEY_WRAP_SHA_1 = "RSA_AES_KEY_WRAP_SHA_1"
    RSA_AES_KEY_WRAP_SHA_256 = "RSA_AES_KEY_WRAP_SHA_256"
    SM2_PKE = "SM2PKE"

    __str__ = str.__str__


WrappingAlgorithmOrStr: TypeAlias = Annotated[WrappingAlgorithm | str, open_enum_validator(WrappingAlgorithm)]
