"""DBs pessoais em disco (pasta minhas_dbs/), na raiz de dados do jogo."""

import json
from pathlib import Path

from disco import gravar_atomico, raiz_dados

from ._base import slugificar
from .validacao import validar_e_normalizar


# =====================================================================
#  DBs personalizadas salvas em disco (pasta minhas_dbs/)
# =====================================================================
def pasta_dbs(criar: bool = False) -> Path:
    """Pasta das DBs pessoais (na raiz de dados, como os saves)."""
    pasta = Path(raiz_dados(criar=criar)) / "minhas_dbs"
    if criar:
        pasta.mkdir(parents=True, exist_ok=True)
    return pasta


def carregar_dbs_personalizadas():
    saida, problemas = {}, []
    try:
        pasta = pasta_dbs()
        if pasta.exists():
            for arq in sorted(pasta.glob("*.json")):
                try:
                    dados, erros, _ = validar_e_normalizar(json.loads(arq.read_text(encoding="utf-8")))
                    if dados:
                        saida[f"custom:{arq.stem}"] = dados
                    else:
                        problemas.append(f"{arq.name}: {'; '.join(erros)}")
                except Exception as e:
                    problemas.append(f"{arq.name}: {e}")
    except Exception as e:
        # pasta ilegível/sumindo: as DBs embutidas continuam valendo, mas o
        # jogador precisa saber por que as pessoais não apareceram
        problemas.append(f"pasta de DBs pessoais: {e}")
    return saida, problemas


def salvar_db_personalizada(db_dados):
    """Salva em minhas_dbs/<id>.json. Retorna (ok, caminho_ou_erro)."""
    try:
        caminho = pasta_dbs(criar=True) / f"{slugificar(db_dados['meta'].get('id') or db_dados['meta']['nome'])}.json"
        gravar_atomico(str(caminho), json.dumps(db_dados, ensure_ascii=False, indent=1))
        return True, str(caminho)
    except Exception as e:
        return False, str(e)
