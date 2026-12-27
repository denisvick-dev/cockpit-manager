# -*- coding: utf-8 -*-
"""
Texto seguro: DBs e saves chegam de outras pessoas.

O editor de DBs permite baixar, compartilhar e **carregar o `.json` de outro
criador**, e a tela de save aceita o arquivo de quem quer que seja. Parte desses
textos (nome de equipe, piloto, GP, fornecedor) é renderizada dentro de blocos
HTML montados pelo próprio jogo (`st.markdown(..., unsafe_allow_html=True)`),
então um nome como `<img src=x onerror=...>` executaria script no navegador de
quem importou.

Duas camadas, propositalmente separadas:

- **`texto_seguro()`** — na ENTRADA de dados (validação de DB e migração de
  save). Remove marcações e caracteres de controle mantendo o texto literal.
  Não converte `&` em entidade: o mesmo texto aparece em `selectbox`,
  `st.caption` e dataframes, onde `&amp;` seria lixo visual.
- **`esc()`** — na SAÍDA, quando o texto entra num HTML montado pelo código
  (bandeiras, chips, cartões). Defesa em profundidade: mesmo um texto que já
  passou pela entrada é escapado de novo no ponto de render.

`cor_segura()` cobre o mesmo problema no CSS: a cor da equipe vai dentro de
`style="background:..."`, e um valor arbitrário ali injeta atributos/estilo.
"""

from __future__ import annotations

import re

LIMITE_PADRAO = 120

# caracteres de controle (mantém \n e \t, que são legíveis em texto)
_RE_CONTROLE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
_RE_ESPACOS = re.compile(r"\s+")
_RE_COR_HEX = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")


def esc(valor) -> str:
    """Escapa para HTML (contexto de `st.markdown` com `unsafe_allow_html`)."""
    import html

    return html.escape("" if valor is None else str(valor), quote=True)


def texto_seguro(valor, limite: int = LIMITE_PADRAO) -> str:
    """Texto literal sem marcações: seguro para qualquer forma de exibição.

    Remove `<` e `>` (nomes de equipe/piloto/GP nunca precisam deles) e
    caracteres de controle, normaliza espaços e limita o tamanho. `&` é
    preservado de propósito — ver o docstring do módulo.
    """
    texto = "" if valor is None else str(valor)
    texto = _RE_CONTROLE.sub("", texto)
    texto = texto.replace("<", "").replace(">", "")
    texto = _RE_ESPACOS.sub(" ", texto).strip()
    return texto[:limite]


def cor_segura(valor, padrao: str = "#3366FF") -> str:
    """Cor CSS aceita: só hex (`#RGB`, `#RRGGBB`, `#RRGGBBAA`)."""
    cor = ("" if valor is None else str(valor)).strip()
    if _RE_COR_HEX.match(cor):
        return cor
    return padrao


def sanitizar_campos(dicionario: dict, campos, limite: int = LIMITE_PADRAO) -> dict:
    """Aplica `texto_seguro()` nos campos de texto de um dict, no lugar.

    Campos ausentes ou vazios são ignorados (o chamador decide o padrão).
    """
    if not isinstance(dicionario, dict):
        return dicionario
    for campo in campos:
        if campo in dicionario and dicionario[campo] is not None:
            dicionario[campo] = texto_seguro(dicionario[campo], limite)
    return dicionario
