"""Occupations (Ocupacoes/CBO) domain."""

from __future__ import annotations

import re
from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from canonika.client import HttpClient


class Occupations:
    def __init__(self, http: HttpClient):
        self._http = http

    def search(self, query: str, *, limit: int = 10, offset: int = 0) -> dict[str, Any]:
        """Busca semantica de ocupacoes/CBO."""
        return self._http.get("/v1/occupations/search", {"q": query, "limit": limit, "offset": offset})

    def autocomplete(self, query: str, *, limit: int = 5) -> list[dict[str, Any]]:
        """Autocomplete de ocupacoes por titulo."""
        return self._http.get("/v1/occupations/autocomplete", {"q": query, "limit": limit})

    def enrich(self, cbo: str) -> dict[str, Any]:
        """Retorna dados completos de uma ocupacao pelo CBO."""
        clean = re.sub(r"\D", "", cbo)
        return self._http.get(f"/v1/occupations/{clean}")
