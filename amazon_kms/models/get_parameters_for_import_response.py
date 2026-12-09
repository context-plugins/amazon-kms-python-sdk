from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetParametersForImportResponse(SdkBaseModel):
    key_id: Optional[str] = Field(default=UNSET, alias="KeyId")
    """The Amazon Resource Name (key ARN) of the KMS key to use in a subsequent ImportKeyMaterial request. This is the
    same KMS key specified in the GetParametersForImport request."""

    import_token: Optional[str] = Field(default=UNSET, alias="ImportToken")
    """The import token to send in a subsequent ImportKeyMaterial request."""

    public_key: Optional[str] = Field(default=UNSET, alias="PublicKey")
    """The public key to use to encrypt the key material before importing it with ImportKeyMaterial."""

    parameters_valid_to: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ParametersValidTo")
    """The time at which the import token and public key are no longer valid. After this time, you cannot use them to
    make an ImportKeyMaterial request and you must send another GetParametersForImport request to get new ones."""


class GetParametersForImportResponseDict(TypedDict):
    key_id: NotRequired[str]
    import_token: NotRequired[str]
    public_key: NotRequired[str]
    parameters_valid_to: NotRequired[RFC3339DateTime]
