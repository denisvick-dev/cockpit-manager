"""
Sistema de DBs (bases de dados) do Cockpit Manager — Edição Streamlit.

Uma DB é um dicionário (serializável em JSON) com:
  meta         -> nome, categoria, ano, pontuação, rótulos
  equipes      -> equipes jogáveis
  pilotos      -> titulares (P1..P4), testes e livres
  motores      -> fornecedores (motores, montadoras, carros GT3...)
  calendario   -> etapas da temporada
  hall_da_fama -> lendas da categoria

DBs embutidas: F1 2026, F1 Academy, F1 Legends, F1 Históricas, Fórmula Indy,
Indy Legends, Stock Car e DTM. Você também pode criar a sua no editor
(aba "Criar / editar DB"), baixá-la em .json e compartilhá-la — igualzinho à
comunidade do CM14!

O pacote é dividido por categoria (`f1_2026`, `indy`, `stock`, `dtm`,
`academy`, `legends`, `historicas`), com os helpers compartilhados em `_base`
e `_pontuacao`, a validação em `validacao` e as DBs pessoais em
`personalizadas`. Tudo que era acessível como `dbs.X` continua acessível.
"""

# só o que era API pública do módulo antigo: os helpers privados (_equipe,
# _piloto, _etapa, _fornecedor, _fallback, _attrs, _unicos) ficam dentro do
# pacote, em dbs/_base.py
from ._base import PAPEIS_TITULARES, slugificar
from ._pontuacao import (
    PONTOS_DTM,
    PONTOS_INDY,
    PONTOS_STOCK_PRINCIPAL,
    PONTOS_STOCK_SPRINT,
    PRESETS_PONTUACAO,
)
from .academy import db_f1_academy_2026
from .dtm import db_dtm_2026
from .f1_2026 import db_f1_2026
from .grade import grid_maximo, grid_natural, modelo_db_vazia
from .historicas import HIST_ANOS, db_f1_historica
from .indy import db_indy_2026, db_indy_legends
from .legends import db_f1_legends
from .personalizadas import carregar_dbs_personalizadas, pasta_dbs, salvar_db_personalizada
from .stock import db_stock_2026
from .validacao import validar_e_normalizar

__all__ = [
    "HIST_ANOS",
    "PAPEIS_TITULARES",
    "PONTOS_DTM",
    "PONTOS_INDY",
    "PONTOS_STOCK_PRINCIPAL",
    "PONTOS_STOCK_SPRINT",
    "PRESETS_PONTUACAO",
    "carregar_dbs_personalizadas",
    "db_dtm_2026",
    "db_f1_2026",
    "db_f1_academy_2026",
    "db_f1_historica",
    "db_f1_legends",
    "db_indy_2026",
    "db_indy_legends",
    "db_stock_2026",
    "dbs_embutidas",
    "grid_maximo",
    "grid_natural",
    "modelo_db_vazia",
    "pasta_dbs",
    "salvar_db_personalizada",
    "slugificar",
    "validar_e_normalizar",
]


def dbs_embutidas():
    """As 8 DBs que vêm com o jogo (a histórica de 1950 é a âncora do seletor)."""
    return {
        "f1_2026": db_f1_2026(),
        "f1_academy_2026": db_f1_academy_2026(),
        "f1_legends": db_f1_legends(),
        "f1_historicas": db_f1_historica(1950),
        "indy_2026": db_indy_2026(),
        "indy_legends": db_indy_legends(),
        "stock_2026": db_stock_2026(),
        "dtm_2026": db_dtm_2026(),
    }
