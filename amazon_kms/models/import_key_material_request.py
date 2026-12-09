from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.expiration_model_aws_key_management_service_operations_api import (
    ExpirationModelAwsKeyManagementServiceOperationsApiOrStr,
)
from .enums.import_type import ImportTypeOrStr


class ImportKeyMaterialRequest(SdkBaseModel):
    key_id: str = Field(alias="KeyId")
    """The identifier of the KMS key that will be associated with the imported key material. This must be the same KMS
    key specified in the KeyID parameter of the corresponding GetParametersForImport request. The Origin of the KMS key
    must be EXTERNAL and its KeyState must be PendingImport. The KMS key can be a symmetric encryption KMS key, HMAC KMS
    key, asymmetric encryption KMS key, or asymmetric signing KMS key, including a multi-Region key of any supported
    type. You cannot perform this operation on a KMS key in a custom key store, or on a KMS key in a different Amazon
    Web Services account. Specif"""

    import_token: str = Field(alias="ImportToken")
    """The import token that you received in the response to a previous GetParametersForImport request. It must be from
    the same response that contained the public key that you used to encrypt the key material."""

    encrypted_key_material: str = Field(alias="EncryptedKeyMaterial")
    """The encrypted key material to import. The key material must be encrypted under the public wrapping key that
    GetParametersForImport returned, using the wrapping algorithm that you specified in the same GetParametersForImport
    request."""

    valid_to: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidTo")
    """The date and time when the imported key material expires. This parameter is required when the value of the
    ExpirationModel parameter is KEY_MATERIAL_EXPIRES. Otherwise it is not valid. The value of this parameter must be a
    future date and time. The maximum value is 365 days from the request date. When the key material expires, KMS
    deletes the key material from the KMS key. Without its key material, the KMS key is unusable. To use the KMS key in
    cryptographic operations, you must reimport the same key material. You cannot change the ExpirationModel or ValidTo
    values for the current import after"""

    expiration_model: Optional[ExpirationModelAwsKeyManagementServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="ExpirationModel"
    )
    """Specifies whether the key material expires. The default is KEY_MATERIAL_EXPIRES. For help with this choice, see
    Setting an expiration time in the Key Management Service Developer Guide. When the value of ExpirationModel is
    KEY_MATERIAL_EXPIRES, you must specify a value for the ValidTo parameter. When value is
    KEY_MATERIAL_DOES_NOT_EXPIRE, you must omit the ValidTo parameter. You cannot change the ExpirationModel or ValidTo
    values for the current import after the request completes. To change either value, you must reimport the key
    material."""

    import_type: Optional[ImportTypeOrStr] = Field(default=UNSET, alias="ImportType")
    """Indicates whether the key material being imported is previously associated with this KMS key or not. This
    parameter is optional and only usable with symmetric encryption keys. If no key material has ever been imported into
    the KMS key, and this parameter is omitted, the parameter defaults to NEW_KEY_MATERIAL. After the first key material
    is imported, if this parameter is omitted then the parameter defaults to EXISTING_KEY_MATERIAL. For multi-Region
    keys, you must first import new key material into the primary Region key. You should use the NEW_KEY_MATERIAL import
    type when importing key materi"""

    key_material_description: Optional[str] = Field(default=UNSET, alias="KeyMaterialDescription")
    """Description for the key material being imported. This parameter is optional and only usable with symmetric
    encryption keys. If you do not specify a key material description, KMS retains the value you specified when you last
    imported the same key material into this KMS key."""

    key_material_id: Optional[str] = Field(default=UNSET, alias="KeyMaterialId")
    """Identifies the key material being imported. This parameter is optional and only usable with symmetric encryption
    keys. You cannot specify a key material ID with ImportType set to NEW_KEY_MATERIAL. Whenever you import key material
    into a symmetric encryption key, KMS assigns a unique identifier to the key material based on the KMS key ID and the
    imported key material. When you re-import key material with a specified key material ID, KMS: Computes the
    identifier for the key material Matches the computed identifier against the specified key material ID Verifies that
    the key material ID is already"""


class ImportKeyMaterialRequestDict(TypedDict):
    key_id: str
    import_token: str
    encrypted_key_material: str
    valid_to: NotRequired[RFC3339DateTime]
    expiration_model: NotRequired[ExpirationModelAwsKeyManagementServiceOperationsApiOrStr]
    import_type: NotRequired[ImportTypeOrStr]
    key_material_description: NotRequired[str]
    key_material_id: NotRequired[str]
