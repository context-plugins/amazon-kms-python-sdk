from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.alias import Alias
from .apis.cryptographic_operations import CryptographicOperations
from .apis.custom_key_store import CustomKeyStore
from .apis.grant import Grant
from .apis.key_policy import KeyPolicy
from .apis.key_rotation import KeyRotation
from .apis.keys import Keys
from .apis.operations import Operations
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonKmsClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonKmsClient(BaseAmazonKmsClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonKmsClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_KMS_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def alias(self) -> Alias:
        return Alias(self._raw_client, self._server, self._auth)

    @cached_property
    def cryptographic_operations(self) -> CryptographicOperations:
        return CryptographicOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_key_store(self) -> CustomKeyStore:
        return CustomKeyStore(self._raw_client, self._server, self._auth)

    @cached_property
    def grant(self) -> Grant:
        return Grant(self._raw_client, self._server, self._auth)

    @cached_property
    def key_policy(self) -> KeyPolicy:
        return KeyPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def key_rotation(self) -> KeyRotation:
        return KeyRotation(self._raw_client, self._server, self._auth)

    @cached_property
    def keys(self) -> Keys:
        return Keys(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonKmsClient
