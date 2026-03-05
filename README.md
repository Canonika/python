# canonika

> SDK oficial Python da Canonika - Dados canonicos do Brasil.

[![PyPI](https://img.shields.io/pypi/v/canonika.svg)](https://pypi.org/project/canonika/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

## Instalacao

```bash
pip install canonika
```

Com suporte a Polars:

```bash
pip install canonika[polars]
```

## Quickstart

```python
from canonika import Canonika

cnk = Canonika("cnk_seu_token")

# Busca semantica
results = cnk.companies.search("pizzaria delivery zona sul SP")

# Enriquecer CNPJ
empresa = cnk.companies.enrich("12.345.678/0001-90")

# Autocomplete de CEP
enderecos = cnk.addresses.autocomplete("Av Paulist")

# Classificar produto
ncm = cnk.products.classify("camiseta algodao masculina")
```

## Dominios

```python
cnk.companies.search(query)       # Busca semantica
cnk.companies.autocomplete(query) # Autocomplete
cnk.companies.enrich(cnpj)        # Dados completos
cnk.companies.validate(cnpj)      # Validacao
cnk.companies.normalize(inputs)   # Normalizacao batch

cnk.addresses.autocomplete(query)
cnk.addresses.enrich(cep)
cnk.addresses.validate(cep)

cnk.products.search(query)
cnk.products.autocomplete(query)
cnk.products.enrich(ncm)
cnk.products.classify(description)

cnk.occupations.search(query)
cnk.occupations.autocomplete(query)
cnk.occupations.enrich(cbo)

cnk.banks.autocomplete(query)
cnk.banks.enrich(ispb)
cnk.banks.find_by_compe(compe)

cnk.fiscal.search(query)
cnk.fiscal.autocomplete(query)
cnk.fiscal.enrich(code)
```

## Integracao com Polars

```python
import polars as pl
from canonika import Canonika
from canonika.extras.polars import enrich_dataframe

cnk = Canonika("cnk_seu_token")
df = pl.read_csv("clientes.csv")

# Enriquece DataFrame inteiro
enriched = enrich_dataframe(cnk, df, cnpj_column="cnpj")
# Adiciona: razao_social, situacao_cadastral, cnae_codigo, municipio, uf
```

## Tratamento de erros

```python
from canonika import Canonika, AuthenticationError, RateLimitError, CanonikaError

try:
    empresa = cnk.companies.enrich("00000000000000")
except AuthenticationError:
    print("API key invalida")
except RateLimitError as e:
    print(f"Limite excedido. Retry em {e.retry_after}s")
except CanonikaError as e:
    print(f"Erro {e.status}: {e}")
```

## Context manager

```python
with Canonika("cnk_seu_token") as cnk:
    empresa = cnk.companies.enrich("12345678000190")
```

## Outros SDKs

- [@canonika/js](https://github.com/canonika/js) — SDK JavaScript/TypeScript
- [@canonika/react](https://github.com/canonika/react) — Componentes React
- [@canonika/vue](https://github.com/canonika/vue) — Componentes Vue
- [@canonika/widget](https://github.com/canonika/widget) — Widget vanilla JS

## Licenca

[MIT](./LICENSE)
