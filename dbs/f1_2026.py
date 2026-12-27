"""DB F1 2026: 11 equipes, 49 pilotos, 10 motores e o calendário de 24 etapas."""

import copy

import dados2026 as _f1


# =====================================================================
#  DB F1 2026 (a partir de dados2026.py)
# =====================================================================
def db_f1_2026():
    return {
        "meta": {
            "id": "f1_2026",
            "nome": "F1 2026",
            "categoria": "Fórmula 1",
            "ano": 2026,
            "descricao": "A DB clássica: 11 equipes, novo regulamento, Audi e Cadillac estreando, Bortoleto no grid.",
            "rotulo_fornecedor": "Motor",
            "rotulo_corrida2": None,  # F1 com corrida única por fim de semana
            "pontos_corrida": list(_f1.PONTOS_CORRIDA),
            "pontos_corrida2": list(_f1.PONTOS_SPRINT),
            "importancia_carro_sugerida": 0.60,
            "fator_pontos_bonus": 1.0,
            "pontua_abandono": False,
        },
        "equipes": copy.deepcopy(_f1.EQUIPES),
        "pilotos": copy.deepcopy(_f1.PILOTOS),
        "motores": copy.deepcopy(_f1.MOTORES),
        "calendario": copy.deepcopy(_f1.CALENDARIO_2026),
        "hall_da_fama": copy.deepcopy(_f1.HALL_DA_FAMA_INICIAL),
        "patrocinadores": copy.deepcopy(_f1.PATROCINADORES),
    }
