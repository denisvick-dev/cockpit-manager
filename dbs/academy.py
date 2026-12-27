"""F1 Academy 2026: 18 Tatuus idênticos no grid real, com a regra das duas temporadas."""

import copy

import dados2026 as _f1

from ._base import _equipe, _etapa, _fornecedor, _piloto


# =====================================================================
#  DB F1 ACADEMY 2026 (base feminina F4 — grade real de 2026)
# =====================================================================
def db_f1_academy_2026():
    def E(nome, pais, bf, cor, nivel, caixa, prest, inv, completo=None, titulos=0):
        return _equipe(
            nome,
            pais,
            bf,
            cor,
            "tatuus_f4",
            nivel,
            caixa,
            prest,
            inv,
            nome_completo=completo or nome,
            titulos=titulos,
            conf=90,
        )

    equipes = [
        E("Prema Racing", "Itália", "🇮🇹", "#D81B21", 80, 30, 78, 750, titulos=3),
        E("ART Grand Prix", "França", "🇫🇷", "#1E3A8A", 78, 26, 74, 700),
        E("Campos Racing", "Espanha", "🇪🇸", "#0F8FE9", 77, 24, 70, 680),
        E("MP Motorsport", "Países Baixos", "🇳🇱", "#FF7A00", 76, 22, 68, 650),
        E("Rodin Motorsport", "Nova Zelândia", "🇳🇿", "#1FA97B", 75, 20, 64, 620),
        E("Hitech", "Reino Unido", "🇬🇧", "#7C8794", 74, 18, 62, 600),
    ]
    P = lambda *a, **k: _piloto(*a, **k, contrato=2)
    pilotos = [
        # MP Motorsport
        P("Nina Gademan", "GAD", 3, "Países Baixos", "🇳🇱", 18, "mp_motorsport", "P1", 75, 81, potencial=91),
        P("Alba Hurup Larsen", "LAR", 12, "Dinamarca", "🇩🇰", 19, "mp_motorsport", "P2", 60, 80, potencial=90),
        P("Esmee Kosterman", "KOS", 32, "Países Baixos", "🇳🇱", 19, "mp_motorsport", "P3", 45, 76, potencial=87),
        # Campos Racing
        P(
            "Alisha Palmowski",
            "PAL",
            21,
            "Reino Unido",
            "🇬🇧",
            20,
            "campos_racing",
            "P1",
            85,
            84,
            potencial=94,
            velocidade=87,
        ),
        P(
            "Rafaela Ferreira",
            "FER",
            18,
            "Brasil",
            "🇧🇷",
            18,
            "campos_racing",
            "P2",
            65,
            83,
            potencial=93,
            ultrapassagem=86,
        ),
        P("Megan Bruce", "BRU", 4, "Reino Unido", "🇬🇧", 19, "campos_racing", "P3", 45, 77, potencial=88),
        # Rodin Motorsport
        P("Ella Lloyd", "LLO", 20, "Reino Unido", "🇬🇧", 19, "rodin_motorsport", "P1", 75, 82, potencial=92),
        P("Emma Felbermayr", "FEL", 5, "Áustria", "🇦🇹", 21, "rodin_motorsport", "P2", 60, 79, potencial=88),
        P("Ella Stevens", "STE", 28, "Reino Unido", "🇬🇧", 18, "rodin_motorsport", "P3", 40, 76, potencial=88),
        # Prema Racing
        P("Payton Westcott", "WES", 9, "Estados Unidos", "🇺🇸", 21, "prema_racing", "P1", 75, 79, potencial=89),
        P("Mathilda Paatz", "PAZ", 8, "Alemanha", "🇩🇪", 20, "prema_racing", "P2", 60, 78, potencial=88),
        P("Natalia Granada", "GRA", 19, "Espanha", "🇪🇸", 18, "prema_racing", "P3", 45, 77, potencial=90),
        # ART Grand Prix
        P("Kaylee Countryman", "COU", 91, "Estados Unidos", "🇺🇸", 21, "art_grand_prix", "P1", 70, 80, potencial=90),
        P("Jade Jacquet", "JAC", 95, "França", "🇫🇷", 19, "art_grand_prix", "P2", 55, 78, potencial=89),
        P("Lisa Billard", "BIL", 14, "França", "🇫🇷", 19, "art_grand_prix", "P3", 45, 77, potencial=88),
        # Hitech
        P("Ava Dobson", "DOB", 55, "Estados Unidos", "🇺🇸", 19, "hitech", "P1", 70, 76, potencial=87),
        P("Rachel Robertson", "ROB", 56, "Reino Unido", "🇬🇧", 20, "hitech", "P2", 55, 77, potencial=87),
        P("Chiara Bättig", "BAT", 6, "Suíça", "🇨🇭", 18, "hitech", "P3", 40, 75, potencial=88),
        # mercado / formandas (a regra de 2 temporadas esvazia o grid a cada virada)
        P("Doriane Pin", "PIN", 7, "França", "🇫🇷", 21, None, "livre", 120, 86, potencial=93, concentracao=89),
        P("Abbi Pulling", "PUL", 47, "Reino Unido", "🇬🇧", 22, None, "livre", 110, 85, potencial=91, acerto=88),
        P("Maya Weug", "WEU", 64, "Países Baixos", "🇳🇱", 22, None, "livre", 100, 84, potencial=92),
    ]
    motores = [
        _fornecedor(
            "Tatuus T421 (Autotecnica)",
            85,
            90,
            4.0,
            "Chassi único da F1 Academy: monoposto F4 turbo de 165 cv — mesma carroceria para todo mundo.",
        ),
    ]
    motores[0]["id"] = "tatuus_f4"
    calendario = [
        _etapa("GP da China", "Xangai", "China", "🇨🇳", 32, "15 mar", 0.55, 0.65, 2.1, 0.30, True),
        _etapa(
            "GP da Arábia Saudita", "Jeddah Corniche", "Arábia Saudita", "🇸🇦", 28, "19 abr", 0.70, 0.60, 1.6, 0.01, True
        ),
        _etapa("GP do Canadá", "Gilles Villeneuve", "Canadá", "🇨🇦", 40, "24 mai", 0.60, 0.65, 1.8, 0.35, True),
        _etapa("GP da Grã-Bretanha", "Silverstone", "Reino Unido", "🇬🇧", 34, "5 jul", 0.55, 0.70, 2.3, 0.40, True),
        _etapa("GP dos Países Baixos", "Zandvoort", "Países Baixos", "🇳🇱", 32, "23 ago", 0.45, 0.40, 2.0, 0.32, True),
        _etapa(
            "GP dos Estados Unidos", "COTA, Austin", "Estados Unidos", "🇺🇸", 36, "25 out", 0.60, 0.65, 2.1, 0.20, True
        ),
        _etapa("GP de Las Vegas", "Las Vegas Strip", "Estados Unidos", "🇺🇸", 32, "21 nov", 0.75, 0.75, 1.7, 0.05, True),
    ]
    # Jeddah foi cancelada em 2026 — opção de calendário completo, como na DB F1
    calendario[1]["cancelavel"] = True
    hall = [
        {
            "nome": "Michèle Mouton",
            "pais": "França",
            "bandeira": "🇫🇷",
            "titulos": 0,
            "vitorias": 4,
            "anos": "1974-1986",
        },
        {
            "nome": "Sabine Schmitz",
            "pais": "Alemanha",
            "bandeira": "🇩🇪",
            "titulos": 0,
            "vitorias": 2,
            "anos": "1988-2021",
        },
        {
            "nome": "Jutta Kleinschmidt",
            "pais": "Alemanha",
            "bandeira": "🇩🇪",
            "titulos": 1,
            "vitorias": 1,
            "anos": "1985-2005",
        },
        {
            "nome": "Desiré Wilson",
            "pais": "África do Sul",
            "bandeira": "🇿🇦",
            "titulos": 0,
            "vitorias": 1,
            "anos": "1978-1989",
        },
        {"nome": "Ellen Lohr", "pais": "Alemanha", "bandeira": "🇩🇪", "titulos": 0, "vitorias": 1, "anos": "1985-2006"},
        {
            "nome": "Maria Teresa de Filippis",
            "pais": "Itália",
            "bandeira": "🇮🇹",
            "titulos": 0,
            "vitorias": 0,
            "anos": "1958-1959",
        },
    ]
    # jovens gerados: as wildcard e graduadas da base feminina
    regens = [
        ("Chiara", "Bättig", "Suíça", "🇨🇭"),
        ("Zoe", "Florescu", "Romênia", "🇷🇴"),
        ("Shi", "Wei", "China", "🇨🇳"),
        ("Alexia", "Danielsson", "Suécia", "🇸🇪"),
        ("Autumn", "Fisher", "Canadá", "🇨🇦"),
        ("Ava", "Bennett", "Reino Unido", "🇬🇧"),
        ("Camille", "Rousseau", "França", "🇫🇷"),
        ("Giulia", "Ferrari", "Itália", "🇮🇹"),
        ("Hannah", "Keller", "Alemanha", "🇩🇪"),
        ("Isabel", "Navarro", "Espanha", "🇪🇸"),
        ("Julia", "Mendes", "Brasil", "🇧🇷"),
        ("Kirsten", "Jansen", "Países Baixos", "🇳🇱"),
        ("Freja", "Nielsen", "Dinamarca", "🇩🇰"),
        ("Erin", "Campbell", "Estados Unidos", "🇺🇸"),
        ("Yuki", "Sato", "Japão", "🇯🇵"),
        ("Mackenzie", "Reid", "Austrália", "🇦🇺"),
        ("Ingrid", "Berg", "Noruega", "🇳🇴"),
        ("Aoife", "Byrne", "Irlanda", "🇮🇪"),
        ("Zeynep", "Yilmaz", "Turquia", "🇹🇷"),
        ("Patrycja", "Nowak", "Polônia", "🇵🇱"),
    ]
    return {
        "meta": {
            "id": "f1_academy_2026",
            "nome": "F1 Academy 2026",
            "categoria": "F1 Academy (F4 feminina)",
            "ano": 2026,
            "descricao": "A base da F1: 18 monopostos Tatuus idênticos, seis equipes do alto escalão júnior e as jovens que querem o grid maior — Xangai, Jeddah, Montreal, Silverstone, Zandvoort, Austin e Las Vegas. Carro igual, talento à mostra.",
            "rotulo_fornecedor": "Chassi",
            "rotulo_corrida2": "Corrida 2",
            "pontos_corrida": list(_f1.PONTOS_CORRIDA),
            "pontos_corrida2": list(_f1.PONTOS_SPRINT),
            "importancia_carro_sugerida": 0.45,
            "fator_pontos_bonus": 0.7,
            "pontua_abandono": False,
        },
        "equipes": equipes,
        "pilotos": pilotos,
        "motores": motores,
        "calendario": calendario,
        "hall_da_fama": hall,
        "patrocinadores": copy.deepcopy(_f1.PATROCINADORES),
        "regen_nomes": regens,
    }
