"""Products (Produtos/NCM) domain."""

from __future__ import annotations

import re
from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from canonika.client import HttpClient


class Products:
    def __init__(self, http: HttpClient):
        self._http = http

    def search(self, query: str, *, limit: int = 10, offset: int = 0) -> dict[str, Any]:
        """Busca semantica de produtos/NCM."""
        return self._http.get("/v1/products/search", {"q": query, "limit": limit, "offset": offset})

    def autocomplete(self, query: str, *, limit: int = 5) -> list[dict[str, Any]]:
        """Autocomplete de NCM por descricao."""
        return self._http.get("/v1/products/autocomplete", {"q": query, "limit": limit})

    def enrich(self, ncm: str) -> dict[str, Any]:
        """Retorna dados completos de um NCM."""
        clean = re.sub(r"\D", "", ncm)
        return self._http.get(f"/v1/products/{clean}")

    def classify(self, description: str) -> dict[str, Any]:
        """Classifica uma descricao de produto e sugere o NCM."""
        return self._http.post("/v1/products/classify", {"description": description})
