"""Smoke das DBs embutidas sob o pytest: cada DB tem de subir um jogo inteiro.

O mesmo percurso do `tools/smoke_test_dbs.py` (validar → jogo novo → 1ª
classificação e corrida → virada de temporada → jovem gerado). Rodar aqui faz a
cobertura das temporadas históricas (1.300+ linhas de dados em
`dbs/historicas.py`) contar de verdade, em vez de ficar num script à parte.
"""

import os
import sys

import pytest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if os.path.join(RAIZ, "tools") not in sys.path:
    sys.path.insert(0, os.path.join(RAIZ, "tools"))

import smoke_test_dbs as smoke

_BANCO = smoke.banco_de_dbs()


@pytest.mark.parametrize("chave,db_dados", _BANCO, ids=[chave for chave, _ in _BANCO])
def test_db_sobe_um_jogo_inteiro(chave, db_dados):
    falhas, info = smoke.checar_db(chave, db_dados)

    assert falhas == []
    assert info["ano_novo"] == info["ano_jogo"] + 1
    assert info["campeao_pilotos"] != "-"
    assert info["jovem"] != "-"


def test_banco_cobre_as_8_categorias_e_as_temporadas_historicas():
    chaves = {chave for chave, _ in _BANCO}

    assert {
        "f1_2026",
        "f1_academy_2026",
        "f1_legends",
        "f1_historicas",
        "indy_2026",
        "indy_legends",
        "stock_2026",
        "dtm_2026",
    } <= chaves
    # 1950 vem embutida em f1_historicas; as outras 7 entram pelo seletor de ano
    assert {f"hist_{ano}" for ano in (1960, 1970, 1980, 1990, 2000, 2010, 2020)} <= chaves
