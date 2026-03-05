"""Polars integration for batch enrichment."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import polars as pl
    from canonika.client import Canonika


def enrich_dataframe(
    client: Canonika,
    df: pl.DataFrame,
    cnpj_column: str = "cnpj",
    *,
    columns: list[str] | None = None,
) -> pl.DataFrame:
    """Enrich a Polars DataFrame with Canonika company data.

    Args:
        client: Canonika client instance.
        df: Input DataFrame with a CNPJ column.
        cnpj_column: Name of the column containing CNPJs.
        columns: Which fields to add. Default: razao_social, situacao_cadastral, cnae, municipio, uf.

    Returns:
        DataFrame with additional columns from Canonika.

    Example::

        import polars as pl
        from canonika import Canonika
        from canonika.extras.polars import enrich_dataframe

        cnk = Canonika("cnk_seu_token")
        df = pl.read_csv("clientes.csv")
        enriched = enrich_dataframe(cnk, df, cnpj_column="cnpj")
    """
    import polars as pl
    import re

    default_cols = columns or ["razao_social", "situacao_cadastral", "cnae_codigo", "municipio", "uf"]

    enriched_rows = []
    for cnpj in df[cnpj_column].to_list():
        clean = re.sub(r"\D", "", str(cnpj)) if cnpj else ""
        if len(clean) != 14:
            enriched_rows.append({col: None for col in default_cols})
            continue

        try:
            data = client.companies.enrich(clean)
            row = {}
            for col in default_cols:
                if col == "cnae_codigo":
                    row[col] = data.get("cnae_principal", {}).get("codigo")
                elif col == "cnae_descricao":
                    row[col] = data.get("cnae_principal", {}).get("descricao")
                elif col in ("municipio", "uf", "cep", "logradouro", "bairro"):
                    row[col] = data.get("endereco", {}).get(col)
                else:
                    row[col] = data.get(col)
            enriched_rows.append(row)
        except Exception:
            enriched_rows.append({col: None for col in default_cols})

    enriched_df = pl.DataFrame(enriched_rows)
    return pl.concat([df, enriched_df], how="horizontal")
