"""Banks (Bancos/ISPB) domain."""

from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from canonika.client import HttpClient


class Banks:
    def __init__(self, http: HttpClient):
        self._http = http

    def autocomplete(self, query: str, *, limit: int = 5) -> list[dict[str, Any]]:
        """Autocomplete de instituicoes financeiras."""
        return self._http.get("/v1/banks/autocomplete", {"q": query, "limit": limit})

    def enrich(self, ispb: str) -> dict[str, Any]:
        """Retorna dados completos pelo ISPB."""
        return self._http.get(f"/v1/banks/{ispb}")

    def find_by_compe(self, compe: str) -> dict[str, Any]:
        """Busca banco pelo codigo COMPE (3 digitos)."""
        return self._http.get(f"/v1/banks/compe/{compe}")
