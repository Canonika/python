"""Companies (Empresas/CNPJ) domain."""

from __future__ import annotations

import re
from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from canonika.client import HttpClient


def _clean_cnpj(cnpj: str) -> str:
    return re.sub(r"\D", "", cnpj)


class Companies:
    def __init__(self, http: HttpClient):
        self._http = http

    def search(self, query: str, *, limit: int = 10, offset: int = 0) -> dict[str, Any]:
        """Busca semantica de empresas. Aceita linguagem natural."""
        return self._http.get("/v1/companies/search", {"q": query, "limit": limit, "offset": offset})

    def autocomplete(self, query: str, *, limit: int = 5) -> list[dict[str, Any]]:
        """Autocomplete por nome, razao social ou CNPJ parcial."""
        return self._http.get("/v1/companies/autocomplete", {"q": query, "limit": limit})

    def enrich(self, cnpj: str) -> dict[str, Any]:
        """Retorna dados completos de uma empresa. Aceita CNPJ com ou sem formatacao."""
        return self._http.get(f"/v1/companies/{_clean_cnpj(cnpj)}")

    def validate(self, cnpj: str) -> dict[str, Any]:
        """Valida se um CNPJ existe e esta ativo."""
        return self._http.get(f"/v1/companies/{_clean_cnpj(cnpj)}/validate")

    def normalize(self, inputs: list[dict[str, str]]) -> list[dict[str, Any]]:
        """Normaliza um batch de registros contra a base canonica."""
        return self._http.post("/v1/companies/normalize", {"inputs": inputs})
