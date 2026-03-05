"""Main Canonika client."""

from __future__ import annotations

import re
from typing import Any

import httpx

from canonika.errors import (
    AuthenticationError,
    CanonikaError,
    NetworkError,
    RateLimitError,
)
from canonika.domains.companies import Companies
from canonika.domains.addresses import Addresses
from canonika.domains.products import Products
from canonika.domains.occupations import Occupations
from canonika.domains.banks import Banks
from canonika.domains.fiscal import Fiscal

DEFAULT_BASE_URL = "https://api.canonika.com.br"
DEFAULT_TIMEOUT = 10.0


class HttpClient:
    """Internal HTTP client for the Canonika API."""

    def __init__(self, api_key: str, base_url: str, timeout: float):
        self._base_url = base_url.rstrip("/")
        self._client = httpx.Client(
            base_url=self._base_url,
            headers={
                "X-API-Key": api_key,
                "Content-Type": "application/json",
                "User-Agent": "canonika-python/0.1.0",
            },
            timeout=timeout,
        )

    def get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        cleaned = {k: v for k, v in (params or {}).items() if v is not None}
        try:
            response = self._client.get(path, params=cleaned)
        except httpx.ConnectError as e:
            raise NetworkError(str(e)) from e

        self._handle_error(response)
        return response.json()

    def post(self, path: str, json: Any = None) -> Any:
        try:
            response = self._client.post(path, json=json)
        except httpx.ConnectError as e:
            raise NetworkError(str(e)) from e

        self._handle_error(response)
        return response.json()

    def _handle_error(self, response: httpx.Response) -> None:
        if response.is_success:
            return

        if response.status_code == 401:
            raise AuthenticationError()

        if response.status_code == 429:
            retry = int(response.headers.get("Retry-After", "60"))
            raise RateLimitError(retry)

        try:
            body = response.json()
            msg = body.get("message", response.text)
        except Exception:
            msg = response.text

        raise CanonikaError(msg, status=response.status_code)

    def close(self) -> None:
        self._client.close()


class Canonika:
    """SDK oficial da Canonika - Dados canonicos do Brasil.

    Example::

        from canonika import Canonika

        cnk = Canonika("cnk_seu_token")

        # Busca semantica
        results = cnk.companies.search("pizzaria delivery zona sul SP")

        # Enriquecer CNPJ
        empresa = cnk.companies.enrich("12.345.678/0001-90")

        # Autocomplete de CEP
        enderecos = cnk.addresses.autocomplete("Av Paulist")
    """

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
    ):
        if not api_key:
            raise ValueError("API key obrigatoria. Gere sua chave em https://app.canonika.com.br")

        self._http = HttpClient(api_key, base_url, timeout)

        self.companies = Companies(self._http)
        self.addresses = Addresses(self._http)
        self.products = Products(self._http)
        self.occupations = Occupations(self._http)
        self.banks = Banks(self._http)
        self.fiscal = Fiscal(self._http)

    def close(self) -> None:
        """Close the underlying HTTP client."""
        self._http.close()

    def __enter__(self) -> Canonika:
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()
