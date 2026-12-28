"""
Smoke test das DBs embutidas: valida, cria um jogo, simula a 1ª etapa
e vira a temporada de cada DB.

Uso:  python tools/smoke_test_dbs.py

A checagem de cada DB vive em `checar_db()` para que `tests/test_smoke_dbs.py`
rode o mesmo percurso sob o pytest — assim a cobertura das DBs históricas
(1.300+ linhas de dados) conta de verdade, em vez de ficar num script à parte.
"""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import dbs
import simulacao as sim


def banco_de_dbs():
    """(chave, db) de todas as DBs embutidas + as temporadas históricas restantes."""
    itens = list(dbs.dbs_embutidas().items())
    itens.extend(
        (f"hist_{ano}", dbs.db_f1_historica(ano))
        for ano in dbs.HIST_ANOS
        if ano != 1950  # a de 1950 já vem embutida
    )
    return itens


def checar_db(chave, db_dados):
    """Sobe um jogo inteiro nesta DB.

    Devolve `(falhas, info)`: `falhas` vazia significa que a DB passou, e `info`
    traz os detalhes para o relatório do CLI (campeões, jovem gerado, ano).
    """
    falhas, info = [], {}
    nome = db_dados["meta"]["nome"]
    norm, erros, avisos = dbs.validar_e_normalizar(db_dados)
    falhas += [f"[{chave}] {nome}: {e}" for e in erros]
    info["avisos"] = avisos
    if norm is None:
        return (falhas or [f"[{chave}] {nome}: normalização devolveu None"]), info
    try:
        ano_jogo = int(norm["meta"].get("ano", 2026))
        g = sim.criar_novo_jogo(
            norm["equipes"][0]["id"], ano_jogo, True, 0.5, db_dados=norm, qtd_pilotos=dbs.grid_natural(norm)
        )
        # pré-contrato: fecha na hora e é consumido na virada
        livres = [p for p in norm["pilotos"] if p["papel"] == "livre"]
        if livres:
            eqj = sim.equipe(g, g["equipe_jogador"])
            taxa = sim.taxa_sinal(400)
            if eqj["caixa"] >= taxa / 1000.0:
                ok, msg = sim.pre_contratar_piloto(g, livres[0]["id"], "P1", 400, 2)
                if not ok:
                    falhas.append(f"[{chave}] pré-contrato: {msg}")
                elif g["contratos_proxima"].get(livres[0]["id"], {}).get("sinal") != taxa:
                    falhas.append(f"[{chave}] pré-contrato não gravado com sinal")
        et = g["calendario"][0]
        grid = sim.simular_classificacao(g, et, False)
        estr = {p["id"]: {"pneu": "Médio", "paradas": 2, "ritmo": "Normal"} for p in sim.titulares(g)}
        res, ev = sim.simular_corrida(g, et, grid, estr, False, sprint=bool(et["sprint"]))
        sim.aplicar_resultado(g, et, grid, res, False, sprint=bool(et["sprint"]), eventos=ev)
        if et["sprint"] and g["rodada"] == 0:
            g["rodada"] += 1
        r = sim.virar_temporada(g)
        jovem = sim._gerar_jovem(g, random.Random(7))
        info.update(
            ano_jogo=ano_jogo,
            ano_novo=g["ano"],
            jovem=jovem.get("nome", "-"),
            campeao_pilotos=r.get("campeao_pilotos", "-"),
            campea_construtores=r.get("campea_construtores", "-"),
        )
        if not jovem.get("nome"):
            falhas.append(f"[{chave}] jovem gerado sem nome")
        if not r.get("campeao_pilotos"):
            falhas.append(f"[{chave}] virada de temporada sem campeão")
    except Exception as exc:
        falhas.append(f"[{chave}] {nome}: {type(exc).__name__}: {exc}")
    return falhas, info


def main():
    falhas = []
    for chave, db_dados in banco_de_dbs():
        meta = db_dados["meta"]
        print(
            f"[{chave}] {meta['nome']} — {len(db_dados['equipes'])} equipes / "
            f"{len(db_dados['pilotos'])} pilotos / grid {dbs.grid_natural(db_dados)} "
            f"(máx {dbs.grid_maximo(db_dados)}) / {len(db_dados['calendario'])} etapas"
        )
        falhas_db, info = checar_db(chave, db_dados)
        falhas += falhas_db
        for a in info.get("avisos", []):
            print("   aviso:", a)
        if falhas_db:
            for f in falhas_db:
                print("   ERRO:", f)
        else:
            print(
                f"   jogo OK — temporada {info['ano_novo']} | novo jovem: {info['jovem']} | "
                f"campeões {info['ano_jogo']}: {info['campeao_pilotos']} / {info['campea_construtores']}"
            )
    print("FALHAS:", len(falhas))
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
