"""Pontuações das categorias: as tabelas de pontos de cada DB embutida e os presets que o editor oferece."""

import dados2026 as _f1


# --------------------------------------------------------------- pontuações
PONTOS_INDY = [50, 40, 35, 32, 30, 28, 26, 24, 22, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6] + [5] * 16
PONTOS_STOCK_PRINCIPAL = [
    80,
    74,
    69,
    64,
    59,
    55,
    51,
    47,
    43,
    40,
    37,
    34,
    31,
    28,
    25,
    22,
    19,
    17,
    15,
    13,
    12,
    11,
    10,
    9,
    8,
    7,
    6,
    5,
    4,
    3,
]
PONTOS_STOCK_SPRINT = [
    55,
    50,
    46,
    42,
    38,
    36,
    34,
    32,
    30,
    28,
    26,
    24,
    22,
    20,
    18,
    16,
    14,
    13,
    12,
    11,
    10,
    9,
    8,
    7,
    6,
    5,
    4,
    3,
    2,
    1,
]
PONTOS_DTM = [25, 20, 16, 13, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

PRESETS_PONTUACAO = {
    "F1 (25-18-15…)": (_f1.PONTOS_CORRIDA, _f1.PONTOS_SPRINT),
    "Indy (50-40-35…, todos pontuam)": (PONTOS_INDY, PONTOS_INDY),
    "Stock Car (80 principal / 55 sprint)": (PONTOS_STOCK_PRINCIPAL, PONTOS_STOCK_SPRINT),
    "DTM (25-20-16… top 15, 2 corridas iguais)": (PONTOS_DTM, PONTOS_DTM),
}
