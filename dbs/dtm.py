"""DTM 2026: GT3, duas corridas por etapa."""

import copy

import dados2026 as _f1

from ._base import _equipe, _etapa, _fallback, _fornecedor, _piloto
from ._pontuacao import PONTOS_DTM


# =====================================================================
#  DB DTM 2026
# =====================================================================
def db_dtm_2026():
    equipes = [
        _equipe("Manthey Racing", "Alemanha", "🇩🇪", "#F5D90A", "porsche_gt3", 93, 85, 94, 1100, "PetroMax", titulos=3),
        _equipe("Winward Racing", "Estados Unidos", "🇺🇸", "#C0C0C0", "mercedes_gt3", 91, 82, 90, 1050, "PetroMax"),
        _equipe(
            "Schubert Motorsport", "Alemanha", "🇩🇪", "#1C69D4", "bmw_gt3", 90, 80, 90, 1050, "Banco Vetor", titulos=2
        ),
        _equipe("Landgraf Motorsport", "Alemanha", "🇩🇪", "#00A19B", "mercedes_gt3", 88, 72, 84, 950, "TechNova"),
        _equipe(
            "Grasser Racing",
            "Áustria",
            "🇦🇹",
            "#E87722",
            "lamborghini_gt3",
            88,
            70,
            84,
            920,
            "Energia Volts",
            "Grasser Racing Team",
        ),
        _equipe("Emil Frey Racing", "Suíça", "🇨🇭", "#D22630", "ferrari_gt3", 87, 74, 85, 960, "AeroLine"),
        _equipe(
            "Abt Sportsline", "Alemanha", "🇩🇪", "#888888", "lamborghini_gt3", 86, 78, 88, 980, "Banco Vetor", titulos=5
        ),
        _equipe("Land-Motorsport", "Alemanha", "🇩🇪", "#F5D90A", "porsche_gt3", 85, 60, 78, 800, "Seguros Prisma"),
        _equipe("HRT Ford Performance", "Alemanha", "🇩🇪", "#2E96FF", "ford_gt3", 85, 76, 84, 940, "TechNova"),
        _equipe("Comtoyou Racing", "Bélgica", "🇧🇪", "#00565F", "aston_gt3", 84, 64, 78, 850, "Seguros Prisma"),
        _equipe("Dörr Motorsport", "Alemanha", "🇩🇪", "#FF8000", "mclaren_gt3", 83, 62, 76, 820, "Energia Volts"),
    ]
    P = lambda *a, **k: _piloto(*a, **k)
    pilotos = [
        P("Thomas Preining", "PRE", 91, "Áustria", "🇦🇹", 27, "manthey_racing", "P1", 320, 94, auge=(25, 34)),
        P("Ricardo Feller", "FEL", 90, "Suíça", "🇨🇭", 28, "manthey_racing", "P2", 240, 91),
        P("Maro Engel", "ENG", 80, "Alemanha", "🇩🇪", 40, "winward_racing", "P1", 300, 93, concentracao=96),
        P("Jules Gounon", "GOU", 48, "França", "🇫🇷", 31, "winward_racing", "P2", 220, 89),
        P("Kelvin van der Linde", "VDL", 3, "África do Sul", "🇿🇦", 30, "schubert_motorsport", "P1", 260, 90, chuva=94),
        P("Marco Wittmann", "WIT", 11, "Alemanha", "🇩🇪", 36, "schubert_motorsport", "P2", 260, 89, concentracao=94),
        P("Lucas Auer", "AUE", 22, "Áustria", "🇦🇹", 31, "landgraf_motorsport", "P1", 240, 90),
        P(
            "Tom Kalender",
            "KAL",
            84,
            "Alemanha",
            "🇩🇪",
            18,
            "landgraf_motorsport",
            "P2",
            80,
            82,
            potencial=92,
            auge=(23, 31),
        ),
        P("Mirko Bortolotti", "BOR", 63, "Itália", "🇮🇹", 36, "grasser_racing", "P1", 280, 92),
        P("Maximilian Paul", "PAU", 19, "Alemanha", "🇩🇪", 26, "grasser_racing", "P2", 130, 84),
        P("Matteo Cairoli", "Matteo Cairoli", 14, "Itália", "🇮🇹", 29, "emil_frey_racing", "P1", 200, 87),
        P("Thierry Vermeulen", "VER", 69, "Países Baixos", "🇳🇱", 23, "emil_frey_racing", "P2", 140, 86, potencial=91),
        P("Marco Mapelli", "Marco Mapelli", 10, "Itália", "🇮🇹", 38, "abt_sportsline", "P1", 190, 86, acerto=93),
        P("Luca Engstler", "ENR", 130, "Alemanha", "🇩🇪", 26, "abt_sportsline", "P2", 140, 85),
        P(
            "Bastian Buus",
            "BUU",
            29,
            "Dinamarca",
            "🇩🇰",
            22,
            "land_motorsport",
            "P1",
            150,
            85,
            potencial=92,
            auge=(24, 31),
        ),
        P("Arjun Maini", "Arjun Maini", 36, "Índia", "🇮🇳", 28, "hrt_ford_performance", "P1", 160, 84),
        P(
            "Finn Wiebelhaus",
            "Wiebelhaus",
            64,
            "Alemanha",
            "🇩🇪",
            19,
            "hrt_ford_performance",
            "P2",
            70,
            81,
            potencial=89,
            auge=(23, 31),
        ),
        P("Nicki Thiim", "THI", 7, "Dinamarca", "🇩🇰", 37, "comtoyou_racing", "P1", 200, 88),
        P("Nicolas Baert", "BAE", 8, "Bélgica", "🇧🇪", 24, "comtoyou_racing", "P2", 90, 81, potencial=87),
        P("Timo Glock", "GLO", 16, "Alemanha", "🇩🇪", 44, "dorr_motorsport", "P1", 210, 84, chuva=92, auge=(25, 36)),
        P("Ben Dörr", "DOR", 25, "Alemanha", "🇩🇪", 21, "dorr_motorsport", "P2", 80, 82, potencial=89, auge=(24, 31)),
        # mercado GT
        P("Ayhancan Güven", "GUV", 99, "Turquia", "🇹🇷", 28, None, "livre", 220, 91),
        P("Morris Schuring", "SCH", 92, "Países Baixos", "🇳🇱", 21, None, "livre", 110, 85, potencial=91),
        P("Jordan Pepper", "PEP", 9, "África do Sul", "🇿🇦", 29, None, "livre", 120, 85),
        P("René Rast", "RAS", 33, "Alemanha", "🇩🇪", 39, None, "livre", 230, 89, auge=(25, 35)),
        P("Fabian Schiller", "SCI", 31, "Alemanha", "🇩🇪", 28, None, "livre", 90, 83),
        P("Tim Heinemann", "HEI", 30, "Alemanha", "🇩🇪", 28, None, "livre", 80, 82),
    ]
    motores = [
        _fornecedor("Porsche 911 GT3 R", 95, 91, 13.0, "O GT3 a ser batido — atual campeão com a Manthey."),
        _fornecedor("Mercedes-AMG GT3", 94, 92, 13.0, "Equilíbrio e confiabilidade de Affalterbach."),
        _fornecedor("BMW M4 GT3 Evo", 94, 90, 12.5, "O seis-em-linha biturbo da Schubert."),
        _fornecedor("Ferrari 296 GT3", 93, 89, 12.5, "Refinamento italiano da Emil Frey."),
        _fornecedor("Lamborghini Temerario GT3", 93, 88, 12.0, "O estreante Temerario substituindo o Huracán."),
        _fornecedor("Aston Martin Vantage GT3", 92, 90, 11.5, "Elegância britânica com coração V8 AMG."),
        _fornecedor("McLaren 720S GT3 Evo", 92, 88, 11.5, "Leve, ágil e temperamental — assinatura de Woking."),
        _fornecedor("Ford Mustang GT3", 91, 89, 11.0, "O V8 americano em solo alemão."),
        _fornecedor("Audi R8 LMS Evo II", 90, 89, 10.0, "O veterano V10 — barato e honesto."),
        _fallback("GT3 emprestado do ADAC (compulsório)"),
    ]
    for m, mid in zip(
        motores,
        [
            "porsche_gt3",
            "mercedes_gt3",
            "bmw_gt3",
            "ferrari_gt3",
            "lamborghini_gt3",
            "aston_gt3",
            "mclaren_gt3",
            "ford_gt3",
            "audi_gt3",
            "fia",
        ],
        strict=True,
    ):
        m["id"] = mid
    calendario = [
        _etapa("Red Bull Ring", "Red Bull Ring, Spielberg", "Áustria", "🇦🇹", 40, "26 abr", 0.65, 0.7, 1.8, 0.3, True),
        _etapa("Zandvoort", "Circuito de Zandvoort", "Países Baixos", "🇳🇱", 39, "24 mai", 0.45, 0.35, 2.0, 0.35, True),
        _etapa("Lausitzring", "EuroSpeedway Lausitz", "Alemanha", "🇩🇪", 40, "21 jun", 0.55, 0.55, 1.9, 0.25, True),
        _etapa("Norisring", "Norisring, Nuremberg (rua)", "Alemanha", "🇩🇪", 62, "5 jul", 0.6, 0.55, 1.6, 0.2, True),
        _etapa(
            "Oschersleben", "Motorsport Arena Oschersleben", "Alemanha", "🇩🇪", 42, "26 jul", 0.45, 0.4, 2.0, 0.25, True
        ),
        _etapa("Nürburgring", "Nürburgring (sprint)", "Alemanha", "🇩🇪", 40, "16 ago", 0.5, 0.5, 2.0, 0.4, True),
        _etapa("Sachsenring", "Sachsenring", "Alemanha", "🇩🇪", 45, "13 set", 0.45, 0.4, 2.1, 0.3, True),
        _etapa("Final — Hockenheim", "Hockenheimring", "Alemanha", "🇩🇪", 37, "11 out", 0.6, 0.6, 1.9, 0.3, True),
    ]
    hall = [
        {
            "nome": "Bernd Schneider",
            "pais": "Alemanha",
            "bandeira": "🇩🇪",
            "titulos": 5,
            "vitorias": 43,
            "anos": "1986-2008",
        },
        {
            "nome": "Klaus Ludwig",
            "pais": "Alemanha",
            "bandeira": "🇩🇪",
            "titulos": 3,
            "vitorias": 37,
            "anos": "1985-2000",
        },
        {"nome": "René Rast", "pais": "Alemanha", "bandeira": "🇩🇪", "titulos": 3, "vitorias": 28, "anos": "2012-2025"},
        {
            "nome": "Mattias Ekström",
            "pais": "Suécia",
            "bandeira": "🇸🇪",
            "titulos": 2,
            "vitorias": 25,
            "anos": "2001-2018",
        },
        {
            "nome": "Gary Paffett",
            "pais": "Reino Unido",
            "bandeira": "🇬🇧",
            "titulos": 2,
            "vitorias": 23,
            "anos": "2003-2018",
        },
        {
            "nome": "Marco Wittmann* (em atividade)",
            "pais": "Alemanha",
            "bandeira": "🇩🇪",
            "titulos": 2,
            "vitorias": 19,
            "anos": "2013-",
        },
        {
            "nome": "Bruno Spengler",
            "pais": "Canadá",
            "bandeira": "🇨🇦",
            "titulos": 1,
            "vitorias": 18,
            "anos": "2005-2019",
        },
        {
            "nome": "Thomas Preining* (em atividade)",
            "pais": "Áustria",
            "bandeira": "🇦🇹",
            "titulos": 1,
            "vitorias": 12,
            "anos": "2022-",
        },
    ]
    return {
        "meta": {
            "id": "dtm_2026",
            "nome": "DTM 2026",
            "categoria": "DTM (GT3)",
            "ano": 2026,
            "descricao": "O campeonato alemão de turismo em formato GT3: 8 fins de semana, duas corridas por etapa e 8 montadoras no grid.",
            "rotulo_fornecedor": "Carro GT3",
            "rotulo_corrida2": "Corrida 1",
            "pontos_corrida": list(PONTOS_DTM),
            "pontos_corrida2": list(PONTOS_DTM),
            "importancia_carro_sugerida": 0.50,
            "fator_pontos_bonus": 1.4,
            "pontua_abandono": False,
        },
        "equipes": equipes,
        "pilotos": pilotos,
        "motores": motores,
        "calendario": calendario,
        "hall_da_fama": hall,
        "patrocinadores": copy.deepcopy(_f1.PATROCINADORES),
    }
