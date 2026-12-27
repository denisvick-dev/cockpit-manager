"""Tamanho do grid e o modelo de DB em branco que o editor usa para começar do zero."""

import dados2026 as _f1

from ._base import PAPEIS_TITULARES, _equipe, _etapa, _fallback, _fornecedor, _piloto
from .dtm import db_dtm_2026


def grid_natural(db_dados):
    return sum(1 for p in db_dados["pilotos"] if p.get("papel") in PAPEIS_TITULARES)


def grid_maximo(db_dados):
    return min(len(db_dados["pilotos"]), len(db_dados["equipes"]) * 4)


def modelo_db_vazia():
    base = db_dtm_2026()
    base["meta"] = {
        "id": "minha_db",
        "nome": "Minha Categoria 2027",
        "categoria": "Categoria Personalizada",
        "ano": 2027,
        "descricao": "DB criada no editor do Cockpit Manager.",
        "rotulo_fornecedor": "Motor",
        "rotulo_corrida2": "Sprint",
        "pontos_corrida": list(_f1.PONTOS_CORRIDA),
        "pontos_corrida2": list(_f1.PONTOS_SPRINT),
        "importancia_carro_sugerida": 0.55,
        "fator_pontos_bonus": 1.0,
        "pontua_abandono": False,
    }
    base["equipes"] = [
        _equipe(f"Equipe {i + 1}", "Brasil", "🇧🇷", "#3366FF", "motor_exemplo", 80, 80, 70, 900) for i in range(4)
    ]
    base["motores"] = [_fornecedor("Motor Exemplo", 90, 90, 10.0, "Edite-me!"), _fallback()]
    base["motores"][0]["id"] = "motor_exemplo"
    base["pilotos"] = []
    for i, eq in enumerate(base["equipes"]):
        for j, papel in enumerate(("P1", "P2")):
            base["pilotos"].append(
                _piloto(
                    f"Piloto {i * 2 + j + 1}",
                    f"P{i * 2 + j + 1}",
                    i * 2 + j + 1,
                    "Brasil",
                    "🇧🇷",
                    25,
                    eq["id"],
                    papel,
                    100,
                    82,
                )
            )
    base["pilotos"].append(
        _piloto("Jovem Promissor", "JOV", 99, "Brasil", "🇧🇷", 19, None, "livre", 40, 78, potencial=93)
    )
    base["calendario"] = [
        _etapa("Etapa 1", "Autódromo Exemplo", "Brasil", "🇧🇷", 30, "1 mar", 0.5, 0.5, 2.0, 0.2, False),
        _etapa("Etapa 2", "Circuito Exemplo", "Brasil", "🇧🇷", 28, "15 mar", 0.6, 0.6, 1.8, 0.25, True),
    ]
    base["hall_da_fama"] = []
    return base
