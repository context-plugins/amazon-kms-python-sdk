from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EncapsulateRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """Identifies an asymmetric ML-KEM KMS key. KMS uses the public key in the specified key pair to encapsulate the
    shared secret. ML-KEM KMS keys have a KeySpec value of ML_KEM_512, ML_KEM_768, or ML_KEM_1024 and a KeyUsage value
    of ENCAPSULATE_DECAPSULATE. To find the KeySpec and KeyUsage of a KMS key, use the DescribeKey operation. To specify
    a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with "alias/". To
    specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN. For example:
    Key ID: 1234abcd-12ab-34cd-5"""

    encapsulation_algorithm: Literal["ML_KEM"] = Field(default="ML_KEM", alias="EncapsulationAlgorithm")
    """Specifies the key encapsulation algorithm used to generate the shared secret and its encapsulated form. The only
    valid value is ML_KEM."""

    grant_tokens: Optional[list[str]] = Field(default=UNSET, alias="GrantTokens")
    """A list of grant tokens. Use a grant token when your permission to call this operation comes from a new grant that
    has not yet achieved eventual consistency. For more information, see Grant token and Using a grant token in the Key
    Management Service Developer Guide."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks if your request will succeed. DryRun is an optional parameter. To learn more about how to use this
    parameter, see Testing your permissions in the Key Management Service Developer Guide."""


class EncapsulateRequestDict(TypedDict):
    key_id: str
    encapsulation_algorithm: Literal["ML_KEM"]
    grant_tokens: NotRequired[list[str]]
    dry_run: NotRequired[bool]
