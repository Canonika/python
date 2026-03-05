"""Addresses (Enderecos/CEP) domain."""

from __future__ import annotations

import re
from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from canonika.client import HttpClient


class Addresses:
    def __init__(self, http: HttpClient):
        self._http = http

    def autocomplete(self, query: str, *, limit: int = 5) -> list[dict[str, Any]]:
        """Autocomplete de enderecos por CEP ou logradouro."""
        return self._http.get("/v1/addresses/autocomplete", {"q": query, "limit": limit})

    def enrich(self, cep: str) -> dict[str, Any]:
        """Retorna dados completos de um CEP."""
        clean = re.sub(r"\D", "", cep)
        return self._http.get(f"/v1/addresses/{clean}")

    def validate(self, cep: str) -> dict[str, Any]:
        """Valida se um CEP existe."""
        clean = re.sub(r"\D", "", cep)
        return self._http.get(f"/v1/addresses/{clean}/validate")
