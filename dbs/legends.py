"""F1 Legends: os carros dos sonhos nos circuitos clássicos, com motores de época."""

import copy

import dados2026 as _f1

from ._base import _equipe, _etapa, _fornecedor, _piloto


# =====================================================================
#  DB F1 LEGENDS (o time dos sonhos da Fórmula 1)
# =====================================================================
def db_f1_legends():
    leg = {"auge": (25, 75), "contrato": 12}  # lendas em auge eterno e fiéis ao time
    E = lambda nome, cor, mot, nivel, caixa, prest, inv, titulos, proprio=False, pais="Reino Unido", bf="🇬🇧": _equipe(
        nome, pais, bf, cor, mot, nivel, caixa, prest, inv, titulos=titulos, proprio=proprio, conf=87
    )
    equipes = [
        E("Ferrari", "#E8002D", "ferrari_v12", 92, 150, 98, 1900, 16, True, "Itália", "🇮🇹"),
        E("McLaren", "#FF8000", "cosworth", 91, 140, 95, 1800, 10),
        E("Mercedes", "#27F4D2", "mercedes", 90, 130, 93, 1700, 8, True, "Alemanha", "🇩🇪"),
        E("Lotus", "#C9A227", "climax", 88, 95, 94, 1300, 7, True),
        E("Williams", "#64C4FF", "cosworth", 87, 110, 92, 1400, 9),
        E("Brabham", "#2E5BBC", "repco", 85, 85, 90, 1200, 2, True),
    ]
    P = lambda nome, sig, num, pais, bf, idade, eq, papel, sal, ovr, **k: _piloto(
        nome, sig, num, pais, bf, idade, eq, papel, sal, ovr, **leg, **k
    )
    pilotos = [
        # --- Ferrari
        P(
            "Michael Schumacher",
            "SCH",
            1,
            "Alemanha",
            "🇩🇪",
            37,
            "ferrari",
            "P1",
            1900,
            97,
            velocidade=98,
            concentracao=97,
            ultrapassagem=97,
        ),
        P("Niki Lauda", "LAU", 11, "Áustria", "🇦🇹", 30, "ferrari", "P2", 1200, 94, concentracao=97, acerto=96),
        P("Sebastian Vettel", "VET", 7, "Alemanha", "🇩🇪", 28, "ferrari", "P3", 1200, 93, largada=96),
        P("José Froilán González", "GON", 20, "Argentina", "🇦🇷", 35, "ferrari", "teste", 450, 89),
        # --- McLaren
        P(
            "Ayrton Senna",
            "SEN",
            12,
            "Brasil",
            "🇧🇷",
            31,
            "mclaren",
            "P1",
            1800,
            98,
            chuva=99,
            velocidade=98,
            ultrapassagem=98,
        ),
        P("Alain Prost", "PRO", 2, "França", "🇫🇷", 34, "mclaren", "P2", 1400, 96, concentracao=97, acerto=96),
        P("Mika Häkkinen", "HAK", 8, "Finlândia", "🇫🇮", 30, "mclaren", "P3", 1200, 94, velocidade=97),
        P("Bruce McLaren", "BMC", 21, "Nova Zelândia", "🇳🇿", 30, "mclaren", "teste", 400, 88),
        # --- Mercedes
        P(
            "Juan Manuel Fangio",
            "FAN",
            18,
            "Argentina",
            "🇦🇷",
            40,
            "mercedes",
            "P1",
            1700,
            97,
            concentracao=96,
            acerto=97,
        ),
        P(
            "Stirling Moss",
            "MOS",
            17,
            "Reino Unido",
            "🇬🇧",
            28,
            "mercedes",
            "P2",
            1500,
            96,
            velocidade=98,
            ultrapassagem=96,
        ),
        P("Rudolf Caracciola", "CAR", 19, "Alemanha", "🇩🇪", 31, "mercedes", "P3", 800, 91, chuva=96),
        P("Karl Kling", "KLI", 24, "Alemanha", "🇩🇪", 35, "mercedes", "teste", 350, 84),
        # --- Lotus
        P("Jim Clark", "CLA", 4, "Reino Unido", "🇬🇧", 28, "lotus", "P1", 1700, 97, velocidade=98, fisico=95),
        P("Emerson Fittipaldi", "FIT", 9, "Brasil", "🇧🇷", 29, "lotus", "P2", 1200, 93, chuva=94, largada=93),
        P("Jochen Rindt", "RIN", 10, "Áustria", "🇦🇹", 28, "lotus", "P3", 1100, 93, velocidade=96),
        P("Graham Hill", "GHI", 0, "Reino Unido", "🇬🇧", 36, "lotus", "teste", 550, 88, concentracao=94),
        # --- Williams
        P("Jackie Stewart", "STE", 3, "Reino Unido", "🇬🇧", 32, "williams", "P1", 1500, 94, chuva=96, concentracao=95),
        P("Nelson Piquet", "PIQ", 6, "Brasil", "🇧🇷", 33, "williams", "P2", 1300, 93, acerto=96, concentracao=92),
        P(
            "Nigel Mansell",
            "MAN",
            5,
            "Reino Unido",
            "🇬🇧",
            37,
            "williams",
            "P3",
            1300,
            93,
            velocidade=97,
            ultrapassagem=96,
        ),
        P("Damon Hill", "DHI", 22, "Reino Unido", "🇬🇧", 34, "williams", "teste", 500, 87, chuva=93),
        # --- Brabham
        P("Jack Brabham", "BRA", 14, "Austrália", "🇦🇺", 34, "brabham", "P1", 1100, 93),
        P("Denny Hulme", "HUL", 15, "Nova Zelândia", "🇳🇿", 31, "brabham", "P2", 900, 91, concentracao=93),
        P("Carlos Reutemann", "REU", 16, "Argentina", "🇦🇷", 30, "brabham", "P3", 1000, 91, chuva=94),
        P("John Watson", "WAT", 23, "Reino Unido", "🇬🇧", 31, "brabham", "teste", 400, 86),
        # --- mercado de lendas livres
        P(
            "Gilles Villeneuve",
            "VIL",
            27,
            "Canadá",
            "🇨🇦",
            28,
            None,
            "livre",
            900,
            93,
            velocidade=97,
            concentracao=76,
            ultrapassagem=97,
        ),
        P("Ronnie Peterson", "PET", 28, "Suécia", "🇸🇪", 34, None, "livre", 700, 93, ultrapassagem=97),
        P("Jacky Ickx", "ICK", 33, "Bélgica", "🇧🇪", 31, None, "livre", 700, 92, chuva=97),
        P("Clay Regazzoni", "REG", 32, "Suíça", "🇨🇭", 34, None, "livre", 600, 89, ultrapassagem=93),
        P("Giuseppe Farina", "FAR", 30, "Itália", "🇮🇹", 44, None, "livre", 500, 88, concentracao=94),
        P("Mike Hawthorn", "HAW", 29, "Reino Unido", "🇬🇧", 28, None, "livre", 500, 87, largada=94),
    ]
    motores = [
        _fornecedor(
            "Ferrari 312 V12",
            96,
            88,
            24.0,
            "O V12 vermelho do lendário 312B/312T — rugido de Maranello na era dourada.",
            "ferrari",
        ),
        _fornecedor(
            "Mercedes-Benz W196",
            95,
            90,
            23.0,
            "As Flechas Prateadas dos anos 50: injeção direta antes dos outros.",
            "mercedes",
        ),
        _fornecedor(
            "Cosworth DFV",
            94,
            86,
            15.0,
            "O motor que qualquer equipe podia comprar e que mudou a F1 para sempre.",
            None,
        ),
        _fornecedor(
            "Coventry-Climax FPF",
            93,
            89,
            16.0,
            "O 4-cilindros britânico que deu a Lotus (e Clark) o recorde da época.",
            "lotus",
        ),
        _fornecedor(
            "Repco V8", 92, 87, 15.0, "O V8 australiano simples e leve com o qual Brabham foi bicampeão.", "brabham"
        ),
        _fornecedor(
            "Maserati 250F", 90, 84, 10.0, "O monoposto cinza-azulado de 1957 — o dia de Nürburgring de Fangio.", None
        ),
    ]
    for m, mid in zip(motores, ["ferrari_v12", "mercedes", "cosworth", "climax", "repco", "maserati"], strict=True):
        m["id"] = mid
    calendario = [
        _etapa("GP da África do Sul", "Kyalami", "África do Sul", "🇿🇦", 78, "8 mar", 0.70, 0.65, 1.8, 0.18),
        _etapa("GP de Mônaco", "Circuito de Mônaco", "Mônaco", "🇲🇨", 76, "10 mai", 0.20, 0.05, 1.2, 0.22),
        _etapa("GP da França", "Reims-Gueux", "França", "🇫🇷", 60, "24 mai", 0.75, 0.75, 1.6, 0.28),
        _etapa("GP da Bélgica", "Spa-Francorchamps (original)", "Bélgica", "🇧🇪", 28, "7 jun", 0.80, 0.70, 1.8, 0.45),
        _etapa("GP da Grã-Bretanha", "Silverstone", "Reino Unido", "🇬🇧", 65, "5 jul", 0.60, 0.65, 2.0, 0.35),
        _etapa("GP da Alemanha", "Nürburgring Nordschleife", "Alemanha", "🇩🇪", 22, "2 ago", 0.60, 0.35, 2.4, 0.40),
        _etapa("GP da Áustria", "Österreichring", "Áustria", "🇦🇹", 54, "16 ago", 0.75, 0.75, 1.7, 0.30),
        _etapa("GP dos Países Baixos", "Zandvoort", "Países Baixos", "🇳🇱", 70, "30 ago", 0.45, 0.40, 2.0, 0.33),
        _etapa("GP da Itália", "Monza (com banking)", "Itália", "🇮🇹", 70, "6 set", 0.95, 0.80, 1.4, 0.18),
        _etapa("GP dos Estados Unidos", "Watkins Glen", "Estados Unidos", "🇺🇸", 59, "4 out", 0.65, 0.70, 1.9, 0.30),
        _etapa("GP do Japão", "Fuji Speedway", "Japão", "🇯🇵", 73, "1 nov", 0.85, 0.75, 1.6, 0.30),
        _etapa("GP do Brasil", "Interlagos (original)", "Brasil", "🇧🇷", 71, "8 nov", 0.55, 0.70, 2.0, 0.40),
    ]
    hall = [
        {
            "nome": "Lewis Hamilton* (em atividade)",
            "pais": "Reino Unido",
            "bandeira": "🇬🇧",
            "titulos": 7,
            "vitorias": 105,
            "anos": "2007-",
        },
        {
            "nome": "Alberto Ascari",
            "pais": "Itália",
            "bandeira": "🇮🇹",
            "titulos": 2,
            "vitorias": 13,
            "anos": "1950-1955",
        },
        {
            "nome": "Kimi Räikkönen",
            "pais": "Finlândia",
            "bandeira": "🇫🇮",
            "titulos": 1,
            "vitorias": 21,
            "anos": "2001-2021",
        },
        {
            "nome": "David Coulthard",
            "pais": "Reino Unido",
            "bandeira": "🇬🇧",
            "titulos": 0,
            "vitorias": 13,
            "anos": "1994-2008",
        },
        {
            "nome": "Rubens Barrichello",
            "pais": "Brasil",
            "bandeira": "🇧🇷",
            "titulos": 0,
            "vitorias": 11,
            "anos": "1996-2017",
        },
        {"nome": "Felipe Massa", "pais": "Brasil", "bandeira": "🇧🇷", "titulos": 0, "vitorias": 11, "anos": "2002-2017"},
        {
            "nome": "Jody Scheckter",
            "pais": "África do Sul",
            "bandeira": "🇿🇦",
            "titulos": 1,
            "vitorias": 10,
            "anos": "1972-1980",
        },
        {
            "nome": "John Surtees",
            "pais": "Reino Unido",
            "bandeira": "🇬🇧",
            "titulos": 1,
            "vitorias": 6,
            "anos": "1960-1972",
        },
        {
            "nome": "Dan Gurney",
            "pais": "Estados Unidos",
            "bandeira": "🇺🇸",
            "titulos": 0,
            "vitorias": 4,
            "anos": "1959-1970",
        },
        {
            "nome": "Phil Hill",
            "pais": "Estados Unidos",
            "bandeira": "🇺🇸",
            "titulos": 1,
            "vitorias": 3,
            "anos": "1958-1964",
        },
    ]
    return {
        "meta": {
            "id": "f1_legends",
            "nome": "F1 Legends",
            "categoria": "F1 Legends",
            "ano": 2026,
            "descricao": "O time dos sonhos da Fórmula 1: Schumacher, Senna, Fangio, Clark, Prost, Moss e mais 20 lendas disputando os circuitos clássicos — Nordschleife, Spa original, Reims, Monza com banking e Kyalami. Motor de época, lendas em auge eterno.",
            "rotulo_fornecedor": "Motor",
            "rotulo_corrida2": None,
            "pontos_corrida": list(_f1.PONTOS_CORRIDA),
            "pontos_corrida2": list(_f1.PONTOS_SPRINT),
            "importancia_carro_sugerida": 0.55,
            "fator_pontos_bonus": 1.0,
            "pontua_abandono": False,
        },
        "equipes": equipes,
        "pilotos": pilotos,
        "motores": motores,
        "calendario": calendario,
        "hall_da_fama": hall,
        "patrocinadores": copy.deepcopy(_f1.PATROCINADORES),
    }
