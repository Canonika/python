"""Fiscal (CFOP/CST) domain."""

from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from canonika.client import HttpClient


class Fiscal:
    def __init__(self, http: HttpClient):
        self._http = http

    def search(self, query: str, *, limit: int = 10, offset: int = 0) -> dict[str, Any]:
        """Busca semantica de codigos fiscais (CFOP, CST, CSOSN)."""
        return self._http.get("/v1/fiscal/search", {"q": query, "limit": limit, "offset": offset})

    def autocomplete(self, query: str, *, limit: int = 5) -> list[dict[str, Any]]:
        """Autocomplete de codigos fiscais."""
        return self._http.get("/v1/fiscal/autocomplete", {"q": query, "limit": limit})

    def enrich(self, code: str) -> dict[str, Any]:
        """Retorna detalhes de um codigo fiscal."""
        return self._http.get(f"/v1/fiscal/{code}")
