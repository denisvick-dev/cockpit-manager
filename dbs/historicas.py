"""F1 Históricas: temporadas âncora (1950, 1960, ... 2020) com grid, motores, calendário e pontuação da época."""

import copy

import dados2026 as _f1

from ._base import _equipe, _etapa, _fornecedor, _piloto


# =====================================================================
#  DB F1 HISTÓRICAS — temporadas de referência (como no original: 1950→)
#  Temporadas âncora de cada década, com grids, equipes, motores e
#  calendários reais da época. Pontuação e regulamento daquele ano.
# =====================================================================
HIST_ANOS = (1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020)


def _meta_hist(ano, descricao, pontos):
    return {
        "id": f"f1_hist_{ano}",
        "nome": f"F1 {ano}",
        "categoria": "F1 Históricas",
        "ano": ano,
        "descricao": descricao,
        "anos_historicos": list(HIST_ANOS),
        "rotulo_fornecedor": "Motor",
        "rotulo_corrida2": None,
        "pontos_corrida": list(pontos),
        "pontos_corrida2": list(_f1.PONTOS_SPRINT),
        "importancia_carro_sugerida": 0.6,
        "fator_pontos_bonus": 1.0,
        "pontua_abandono": False,
    }


def _HE(nome, pais, bf, cor, mot, nivel, caixa, prest, inv, titulos=0, proprio=False, conf=86, nome_completo=None):
    return _equipe(
        nome,
        pais,
        bf,
        cor,
        mot,
        nivel,
        caixa,
        prest,
        inv,
        titulos=titulos,
        proprio=proprio,
        conf=conf,
        nome_completo=nome_completo,
    )


def _HP(nome, sig, num, pais, bf, idade, eq, papel, sal, ovr, **k):
    return _piloto(nome, sig, num, pais, bf, idade, eq, papel, sal, ovr, **k)


def _hist(meta, equipes, pilotos, motores, calendario, ids_motores, hall=None):
    for m, mid in zip(motores, ids_motores, strict=True):
        m["id"] = mid
    return {
        "meta": meta,
        "equipes": equipes,
        "pilotos": pilotos,
        "motores": motores,
        "calendario": calendario,
        "hall_da_fama": hall or [],
        "patrocinadores": copy.deepcopy(_f1.PATROCINADORES),
    }


def _hist_1950():
    equipes = [
        _HE("Alfa Romeo", "Itália", "🇮🇹", "#9E1B32", "alfa_158", 92, 130, 90, 1500, proprio=True, conf=84),
        _HE("Ferrari", "Itália", "🇮🇹", "#E8002D", "ferrari_125", 88, 95, 86, 1300, proprio=True, conf=83),
        _HE("Maserati", "Itália", "🇮🇹", "#1B4FA0", "maserati_4cl", 84, 80, 84, 1150, proprio=True),
        _HE("Talbot-Lago", "França", "🇫🇷", "#1F4B99", "talbot", 80, 70, 76, 1000),
        _HE("Gordini", "França", "🇫🇷", "#4E86D8", "gordini", 77, 62, 74, 950, proprio=True, conf=78),
        _HE(
            "BRM",
            "Reino Unido",
            "🇬🇧",
            "#0E4D2C",
            "brm",
            74,
            58,
            78,
            950,
            proprio=True,
            conf=75,
            nome_completo="British Racing Motors (BRM)",
        ),
    ]
    pilotos = [
        # Alfa Romeo (chegou a alinhar 4 carros)
        _HP("Giuseppe Farina", "FAR", 2, "Itália", "🇮🇹", 44, "alfa_romeo", "P1", 1150, 91, concentracao=96, acerto=94),
        _HP(
            "Juan Manuel Fangio",
            "FAN",
            12,
            "Argentina",
            "🇦🇷",
            39,
            "alfa_romeo",
            "P2",
            1500,
            94,
            acerto=97,
            concentracao=95,
        ),
        _HP("Luigi Fagioli", "FAG", 10, "Itália", "🇮🇹", 53, "alfa_romeo", "P3", 650, 86, acerto=93),
        _HP("Consalvo Sanesi", "SAN", 20, "Itália", "🇮🇹", 35, "alfa_romeo", "teste", 300, 78),
        # Ferrari
        _HP("Alberto Ascari", "ASC", 4, "Itália", "🇮🇹", 32, "ferrari", "P1", 1150, 91, largada=95, velocidade=94),
        _HP("Luigi Villoresi", "VIL", 6, "Itália", "🇮🇹", 41, "ferrari", "P2", 750, 87, ultrapassagem=92),
        _HP("Dorino Serafini", "SER", 34, "Itália", "🇮🇹", 36, "ferrari", "teste", 300, 79),
        # Maserati
        _HP("Prince Bira", "BIR", 14, "Tailândia", "🇹🇭", 36, "maserati", "P1", 350, 80),
        _HP("Louis Chiron", "CHO", 8, "Mônaco", "🇲🇨", 49, "maserati", "P2", 400, 81, acerto=92),
        _HP("Felice Bonetto", "BON", 16, "Itália", "🇮🇹", 35, "maserati", "teste", 300, 79),
        # Talbot-Lago / Gordini / BRM
        _HP("Louis Rosier", "ROS", 18, "França", "🇫🇷", 44, "talbot_lago", "P1", 300, 78),
        _HP("Maurice Trintignant", "TRI", 22, "França", "🇫🇷", 33, "talbot_lago", "P2", 430, 82),
        _HP("Robert Manzon", "MAN", 24, "França", "🇫🇷", 41, "gordini", "P1", 400, 81),
        _HP("José Froilán González", "GON", 28, "Argentina", "🇦🇷", 27, "gordini", "P2", 520, 84, velocidade=92),
        _HP("Leslie Thorne", "THO", 30, "Reino Unido", "🇬🇧", 34, "brm", "P1", 210, 72),
        _HP("Peter Walker", "WAL", 32, "Reino Unido", "🇬🇧", 33, "brm", "P2", 200, 71),
        # mercado
        _HP("Piero Taruffi", "TAR", 36, "Itália", "🇮🇹", 44, None, "livre", 350, 80),
        _HP("Clemente Biondetti", "BIO", 38, "Itália", "🇮🇹", 44, None, "livre", 280, 77),
        _HP("Johnny Claes", "CLA", 40, "Bélgica", "🇧🇪", 34, None, "livre", 240, 75),
        _HP("David Murray", "DMU", 42, "Reino Unido", "🇬🇧", 26, None, "livre", 230, 74),
    ]
    motores = [
        _fornecedor(
            "Alfa Romeo 158",
            95,
            85,
            16.0,
            "O 'Rapido' dos anos 30: 8 cilindros em linha e invencível na estreia do Mundial.",
            "alfa_romeo",
        ),
        _fornecedor(
            "Ferrari 125 F1", 92, 84, 14.0, "O V12 que deu à Ferrari estreia vitoriosa na Fórmula 1.", "ferrari"
        ),
        _fornecedor(
            "Maserati 4CL", 88, 82, 9.0, "O 4-cilindros superalimentado das equipes italianas privadas.", "maserati"
        ),
        _fornecedor(
            "Talbot-Lago T26C", 84, 80, 6.0, "Motor francês naturalmente aspirado — durabilidade acima de tudo.", None
        ),
        _fornecedor(
            "Gordini 1500", 80, 76, 5.0, "O 4-cilindros azul dos Gordini — rápida evolução, pouca grana.", "gordini"
        ),
        _fornecedor(
            "BRM P15", 78, 70, 5.0, "O primeiro motor da BRM: ambicioso, problemático e 100% britânico.", "brm"
        ),
    ]
    calendario = [
        _etapa("GP da Grã-Bretanha", "Silverstone", "Reino Unido", "🇬🇧", 65, "13 mai", 0.60, 0.65, 2.0, 0.35),
        _etapa("GP de Mônaco", "Circuito de Mônaco", "Mônaco", "🇲🇨", 100, "21 mai", 0.20, 0.05, 1.2, 0.22),
        _etapa(
            "500 Milhas de Indianápolis",
            "Indianapolis Motor Speedway (oval)",
            "Estados Unidos",
            "🇺🇸",
            200,
            "30 mai",
            0.95,
            0.30,
            1.6,
            0.15,
        ),
        _etapa("GP da Europa", "Zandvoort", "Países Baixos", "🇳🇱", 70, "4 jun", 0.45, 0.40, 2.0, 0.33),
        _etapa("GP da Bélgica", "Spa-Francorchamps (original)", "Bélgica", "🇧🇪", 36, "18 jun", 0.80, 0.70, 1.8, 0.45),
        _etapa("GP da França", "Reims-Gueux", "França", "🇫🇷", 64, "2 jul", 0.75, 0.75, 1.6, 0.28),
        _etapa("GP da Itália", "Monza", "Itália", "🇮🇹", 80, "3 set", 0.95, 0.80, 1.4, 0.18),
    ]
    return _hist(
        _meta_hist(
            1950,
            "A primeira temporada do Mundial de Fórmula 1: Nino Farina sagra-se campeão pela "
            "Alfa Romeo na decisão em Monza, com Fangio e Ascari logo atrás. Sete etapas — "
            "de Silverstone ao Indy 500 — e pontuação de 8-6-4-3-2 (os cinco primeiros).",
            [8, 6, 4, 3, 2],
        ),
        equipes,
        pilotos,
        motores,
        calendario,
        ["alfa_158", "ferrari_125", "maserati_4cl", "talbot", "gordini", "brm"],
    )


def _hist_1960():
    equipes = [
        _HE("Cooper", "Reino Unido", "🇬🇧", "#1E7A66", "climax", 88, 95, 88, 1300, titulos=1),
        _HE("Lotus", "Reino Unido", "🇬🇧", "#C9A227", "climax", 87, 90, 90, 1250, conf=80),
        _HE("Ferrari", "Itália", "🇮🇹", "#E8002D", "ferrari_246", 86, 100, 92, 1400, proprio=True),
        _HE("BRM", "Reino Unido", "🇬🇧", "#0E4D33", "brm", 84, 85, 85, 1200, proprio=True, conf=82),
        _HE("Porsche", "Alemanha", "🇩🇪", "#9AA0A6", "porsche_718", 83, 88, 84, 1150, proprio=True),
        _HE(
            "Rob Walker Racing",
            "Reino Unido",
            "🇬🇧",
            "#1B3A6B",
            "climax",
            82,
            95,
            86,
            1150,
            nome_completo="Ecurie Rob Walker Racing",
        ),
    ]
    pilotos = [
        # Cooper
        _HP("Jack Brabham", "BRA", 1, "Austrália", "🇦🇺", 34, "cooper", "P1", 1400, 93, concentracao=96, acerto=95),
        _HP("Bruce McLaren", "BMC", 5, "Nova Zelândia", "🇳🇿", 23, "cooper", "P2", 750, 87, potencial=93, velocidade=91),
        # Lotus
        _HP(
            "Jim Clark",
            "CLA",
            4,
            "Reino Unido",
            "🇬🇧",
            24,
            "lotus",
            "P1",
            1300,
            92,
            potencial=97,
            velocidade=97,
            fisico=94,
        ),
        _HP("Innes Ireland", "IRE", 7, "Reino Unido", "🇬🇧", 30, "lotus", "P2", 600, 85),
        # Ferrari
        _HP("Wolfgang von Trips", "TRI", 2, "Alemanha", "🇩🇪", 29, "ferrari", "P1", 850, 88, ultrapassagem=92),
        _HP("Richie Ginther", "GIN", 3, "Estados Unidos", "🇺🇸", 26, "ferrari", "P2", 600, 85, potencial=90),
        # BRM
        _HP("Graham Hill", "HIL", 6, "Reino Unido", "🇬🇧", 31, "brm", "P1", 850, 88, chuva=94, concentracao=92),
        _HP("Harry Schell", "SCH", 11, "Estados Unidos", "🇺🇸", 39, "brm", "P2", 430, 82),
        _HP("Ron Flockhart", "FLO", 15, "Reino Unido", "🇬🇧", 32, "brm", "P3", 350, 81),
        # Porsche
        _HP("Dan Gurney", "GUR", 9, "Estados Unidos", "🇺🇸", 29, "porsche", "P1", 1050, 90, potencial=94, velocidade=94),
        _HP("Joakim Bonnier", "BON", 10, "Suécia", "🇸🇪", 30, "porsche", "P2", 520, 84),
        # Rob Walker
        _HP(
            "Stirling Moss",
            "MOS",
            8,
            "Reino Unido",
            "🇬🇧",
            31,
            "rob_walker_racing",
            "P1",
            1500,
            94,
            velocidade=98,
            ultrapassagem=96,
        ),
        # testes e mercado
        _HP("Ian Burgess", "BUR", 16, "Reino Unido", "🇬🇧", 33, "cooper", "teste", 260, 76),
        _HP("Carel Godin de Beaufort", "BEA", 12, "Países Baixos", "🇳🇱", 35, "porsche", "teste", 260, 76),
        _HP("Roy Salvadori", "SAL", 14, "Reino Unido", "🇬🇧", 34, None, "livre", 350, 80),
        _HP(
            "Masten Gregory",
            "GRE",
            18,
            "Estados Unidos",
            "🇺🇸",
            29,
            None,
            "livre",
            480,
            83,
            velocidade=92,
            concentracao=74,
        ),
        _HP("Giorgio Scarlatti", "SCA", 20, "Itália", "🇮🇹", 32, None, "livre", 300, 78),
        _HP("Olivier Gendebien", "GEN", 22, "Bélgica", "🇧🇪", 37, None, "livre", 330, 79),
    ]
    motores = [
        _fornecedor(
            "Coventry-Climax FPF",
            93,
            89,
            14.0,
            "O 4-cilindros britânico que motorizou a revolução das equipes leves.",
            None,
        ),
        _fornecedor("Ferrari 246 Dino", 92, 86, 16.0, "O V6 de nome Dino — potência pura de Maranello.", "ferrari"),
        _fornecedor("BRM P48", 89, 82, 11.0, "O 8-cilindros da BRM em seu auge — rápido, quando funciona.", "brm"),
        _fornecedor("Porsche 718", 88, 84, 10.0, "O 4-cilindros alemão — pequeno, robusto e eficiente.", "porsche"),
        _fornecedor(
            "Maserati 6-cilindros", 85, 80, 8.0, "Herança dos anos 50 ainda competitiva nas mãos de privados.", None
        ),
    ]
    calendario = [
        _etapa(
            "GP da Argentina",
            "Autódromo de Buenos Aires (Costanera)",
            "Argentina",
            "🇦🇷",
            80,
            "6 fev",
            0.75,
            0.60,
            1.5,
            0.35,
        ),
        _etapa("GP de Mônaco", "Circuito de Mônaco", "Mônaco", "🇲🇨", 75, "29 mai", 0.20, 0.05, 1.2, 0.22),
        _etapa(
            "500 Milhas de Indianápolis",
            "Indianapolis Motor Speedway (oval)",
            "Estados Unidos",
            "🇺🇸",
            200,
            "30 mai",
            0.95,
            0.30,
            1.6,
            0.15,
        ),
        _etapa("GP da Bélgica", "Spa-Francorchamps (original)", "Bélgica", "🇧🇪", 36, "19 jun", 0.80, 0.70, 1.8, 0.45),
        _etapa("GP da França", "Reims-Gueux", "França", "🇫🇷", 50, "3 jul", 0.75, 0.75, 1.6, 0.28),
        _etapa("GP da Grã-Bretanha", "Aintree", "Reino Unido", "🇬🇧", 75, "16 jul", 0.60, 0.65, 2.0, 0.35),
        _etapa("GP da Alemanha", "Nürburgring Nordschleife", "Alemanha", "🇩🇪", 22, "31 jul", 0.60, 0.35, 2.4, 0.40),
        _etapa("GP de Portugal", "Circuito do Boavista", "Portugal", "🇵🇹", 47, "14 ago", 0.55, 0.55, 1.9, 0.55),
        _etapa("GP da Itália", "Monza", "Itália", "🇮🇹", 76, "4 set", 0.95, 0.80, 1.4, 0.18),
        _etapa("GP dos Estados Unidos", "Watkins Glen", "Estados Unidos", "🇺🇸", 60, "20 nov", 0.65, 0.70, 1.9, 0.30),
    ]
    return _hist(
        _meta_hist(
            1960,
            "Jack Brabham defende o título pela Cooper-Climax, com Jim Clark e Stirling Moss "
            "logo atrás. Dez etapas, do Costanera a Watkins Glen, pontuação de 8-6-4-3-2 e o "
            "Climax FPF como arma decisiva.",
            [8, 6, 4, 3, 2],
        ),
        equipes,
        pilotos,
        motores,
        calendario,
        ["climax", "ferrari_246", "brm", "porsche_718", "maserati_6"],
        hall=[
            {
                "nome": "Alberto Ascari",
                "pais": "Itália",
                "bandeira": "🇮🇹",
                "titulos": 2,
                "vitorias": 13,
                "anos": "1950-1955",
            },
            {
                "nome": "Giuseppe Farina",
                "pais": "Itália",
                "bandeira": "🇮🇹",
                "titulos": 1,
                "vitorias": 3,
                "anos": "1950-1955",
            },
            {
                "nome": "Juan Manuel Fangio",
                "pais": "Argentina",
                "bandeira": "🇦🇷",
                "titulos": 5,
                "vitorias": 24,
                "anos": "1950-1958",
            },
            {
                "nome": "José Froilán González",
                "pais": "Argentina",
                "bandeira": "🇦🇷",
                "titulos": 0,
                "vitorias": 2,
                "anos": "1950-1960",
            },
        ],
    )


def _hist_1970():
    equipes = [
        _HE("Lotus", "Reino Unido", "🇬🇧", "#C9A227", "cosworth", 91, 105, 93, 1550, titulos=4, conf=76),
        _HE("Ferrari", "Itália", "🇮🇹", "#E8002D", "ferrari_001", 89, 110, 94, 1600, proprio=True, conf=82),
        _HE("McLaren", "Reino Unido", "🇬🇧", "#FF8000", "cosworth", 87, 100, 88, 1400),
        _HE("Tyrrell", "Reino Unido", "🇬🇧", "#1D3F8C", "cosworth", 87, 95, 89, 1400),
        _HE("BRM", "Reino Unido", "🇬🇧", "#0E4D33", "brm", 85, 90, 86, 1300, proprio=True, titulos=1, conf=80),
        _HE("Brabham", "Reino Unido", "🇬🇧", "#2E5BBC", "cosworth", 84, 85, 90, 1300, titulos=2),
    ]
    pilotos = [
        # Lotus
        _HP("Jochen Rindt", "RIN", 1, "Áustria", "🇦🇹", 28, "lotus", "P1", 1150, 91, velocidade=96, potencial=95),
        _HP("John Miles", "MIL", 2, "Reino Unido", "🇬🇧", 27, "lotus", "P2", 400, 80),
        # Ferrari
        _HP("Jacky Ickx", "ICK", 4, "Bélgica", "🇧🇪", 25, "ferrari", "P1", 1150, 91, chuva=96, acerto=93),
        _HP("Clay Regazzoni", "REG", 6, "Suíça", "🇨🇭", 32, "ferrari", "P2", 750, 87, ultrapassagem=93, concentracao=80),
        # McLaren / Tyrrell
        _HP("Denny Hulme", "HUL", 7, "Nova Zelândia", "🇳🇿", 34, "mclaren", "P1", 950, 89, concentracao=93),
        _HP("Graham Hill", "HIL", 5, "Reino Unido", "🇬🇧", 41, "mclaren", "P2", 700, 88, acerto=95, chuva=94),
        _HP("Jackie Stewart", "STE", 3, "Reino Unido", "🇬🇧", 31, "tyrrell", "P1", 1500, 94, concentracao=97, chuva=96),
        _HP("Jean-Pierre Beltoise", "BEL", 10, "França", "🇫🇷", 31, "tyrrell", "P2", 550, 84),
        # BRM / Brabham
        _HP("Pedro Rodríguez", "PRO", 11, "México", "🇲🇽", 25, "brm", "P1", 750, 87, potencial=93, velocidade=92),
        _HP("Jackie Oliver", "OLI", 12, "Reino Unido", "🇬🇧", 29, "brm", "P2", 480, 83),
        _HP("Jack Brabham", "BRA", 8, "Austrália", "🇦🇺", 44, "brabham", "P1", 950, 89, acerto=96, concentracao=94),
        _HP("Rolf Stommelen", "STO", 9, "Alemanha", "🇩🇪", 31, "brabham", "P2", 400, 79),
        # testes e mercado
        _HP("Reine Wisell", "WIS", 14, "Suécia", "🇸🇪", 29, "lotus", "teste", 300, 78),
        _HP("Dave Charlton", "CHA", 16, "África do Sul", "🇿🇦", 29, "brabham", "teste", 300, 74),
        _HP("Chris Amon", "AMO", 18, "Nova Zelândia", "🇳🇿", 27, None, "livre", 850, 88, potencial=93, velocidade=94),
        _HP("Emerson Fittipaldi", "FIT", 20, "Brasil", "🇧🇷", 24, None, "livre", 330, 79, potencial=90, chuva=92),
        _HP("Derek Bell", "BEL", 22, "Reino Unido", "🇬🇧", 29, None, "livre", 300, 78),
        _HP("Andrea de Adamich", "ADA", 24, "Itália", "🇮🇹", 28, None, "livre", 280, 77),
    ]
    motores = [
        _fornecedor(
            "Cosworth DFV", 95, 86, 15.0, "O V8 que qualquer equipe podia comprar — e que dominou a era.", None
        ),
        _fornecedor("Ferrari 001", 94, 84, 0.0, "O V12 de Maranello: potência e som inconfundíveis.", "ferrari"),
        _fornecedor("BRM P142", 90, 82, 10.0, "O 3-litros da BRM — engenharia ambiciosa.", "brm"),
        _fornecedor("Alfa Romeo T33", 87, 78, 9.0, "O V8 da Alfa em carros privados e protótipos.", None),
        _fornecedor("March 701", 86, 80, 8.0, "Motor/customer package do eficiente March Engineering.", None),
    ]
    calendario = [
        _etapa("GP da África do Sul", "Kyalami", "África do Sul", "🇿🇦", 75, "7 mar", 0.70, 0.65, 1.8, 0.18),
        _etapa("GP da Espanha", "Jarama", "Espanha", "🇪🇸", 90, "12 abr", 0.55, 0.50, 2.1, 0.30),
        _etapa("GP de Mônaco", "Circuito de Mônaco", "Mônaco", "🇲🇨", 80, "10 mai", 0.20, 0.05, 1.2, 0.22),
        _etapa("GP da Bélgica", "Spa-Francorchamps (original)", "Bélgica", "🇧🇪", 28, "7 jun", 0.80, 0.70, 1.8, 0.45),
        _etapa("GP dos Países Baixos", "Zandvoort", "Países Baixos", "🇳🇱", 90, "21 jun", 0.45, 0.40, 2.0, 0.33),
        _etapa("GP da Grã-Bretanha", "Silverstone", "Reino Unido", "🇬🇧", 67, "18 jul", 0.60, 0.65, 2.0, 0.35),
        _etapa("GP da Alemanha", "Hockenheimring", "Alemanha", "🇩🇪", 70, "2 ago", 0.70, 0.45, 2.2, 0.45),
        _etapa("GP da Áustria", "Österreichring", "Áustria", "🇦🇹", 60, "16 ago", 0.75, 0.75, 1.7, 0.30),
        _etapa("GP da Itália", "Monza", "Itália", "🇮🇹", 68, "6 set", 0.95, 0.80, 1.4, 0.18),
        _etapa("GP dos Estados Unidos", "Watkins Glen", "Estados Unidos", "🇺🇸", 59, "4 out", 0.65, 0.70, 1.9, 0.30),
    ]
    return _hist(
        _meta_hist(
            1970,
            "A temporada de Jochen Rindt — o único campeão póstumo da F1, coroado em Monza "
            "após o terrível acidente naquele fim de semana. Lotus 72 com asa baixa, o DFV "
            "por todo lado e um mercado com Amon e um jovem Emerson Fittipaldi esperando chance. "
            "Pontuação de 9-6-4-3-2-1.",
            [9, 6, 4, 3, 2, 1],
        ),
        equipes,
        pilotos,
        motores,
        calendario,
        ["cosworth", "ferrari_001", "brm", "alfa_t33", "march_701"],
        hall=[
            {
                "nome": "Juan Manuel Fangio",
                "pais": "Argentina",
                "bandeira": "🇦🇷",
                "titulos": 5,
                "vitorias": 24,
                "anos": "1950-1958",
            },
            {
                "nome": "Jim Clark",
                "pais": "Reino Unido",
                "bandeira": "🇬🇧",
                "titulos": 2,
                "vitorias": 25,
                "anos": "1960-1968",
            },
            {
                "nome": "Jackie Stewart",
                "pais": "Reino Unido",
                "bandeira": "🇬🇧",
                "titulos": 3,
                "vitorias": 27,
                "anos": "1965-1973",
            },
            {
                "nome": "Stirling Moss",
                "pais": "Reino Unido",
                "bandeira": "🇬🇧",
                "titulos": 0,
                "vitorias": 16,
                "anos": "1955-1961",
            },
            {
                "nome": "Jack Brabham",
                "pais": "Austrália",
                "bandeira": "🇦🇺",
                "titulos": 3,
                "vitorias": 14,
                "anos": "1955-1970",
            },
        ],
    )


def _hist_1980():
    equipes = [
        _HE("Williams", "Reino Unido", "🇬🇧", "#1F63C8", "cosworth", 88, 95, 86, 1350, conf=84),
        _HE("Brabham", "Reino Unido", "🇬🇧", "#2E5BBC", "bmw_turbo", 85, 90, 84, 1300, conf=78),
        _HE("Ferrari", "Itália", "🇮🇹", "#E8002D", "ferrari_012", 88, 120, 95, 1700, proprio=True, titulos=6),
        _HE("Renault", "França", "🇫🇷", "#FFD100", "renault_turbo", 86, 100, 84, 1400, proprio=True, conf=76),
        _HE("Lotus", "Reino Unido", "🇬🇧", "#222222", "cosworth", 84, 88, 88, 1300, titulos=7, conf=80),
        _HE("Arrows", "Reino Unido", "🇬🇧", "#E85D1A", "cosworth", 79, 75, 76, 1100),
    ]
    pilotos = [
        # Williams (equipe da temporada: Jones campeão em 79 e 80)
        _HP("Alan Jones", "JON", 1, "Austrália", "🇦🇺", 34, "williams", "P1", 1150, 91, potencial=93, ultrapassagem=94),
        _HP("Carlos Reutemann", "REU", 2, "Argentina", "🇦🇷", 38, "williams", "P2", 1050, 90, chuva=94, concentracao=93),
        # Brabham-BMW
        _HP("Nelson Piquet", "PIQ", 5, "Brasil", "🇧🇷", 28, "brabham", "P1", 1150, 91, acerto=96, concentracao=93),
        _HP("Héctor Rebaque", "REB", 6, "México", "🇲🇽", 24, "brabham", "P2", 400, 78, potencial=85),
        # Ferrari
        _HP(
            "Gilles Villeneuve",
            "VIL",
            27,
            "Canadá",
            "🇨🇦",
            30,
            "ferrari",
            "P1",
            1400,
            93,
            potencial=95,
            velocidade=97,
            concentracao=78,
        ),
        _HP("Didier Pironi", "PIR", 28, "França", "🇫🇷", 28, "ferrari", "P2", 850, 88, acerto=92),
        # Renault (turbo)
        _HP("René Arnoux", "ARN", 16, "França", "🇫🇷", 32, "renault", "P1", 1050, 90, potencial=94, velocidade=95),
        _HP("Jean-Pierre Jabouille", "JAB", 15, "França", "🇫🇷", 35, "renault", "P2", 600, 85, acerto=92),
        # Lotus
        _HP("Mario Andretti", "AND", 11, "Estados Unidos", "🇺🇸", 40, "lotus", "P1", 1050, 91, acerto=94, largada=95),
        _HP("Elio de Angelis", "DEA", 12, "Itália", "🇮🇹", 21, "lotus", "P2", 550, 83, potencial=90, acerto=92),
        # Arrows
        _HP("Riccardo Patrese", "PAT", 17, "Itália", "🇮🇹", 36, "arrows", "P1", 650, 87),
        _HP("Jochen Mass", "MAS", 18, "Alemanha", "🇩🇪", 32, "arrows", "P2", 480, 83),
        # testes e mercado
        _HP("Roberto Moreno", "MOR", 20, "Brasil", "🇧🇷", 21, "lotus", "teste", 300, 80, potencial=88),
        _HP("Beppe Gabbiani", "GAB", 22, "Itália", "🇮🇹", 23, "arrows", "teste", 280, 75, potencial=84),
        _HP("Niki Lauda", "LAU", 8, "Áustria", "🇦🇹", 41, None, "livre", 700, 90, concentracao=97, acerto=95),
        _HP("Derek Daly", "DAL", 4, "Irlanda", "🇮🇪", 27, None, "livre", 400, 80, potencial=87),
        _HP("Alex Ribeiro", "RIB", 32, "Brasil", "🇧🇷", 30, None, "livre", 300, 75),
        _HP("Hans-Joachim Stuck", "STU", 9, "Alemanha", "🇩🇪", 29, None, "livre", 400, 79, potencial=86),
    ]
    motores = [
        _fornecedor(
            "Cosworth DFV/GCA", 90, 88, 9.0, "O pacote Ford-Cosworth que servia meio grid — barato e confiável.", None
        ),
        _fornecedor("Ferrari 012", 94, 82, 0.0, "O V6 turbo vermelho de Maranello na era de Villeneuve.", "ferrari"),
        _fornecedor(
            "Renault Gordini V6 Turbo",
            96,
            76,
            0.0,
            "O turbo da Renault que mudou a F1 — potência bruta, teimosia mecânica.",
            "renault",
        ),
        _fornecedor(
            "BMW M12/13 Turbo",
            91,
            74,
            11.0,
            "O 4-cilindros turbo mais temido da era — e o mais propenso a explodir.",
            None,
        ),
    ]
    calendario = [
        _etapa("GP da África do Sul", "Kyalami", "África do Sul", "🇿🇦", 78, "1 mar", 0.70, 0.65, 1.8, 0.18),
        _etapa("GP dos EUA Oeste", "Long Beach", "Estados Unidos", "🇺🇸", 80, "30 mar", 0.35, 0.10, 1.7, 0.20),
        _etapa("GP da Bélgica", "Zolder", "Bélgica", "🇧🇪", 72, "4 mai", 0.55, 0.45, 2.1, 0.45),
        _etapa("GP de Mônaco", "Circuito de Mônaco", "Mônaco", "🇲🇨", 78, "18 mai", 0.20, 0.05, 1.2, 0.22),
        _etapa("GP da França", "Dijon-Prenois", "França", "🇫🇷", 80, "5 jul", 0.55, 0.50, 2.0, 0.30),
        _etapa("GP da Grã-Bretanha", "Silverstone", "Reino Unido", "🇬🇧", 72, "12 jul", 0.60, 0.65, 2.0, 0.35),
        _etapa("GP da Alemanha", "Hockenheimring", "Alemanha", "🇩🇪", 60, "10 ago", 0.70, 0.45, 2.2, 0.45),
        _etapa("GP dos Países Baixos", "Zandvoort", "Países Baixos", "🇳🇱", 72, "31 ago", 0.45, 0.40, 2.0, 0.33),
        _etapa("GP da Itália", "Monza", "Itália", "🇮🇹", 60, "7 set", 0.95, 0.80, 1.4, 0.18),
        _etapa("GP do Canadá", "Circuit Gilles Villeneuve", "Canadá", "🇨🇦", 51, "21 set", 0.55, 0.55, 1.9, 0.35),
    ]
    return _hist(
        _meta_hist(
            1980,
            "Alan Jones e a Williams-Coventry-Climax derrubam a Ferrari de Villeneuve e Pironi, "
            "com Piquet no Brabham-BMW e os Renault turbo mostrando o caminho da superpotência. "
            "Lauda está de volta ao mercado e o Indy norte-americano já saiu do calendário. "
            "Pontuação de 9-6-4-3-2-1.",
            [9, 6, 4, 3, 2, 1],
        ),
        equipes,
        pilotos,
        motores,
        calendario,
        ["cosworth", "ferrari_012", "renault_turbo", "bmw_turbo"],
        hall=[
            {
                "nome": "Emerson Fittipaldi",
                "pais": "Brasil",
                "bandeira": "🇧🇷",
                "titulos": 2,
                "vitorias": 14,
                "anos": "1970-1980",
            },
            {
                "nome": "James Hunt",
                "pais": "Reino Unido",
                "bandeira": "🇬🇧",
                "titulos": 1,
                "vitorias": 10,
                "anos": "1967-1979",
            },
            {
                "nome": "Jody Scheckter",
                "pais": "África do Sul",
                "bandeira": "🇿🇦",
                "titulos": 1,
                "vitorias": 10,
                "anos": "1972-1980",
            },
            {
                "nome": "Jochen Rindt",
                "pais": "Áustria",
                "bandeira": "🇦🇹",
                "titulos": 1,
                "vitorias": 6,
                "anos": "1964-1970",
            },
            {
                "nome": "Jim Clark",
                "pais": "Reino Unido",
                "bandeira": "🇬🇧",
                "titulos": 2,
                "vitorias": 25,
                "anos": "1960-1968",
            },
        ],
    )


def _hist_1990():
    equipes = [
        _HE("McLaren", "Reino Unido", "🇬🇧", "#FF8000", "honda_ra121e", 92, 130, 96, 1750, titulos=5),
        _HE("Ferrari", "Itália", "🇮🇹", "#E8002D", "ferrari_641", 89, 130, 96, 1750, proprio=True, titulos=8),
        _HE("Williams", "Reino Unido", "🇬🇧", "#1E5FA8", "ford_hb", 89, 115, 92, 1600, titulos=4),
        _HE("Benetton", "Reino Unido", "🇬🇧", "#1D9A6C", "ford_hb", 86, 100, 84, 1400),
        _HE("Tyrrell", "Reino Unido", "🇬🇧", "#24489B", "ford_hb", 82, 80, 84, 1250, titulos=2),
        _HE("Arrows", "Reino Unido", "🇬🇧", "#D14E1A", "ford_hb", 79, 75, 76, 1100),
    ]
    pilotos = [
        # McLaren-Honda
        _HP(
            "Ayrton Senna",
            "SEN",
            1,
            "Brasil",
            "🇧🇷",
            30,
            "mclaren",
            "P1",
            1900,
            98,
            chuva=99,
            velocidade=98,
            ultrapassagem=98,
        ),
        _HP("Gerhard Berger", "BER", 2, "Áustria", "🇦🇹", 31, "mclaren", "P2", 1050, 90, potencial=93),
        # Ferrari
        _HP("Alain Prost", "PRO", 27, "França", "🇫🇷", 35, "ferrari", "P1", 1700, 96, concentracao=97, acerto=96),
        _HP(
            "Nigel Mansell",
            "MAN",
            28,
            "Reino Unido",
            "🇬🇧",
            37,
            "ferrari",
            "P2",
            1400,
            93,
            velocidade=96,
            ultrapassagem=95,
        ),
        # Williams / Benetton
        _HP("Thierry Boutsen", "BOU", 5, "Bélgica", "🇧🇪", 29, "williams", "P1", 850, 87),
        _HP("Riccardo Patrese", "PAT", 6, "Itália", "🇮🇹", 36, "williams", "P2", 750, 88, concentracao=92),
        _HP("Nelson Piquet", "PIQ", 20, "Brasil", "🇧🇷", 38, "benetton", "P1", 1300, 94, acerto=96, concentracao=94),
        _HP(
            "Alessandro Nannini",
            "NAN",
            19,
            "Itália",
            "🇮🇹",
            26,
            "benetton",
            "P2",
            600,
            86,
            potencial=91,
            ultrapassagem=92,
        ),
        # Tyrrell / Arrows
        _HP("Jean Alesi", "ALE", 4, "França", "🇫🇷", 26, "tyrrell", "P1", 750, 88, potencial=93, ultrapassagem=94),
        _HP("Satoru Nakajima", "NAK", 3, "Japão", "🇯🇵", 33, "tyrrell", "P2", 500, 82),
        _HP("Derek Warwick", "WAR", 9, "Reino Unido", "🇬🇧", 35, "arrows", "P1", 550, 84),
        _HP("Eddie Cheever", "CHE", 10, "Estados Unidos", "🇺🇸", 32, "arrows", "P2", 520, 83),
        # testes e mercado
        _HP("Johnny Herbert", "HER", 21, "Reino Unido", "🇬🇧", 25, "benetton", "teste", 350, 81, potencial=86, chuva=90),
        _HP("Mark Blundell", "BLU", 12, "Reino Unido", "🇬🇧", 24, "tyrrell", "teste", 300, 79, potencial=87),
        _HP("Michele Alboreto", "ALB", 7, "Itália", "🇮🇹", 34, None, "livre", 700, 90, acerto=93),
        _HP("Roberto Moreno", "MOR", 8, "Brasil", "🇧🇷", 31, None, "livre", 550, 84, chuva=92, potencial=87),
        _HP("Mika Häkkinen", "HAK", 11, "Finlândia", "🇫🇮", 22, None, "livre", 450, 82, potencial=92, velocidade=92),
        _HP("Christian Danner", "DAN", 14, "Alemanha", "🇩🇪", 32, None, "livre", 350, 79),
    ]
    motores = [
        _fornecedor("Honda RA121E", 97, 84, 24.0, "O V12 da Honda — barulho e potência para Senna e Berger.", None),
        _fornecedor("Ferrari 641", 95, 85, 0.0, "O V12 de desenho de John Barnard — o som da Fórmula 1.", "ferrari"),
        _fornecedor(
            "Ford HB V8",
            93,
            88,
            14.0,
            "O V8 cliente mais completo do grid — Williams, Benetton, Tyrrell e Arrows.",
            None,
        ),
        _fornecedor("Judd CV V8", 89, 84, 11.0, "O V8 britânico das equipes de orçamento enxuto.", None),
        _fornecedor("Lamborghini 3512 V12", 87, 78, 12.0, "O V12 de Sant'Agata — rápido, guloso e raro no grid.", None),
    ]
    calendario = [
        _etapa("GP dos EUA", "Circuito de Phoenix (ruas)", "Estados Unidos", "🇺🇸", 72, "11 mar", 0.35, 0.10, 1.8, 0.15),
        _etapa("GP do Brasil", "Interlagos", "Brasil", "🇧🇷", 65, "25 mar", 0.55, 0.55, 2.0, 0.65),
        _etapa("GP de San Marino", "Imola", "Itália", "🇮🇹", 61, "13 mai", 0.60, 0.45, 1.9, 0.30),
        _etapa("GP de Mônaco", "Circuito de Mônaco", "Mônaco", "🇲🇨", 78, "27 mai", 0.20, 0.05, 1.2, 0.22),
        _etapa("GP do Canadá", "Circuit Gilles Villeneuve", "Canadá", "🇨🇦", 69, "10 jun", 0.55, 0.55, 1.9, 0.35),
        _etapa("GP da Alemanha", "Hockenheimring", "Alemanha", "🇩🇪", 45, "29 jul", 0.70, 0.45, 2.2, 0.45),
        _etapa("GP da Hungria", "Hungaroring", "Hungria", "🇭🇺", 77, "12 ago", 0.40, 0.35, 1.8, 0.30),
        _etapa("GP da Bélgica", "Spa-Francorchamps", "Bélgica", "🇧🇪", 44, "26 ago", 0.80, 0.70, 1.8, 0.45),
        _etapa("GP de Portugal", "Estoril", "Portugal", "🇵🇹", 71, "2 set", 0.55, 0.55, 1.9, 0.55),
        _etapa("GP do Japão", "Suzuka", "Japão", "🇯🇵", 53, "21 out", 0.65, 0.60, 2.0, 0.35),
        _etapa("GP da Austrália", "Adelaide (ruas)", "Austrália", "🇦🇺", 80, "4 nov", 0.35, 0.15, 1.9, 0.40),
    ]
    return _hist(
        _meta_hist(
            1990,
            "O duelo eterno: Senna e Prost — agora em equipes diferentes, McLaren-Honda x "
            "Ferrari — se enfrentam em Suzuka de novo. Piquet chega ao Benetton, Mansell volta "
            "para casa (de Maranello) e a Williams já prepara a era Renault. Onze etapas e "
            "pontuação de 9-6-4-3-2-1.",
            [9, 6, 4, 3, 2, 1],
        ),
        equipes,
        pilotos,
        motores,
        calendario,
        ["honda_ra121e", "ferrari_641", "ford_hb", "judd_cv", "lamborghini_3512"],
        hall=[
            {
                "nome": "Ayrton Senna*",
                "pais": "Brasil",
                "bandeira": "🇧🇷",
                "titulos": 3,
                "vitorias": 41,
                "anos": "1984-1994",
            },
            {
                "nome": "Niki Lauda",
                "pais": "Áustria",
                "bandeira": "🇦🇹",
                "titulos": 3,
                "vitorias": 25,
                "anos": "1971-1985",
            },
            {
                "nome": "Jackie Stewart",
                "pais": "Reino Unido",
                "bandeira": "🇬🇧",
                "titulos": 3,
                "vitorias": 27,
                "anos": "1965-1973",
            },
            {
                "nome": "Nelson Piquet",
                "pais": "Brasil",
                "bandeira": "🇧🇷",
                "titulos": 3,
                "vitorias": 23,
                "anos": "1978-1991",
            },
        ],
    )


def _hist_2000():
    equipes = [
        _HE("Ferrari", "Itália", "🇮🇹", "#E8002D", "ferrari_v10", 91, 140, 94, 1750, proprio=True, titulos=9),
        _HE("McLaren", "Reino Unido", "🇬🇧", "#FF8000", "mercedes_v10", 92, 135, 95, 1700, titulos=8),
        _HE("Williams", "Reino Unido", "🇬🇧", "#2E74C9", "bmw_e41", 87, 110, 90, 1550, titulos=9),
        _HE("Benetton", "Reino Unido", "🇬🇧", "#1D9A6C", "playlife", 82, 95, 82, 1350, titulos=2),
        _HE("Jordan", "Reino Unido", "🇬🇧", "#F2B705", "mugen_honda", 84, 95, 82, 1400),
        _HE("BAR", "Estados Unidos", "🇺🇸", "#F5F5F5", "ford_v10", 83, 100, 78, 1400),
        _HE("Minardi", "Itália", "🇮🇹", "#7B1113", "ford_v10", 75, 65, 76, 1050),
    ]
    pilotos = [
        # Ferrari (Schumacher e Barrichello no auge do V10)
        _HP(
            "Michael Schumacher",
            "SCH",
            1,
            "Alemanha",
            "🇩🇪",
            31,
            "ferrari",
            "P1",
            1900,
            98,
            concentracao=98,
            acerto=97,
            velocidade=97,
        ),
        _HP("Rubens Barrichello", "BAR", 2, "Brasil", "🇧🇷", 28, "ferrari", "P2", 1100, 92, ultrapassagem=94),
        # McLaren-Mercedes
        _HP(
            "Mika Häkkinen", "HAK", 3, "Finlândia", "🇫🇮", 31, "mclaren", "P1", 1700, 96, velocidade=97, concentracao=95
        ),
        _HP("David Coulthard", "COU", 4, "Reino Unido", "🇬🇧", 29, "mclaren", "P2", 1050, 91, concentracao=93),
        _HP("Olivier Panis", "PAN", 6, "França", "🇫🇷", 34, "mclaren", "teste", 500, 85),
        # Williams-BMW
        _HP("Ralf Schumacher", "RSCH", 5, "Alemanha", "🇩🇪", 25, "williams", "P1", 950, 89, potencial=93, velocidade=92),
        _HP("Jenson Button", "BUT", 7, "Reino Unido", "🇬🇧", 20, "williams", "P2", 650, 85, potencial=94, acerto=91),
        # Benetton / Jordan / BAR / Minardi
        _HP("Giancarlo Fisichella", "FIS", 8, "Itália", "🇮🇹", 27, "benetton", "P1", 750, 88, potencial=92, chuva=91),
        _HP("Alexander Wurz", "WUR", 9, "Áustria", "🇦🇹", 26, "benetton", "P2", 550, 85),
        _HP("Jarno Trulli", "TRU", 10, "Itália", "🇮🇹", 26, "jordan", "P1", 750, 88, acerto=94, potencial=91),
        _HP("Heinz-Harald Frentzen", "FRE", 11, "Alemanha", "🇩🇪", 33, "jordan", "P2", 700, 87, acerto=92),
        _HP("Jacques Villeneuve", "VIL", 12, "Canadá", "🇨🇦", 29, "bar", "P1", 1050, 91, potencial=94, velocidade=93),
        _HP("Ricardo Zonta", "ZON", 13, "Brasil", "🇧🇷", 28, "bar", "P2", 550, 84, potencial=89),
        _HP("Gastón Mazzacane", "MAZ", 14, "Argentina", "🇦🇷", 25, "minardi", "P1", 300, 76),
        _HP("Marc Gené", "GEN", 15, "Espanha", "🇪🇸", 26, "minardi", "P2", 320, 78),
        # mercado
        _HP("Pedro Diniz", "DIN", 16, "Brasil", "🇧🇷", 28, None, "livre", 400, 78, acerto=89),
        _HP("Tarso Marques", "TAR", 17, "Brasil", "🇧🇷", 24, None, "livre", 280, 74, potencial=83),
        _HP("Enrique Bernoldi", "BER", 18, "Brasil", "🇧🇷", 21, None, "livre", 300, 78, potencial=87),
        _HP("Norberto Fontana", "FON", 19, "Argentina", "🇦🇷", 24, None, "livre", 260, 74),
    ]
    motores = [
        _fornecedor(
            "Ferrari 049 V10",
            97,
            90,
            0.0,
            "O V10 que encerrou a seca de 21 anos e deu a Schumacher o pentacampeonato.",
            "ferrari",
        ),
        _fornecedor(
            "Mercedes FO108R V10", 96, 89, 22.0, "O V10 de Bochum — a parceria que fez Hakkinen bicampeão.", None
        ),
        _fornecedor("BMW E41/00 V10", 95, 87, 18.0, "O V10 da BMW — o projeto que levou Ralf e Button ao pódio.", None),
        _fornecedor("Mugen-Honda MF301HE V10", 89, 85, 13.0, "O V10 nipônico da Jordan — ágil e barulhento.", None),
        _fornecedor(
            "Playlife AEC V10", 87, 84, 11.0, "Suporte Supertec da Benetton na reta final da era Benetton.", None
        ),
        _fornecedor("Ford V10 (Zetec-R)", 84, 85, 7.0, "O V10 de cliente para as equipes de orçamento curto.", None),
    ]
    calendario = [
        _etapa("GP da Austrália", "Albert Park (ruas)", "Austrália", "🇦🇺", 58, "12 mar", 0.40, 0.15, 1.8, 0.35),
        _etapa("GP do Brasil", "Interlagos", "Brasil", "🇧🇷", 71, "26 mar", 0.55, 0.55, 2.0, 0.65),
        _etapa("GP de San Marino", "Imola", "Itália", "🇮🇹", 62, "9 abr", 0.60, 0.45, 1.9, 0.30),
        _etapa("GP da Espanha", "Catalunya", "Espanha", "🇪🇸", 65, "30 abr", 0.55, 0.50, 2.1, 0.25),
        _etapa("GP de Mônaco", "Circuito de Mônaco", "Mônaco", "🇲🇨", 78, "4 jun", 0.20, 0.05, 1.2, 0.22),
        _etapa("GP do Canadá", "Circuit Gilles Villeneuve", "Canadá", "🇨🇦", 69, "18 jun", 0.55, 0.55, 1.9, 0.35),
        _etapa("GP da França", "Magny-Cours", "França", "🇫🇷", 72, "2 jul", 0.55, 0.55, 2.0, 0.30),
        _etapa("GP da Grã-Bretanha", "Silverstone", "Reino Unido", "🇬🇧", 60, "23 jul", 0.60, 0.65, 2.0, 0.35),
        _etapa("GP da Alemanha", "Hockenheimring", "Alemanha", "🇩🇪", 67, "30 jul", 0.70, 0.45, 2.2, 0.45),
        _etapa("GP da Hungria", "Hungaroring", "Hungria", "🇭🇺", 77, "13 ago", 0.40, 0.35, 1.8, 0.30),
        _etapa("GP da Bélgica", "Spa-Francorchamps", "Bélgica", "🇧🇪", 44, "27 ago", 0.80, 0.70, 1.8, 0.45),
        _etapa("GP da Itália", "Monza", "Itália", "🇮🇹", 53, "10 set", 0.95, 0.80, 1.4, 0.18),
        _etapa("GP da Europa", "Nürburgring", "Alemanha", "🇩🇪", 67, "24 set", 0.60, 0.55, 1.9, 0.40),
        _etapa("GP do Japão", "Suzuka", "Japão", "🇯🇵", 53, "8 out", 0.65, 0.60, 2.0, 0.35),
        _etapa("GP dos EUA", "Indianapolis (banking)", "Estados Unidos", "🇺🇸", 73, "22 out", 0.95, 0.55, 1.7, 0.30),
    ]
    return _hist(
        _meta_hist(
            2000,
            "Michael Schumacher e a Ferrari arrasam: pentacampeonato e o primeiro título de "
            "construtores desde 1983, com Hakkinen e Coulthard na McLaren-Mercedes atrás. "
            "Jovens como Button e Ralf Schumacher estreiam em equipes grandes e o calendário "
            "bate as 15 etapas — de Albert Park ao banking de Indianapolis. Pontuação 10-6-4-3-2-1.",
            [10, 6, 4, 3, 2, 1],
        ),
        equipes,
        pilotos,
        motores,
        calendario,
        ["ferrari_v10", "mercedes_v10", "bmw_e41", "mugen_honda", "playlife", "ford_v10"],
        hall=[
            {
                "nome": "Ayrton Senna*",
                "pais": "Brasil",
                "bandeira": "🇧🇷",
                "titulos": 3,
                "vitorias": 41,
                "anos": "1984-1994",
            },
            {
                "nome": "Alain Prost",
                "pais": "França",
                "bandeira": "🇫🇷",
                "titulos": 4,
                "vitorias": 51,
                "anos": "1980-1993",
            },
            {
                "nome": "Nigel Mansell",
                "pais": "Reino Unido",
                "bandeira": "🇬🇧",
                "titulos": 1,
                "vitorias": 31,
                "anos": "1980-1995",
            },
            {
                "nome": "Nelson Piquet",
                "pais": "Brasil",
                "bandeira": "🇧🇷",
                "titulos": 3,
                "vitorias": 23,
                "anos": "1978-1991",
            },
            {
                "nome": "Niki Lauda",
                "pais": "Áustria",
                "bandeira": "🇦🇹",
                "titulos": 3,
                "vitorias": 25,
                "anos": "1971-1985",
            },
        ],
    )


def _hist_2010():
    equipes = [
        _HE("Red Bull", "Áustria", "🇦🇹", "#3671C6", "renault_rs27", 92, 120, 88, 1750),
        _HE("McLaren", "Reino Unido", "🇬🇧", "#FF8000", "mercedes", 91, 130, 95, 1700, titulos=8),
        _HE("Ferrari", "Itália", "🇮🇹", "#E8002D", "ferrari", 89, 140, 96, 1800, proprio=True, titulos=16),
        _HE("Mercedes", "Alemanha", "🇩🇪", "#B7BEC6", "mercedes", 84, 115, 84, 1550, proprio=True),
        _HE("Williams", "Reino Unido", "🇬🇧", "#2E74C9", "cosworth", 82, 90, 88, 1400, titulos=9),
        _HE("Renault", "França", "🇫🇷", "#EDBF00", "renault_rs27", 84, 100, 84, 1500, proprio=True, titulos=2),
    ]
    pilotos = [
        # Red Bull-Renault
        _HP(
            "Sebastian Vettel",
            "VET",
            5,
            "Alemanha",
            "🇩🇪",
            23,
            "red_bull",
            "P1",
            1600,
            96,
            potencial=99,
            largada=97,
            velocidade=97,
        ),
        _HP("Mark Webber", "WEB", 2, "Austrália", "🇦🇺", 34, "red_bull", "P2", 1100, 91, ultrapassagem=93),
        # McLaren-Mercedes
        _HP("Jenson Button", "BUT", 1, "Reino Unido", "🇬🇧", 30, "mclaren", "P1", 1300, 92, chuva=96, acerto=95),
        _HP(
            "Lewis Hamilton",
            "HAM",
            4,
            "Reino Unido",
            "🇬🇧",
            25,
            "mclaren",
            "P2",
            1450,
            96,
            potencial=99,
            velocidade=97,
            chuva=97,
        ),
        # Ferrari
        _HP("Fernando Alonso", "ALO", 8, "Espanha", "🇪🇸", 29, "ferrari", "P1", 1700, 96, acerto=97, concentracao=96),
        _HP("Felipe Massa", "MAS", 6, "Brasil", "🇧🇷", 29, "ferrari", "P2", 950, 89, largada=92, potencial=92),
        # Mercedes / Williams / Renault
        _HP(
            "Michael Schumacher", "SCH", 7, "Alemanha", "🇩🇪", 41, "mercedes", "P1", 1300, 91, acerto=97, concentracao=95
        ),
        _HP("Nico Rosberg", "ROS", 9, "Alemanha", "🇩🇪", 25, "mercedes", "P2", 900, 89, potencial=94, velocidade=93),
        _HP("Nico Hülkenberg", "HUL", 10, "Alemanha", "🇩🇪", 22, "williams", "P1", 600, 85, potencial=92),
        _HP("Rubens Barrichello", "BAR", 3, "Brasil", "🇧🇷", 38, "williams", "P2", 700, 86, concentracao=95, acerto=93),
        _HP("Robert Kubica", "KUB", 11, "Polônia", "🇵🇱", 25, "renault", "P1", 950, 91, potencial=94, velocidade=95),
        _HP("Vitaly Petrov", "PET", 12, "Rússia", "🇷🇺", 25, "renault", "P2", 500, 82, potencial=87),
        # testes e mercado
        _HP(
            "Daniel Ricciardo",
            "RIC",
            14,
            "Austrália",
            "🇦🇺",
            21,
            "red_bull",
            "teste",
            300,
            78,
            potencial=90,
            ultrapassagem=89,
        ),
        _HP("Romain Grosjean", "GRO", 15, "França", "🇫🇷", 24, "renault", "teste", 320, 79, potencial=87),
        _HP("Adrian Sutil", "SUT", 16, "Alemanha", "🇩🇪", 28, None, "livre", 550, 83, chuva=90),
        _HP("Heikki Kovalainen", "KOV", 17, "Finlândia", "🇫🇮", 28, None, "livre", 500, 82, potencial=87),
        _HP("Vitantonio Liuzzi", "LIO", 18, "Itália", "🇮🇹", 30, None, "livre", 430, 80),
        _HP("Bruno Senna", "SSE", 19, "Brasil", "🇧🇷", 27, None, "livre", 400, 80, potencial=88),
        _HP("Sergio Pérez", "PER", 20, "México", "🇲🇽", 20, None, "livre", 350, 79, potencial=91, acerto=92),
    ]
    motores = [
        _fornecedor(
            "Renault RS27 V8", 94, 87, 20.0, "O V8 de Renault que dava asa vermelha — e bulha — ao grid.", None
        ),
        _fornecedor(
            "Mercedes FO108X V8", 95, 90, 24.0, "O V8 de Brixworth — potência e eficiência da nova fábrica.", "mercedes"
        ),
        _fornecedor("Ferrari 056 V8", 93, 89, 0.0, "O V8 de Maranello — referência em confiabilidade.", "ferrari"),
        _fornecedor(
            "Cosworth CA2010 V8", 87, 86, 6.0, "O V8 do retorno da Cosworth — barato para quem começava.", None
        ),
    ]
    calendario = [
        _etapa("GP do Bahrein", "Sakhr (circuito interno)", "Bahrein", "🇧🇭", 57, "14 mar", 0.60, 0.55, 2.0, 0.20),
        _etapa("GP da Austrália", "Albert Park (ruas)", "Austrália", "🇦🇺", 58, "28 mar", 0.40, 0.15, 1.8, 0.35),
        _etapa("GP da China", "Shanghai", "China", "🇨🇳", 56, "18 abr", 0.65, 0.60, 2.0, 0.45),
        _etapa("GP de Mônaco", "Circuito de Mônaco", "Mônaco", "🇲🇨", 78, "16 mai", 0.20, 0.05, 1.2, 0.22),
        _etapa("GP da Espanha", "Catalunya", "Espanha", "🇪🇸", 66, "9 mai", 0.55, 0.50, 2.1, 0.25),
        _etapa("GP do Canadá", "Circuit Gilles Villeneuve", "Canadá", "🇨🇦", 70, "13 jun", 0.55, 0.55, 1.9, 0.35),
        _etapa("GP da Grã-Bretanha", "Silverstone", "Reino Unido", "🇬🇧", 52, "11 jul", 0.60, 0.65, 2.0, 0.35),
        _etapa("GP da Alemanha", "Hockenheimring", "Alemanha", "🇩🇪", 67, "25 jul", 0.70, 0.45, 2.2, 0.45),
        _etapa("GP da Hungria", "Hungaroring", "Hungria", "🇭🇺", 70, "1 ago", 0.40, 0.35, 1.8, 0.30),
        _etapa("GP da Bélgica", "Spa-Francorchamps", "Bélgica", "🇧🇪", 44, "29 ago", 0.80, 0.70, 1.8, 0.45),
        _etapa("GP da Itália", "Monza", "Itália", "🇮🇹", 53, "12 set", 0.95, 0.80, 1.4, 0.18),
        _etapa("GP de Singapura", "Marina Bay (ruas)", "Singapura", "🇸🇬", 61, "26 set", 0.30, 0.10, 2.0, 0.70),
        _etapa("GP do Japão", "Suzuka", "Japão", "🇯🇵", 53, "10 out", 0.65, 0.60, 2.0, 0.35),
        _etapa("GP do Brasil", "Interlagos", "Brasil", "🇧🇷", 71, "7 nov", 0.55, 0.55, 2.0, 0.65),
        _etapa("GP de Abu Dhabi", "Yas Marina", "Emirados Árabes", "🇦🇪", 55, "14 nov", 0.55, 0.45, 1.9, 0.10),
    ]
    return _hist(
        _meta_hist(
            2010,
            "O ano em que Sebastian Vettel, com 23, virou o campeão mais jovem da história — "
            "no último GP, em Abu Dhabi. A Red Bull descola na asa levemente flexível, Alonso "
            "chega à Ferrari para brigar, Button defende o título pela McLaren e o pentacampeão "
            "Schumacher volta, agora de prata na Mercedes. Pontuação moderna: 25-18-15-12-10-8-6-4-2-1.",
            [25, 18, 15, 12, 10, 8, 6, 4, 2, 1],
        ),
        equipes,
        pilotos,
        motores,
        calendario,
        ["renault_rs27", "mercedes", "ferrari", "cosworth"],
        hall=[
            {
                "nome": "Ayrton Senna*",
                "pais": "Brasil",
                "bandeira": "🇧🇷",
                "titulos": 3,
                "vitorias": 41,
                "anos": "1984-1994",
            },
            {
                "nome": "Alain Prost",
                "pais": "França",
                "bandeira": "🇫🇷",
                "titulos": 4,
                "vitorias": 51,
                "anos": "1980-1993",
            },
            {
                "nome": "Nigel Mansell",
                "pais": "Reino Unido",
                "bandeira": "🇬🇧",
                "titulos": 1,
                "vitorias": 31,
                "anos": "1980-1995",
            },
            {
                "nome": "Nelson Piquet",
                "pais": "Brasil",
                "bandeira": "🇧🇷",
                "titulos": 3,
                "vitorias": 23,
                "anos": "1978-1991",
            },
            {
                "nome": "Niki Lauda",
                "pais": "Áustria",
                "bandeira": "🇦🇹",
                "titulos": 3,
                "vitorias": 25,
                "anos": "1971-1985",
            },
        ],
    )


def _hist_2020():
    equipes = [
        _HE("Mercedes", "Alemanha", "🇩🇪", "#9BA7B2", "mercedes", 95, 160, 97, 1900, proprio=True, titulos=6),
        _HE("Red Bull", "Áustria", "🇦🇹", "#3671C6", "honda", 91, 130, 90, 1750, titulos=4),
        _HE("McLaren", "Reino Unido", "🇬🇧", "#FF8000", "renault", 87, 110, 89, 1550, titulos=8),
        _HE("Ferrari", "Itália", "🇮🇹", "#E8002D", "ferrari", 85, 150, 96, 1800, proprio=True, titulos=16),
        _HE("Renault", "França", "🇫🇷", "#EDBF00", "renault", 85, 110, 84, 1550, proprio=True, titulos=2),
        _HE("Racing Point", "Reino Unido", "🇬🇧", "#FF5FA2", "mercedes", 84, 95, 80, 1400),
    ]
    pilotos = [
        # Mercedes (6º título de construtores seguido a caminho)
        _HP(
            "Lewis Hamilton",
            "HAM",
            44,
            "Reino Unido",
            "🇬🇧",
            35,
            "mercedes",
            "P1",
            1900,
            98,
            chuva=98,
            concentracao=97,
            velocidade=97,
        ),
        _HP("Valtteri Bottas", "BOT", 77, "Finlândia", "🇫🇮", 31, "mercedes", "P2", 1050, 91, largada=94),
        # Red Bull-Honda
        _HP(
            "Max Verstappen",
            "VER",
            33,
            "Países Baixos",
            "🇳🇱",
            22,
            "red_bull",
            "P1",
            1600,
            96,
            potencial=99,
            velocidade=98,
            ultrapassagem=96,
        ),
        _HP("Alexander Albon", "ALB", 23, "Tailândia", "🇹🇭", 24, "red_bull", "P2", 650, 86, potencial=91),
        # McLaren-Renault
        _HP("Carlos Sainz", "SAI", 55, "Espanha", "🇪🇸", 26, "mclaren", "P1", 850, 89, potencial=93),
        _HP("Lando Norris", "NOR", 4, "Reino Unido", "🇬🇧", 20, "mclaren", "P2", 600, 87, potencial=94, velocidade=91),
        # Ferrari
        _HP(
            "Charles Leclerc",
            "LEC",
            16,
            "Mônaco",
            "🇲🇨",
            23,
            "ferrari",
            "P1",
            1300,
            94,
            potencial=97,
            velocidade=96,
            concentracao=92,
        ),
        _HP("Sebastian Vettel", "VET", 5, "Alemanha", "🇩🇪", 33, "ferrari", "P2", 1200, 91, acerto=95, concentracao=93),
        # Renault / Racing Point
        _HP(
            "Daniel Ricciardo",
            "RIC",
            3,
            "Austrália",
            "🇦🇺",
            31,
            "renault",
            "P1",
            1000,
            92,
            ultrapassagem=95,
            potencial=94,
        ),
        _HP("Esteban Ocon", "OCO", 31, "França", "🇫🇷", 24, "renault", "P2", 650, 85, potencial=91),
        _HP("Sergio Pérez", "PER", 11, "México", "🇲🇽", 30, "racing_point", "P1", 800, 87, chuva=93, potencial=91),
        _HP("Lance Stroll", "STR", 18, "Canadá", "🇨🇦", 22, "racing_point", "P2", 450, 80, potencial=87, largada=88),
        # testes e mercado
        _HP(
            "Mick Schumacher",
            "MSC",
            68,
            "Alemanha",
            "🇩🇪",
            21,
            "ferrari",
            "teste",
            300,
            78,
            potencial=91,
            concentracao=90,
        ),
        _HP("Callum Ilott", "ILT", 47, "Reino Unido", "🇬🇧", 22, "renault", "teste", 280, 76, potencial=87),
        _HP("Fernando Alonso", "ALO", 14, "Espanha", "🇪🇸", 39, None, "livre", 900, 93, acerto=97, concentracao=96),
        _HP("Nico Hülkenberg", "HUL", 27, "Alemanha", "🇩🇪", 33, None, "livre", 550, 84, potencial=89),
        _HP("Pietro Fittipaldi", "PFI", 51, "Brasil", "🇧🇷", 24, None, "livre", 300, 77, potencial=85),
        _HP("Esteban Gutiérrez", "GUT", 10, "México", "🇲🇽", 29, None, "livre", 400, 78, potencial=86),
    ]
    motores = [
        _fornecedor(
            "Mercedes-AMG M11 EQ Performance",
            98,
            91,
            0.0,
            "O híbrido V6 dominante — seis títulos seguidos de construtores.",
            "mercedes",
        ),
        _fornecedor(
            "Honda RA620H",
            95,
            85,
            24.0,
            "O V6 híbrido de Sakura — o motor que levou Verstapan... Verstappen ao topo.",
            None,
        ),
        _fornecedor(
            "Ferrari 066",
            93,
            88,
            0.0,
            "O híbrido de Maranello — um ano difícil, mas com herança de títulos.",
            "ferrari",
        ),
        _fornecedor(
            "Renault E-Tech 20",
            92,
            87,
            21.0,
            "O híbrido da Renault em seu último ano de fornecedor (antes da Alpine).",
            "renault",
        ),
    ]
    calendario = [
        _etapa("GP da Áustria", "Red Bull Ring", "Áustria", "🇦🇹", 71, "5 jul", 0.75, 0.75, 1.7, 0.30),
        _etapa("GP da Hungria", "Hungaroring", "Hungria", "🇭🇺", 70, "19 jul", 0.40, 0.35, 1.8, 0.30),
        _etapa("GP da Grã-Bretanha", "Silverstone", "Reino Unido", "🇬🇧", 52, "2 ago", 0.60, 0.65, 2.0, 0.35),
        _etapa("GP da Espanha", "Catalunya", "Espanha", "🇪🇸", 66, "16 ago", 0.55, 0.50, 2.1, 0.25),
        _etapa("GP da Bélgica", "Spa-Francorchamps", "Bélgica", "🇧🇪", 44, "30 ago", 0.80, 0.70, 1.8, 0.45),
        _etapa("GP da Itália", "Monza", "Itália", "🇮🇹", 53, "6 set", 0.95, 0.80, 1.4, 0.18),
        _etapa("GP da Toscana", "Mugello", "Itália", "🇮🇹", 59, "13 set", 0.60, 0.55, 2.2, 0.35),
        _etapa("GP da Rússia", "Sochi Autodrom", "Rússia", "🇷🇺", 53, "27 set", 0.55, 0.35, 1.8, 0.25),
        _etapa("GP da Eifel", "Nürburgring", "Alemanha", "🇩🇪", 60, "11 out", 0.60, 0.55, 1.9, 0.45),
        _etapa("GP de Portugal", "Portimão (Algarve)", "Portugal", "🇵🇹", 66, "25 out", 0.55, 0.55, 2.1, 0.35),
        _etapa("GP da Emília-Romanha", "Imola", "Itália", "🇮🇹", 63, "1 nov", 0.60, 0.45, 1.9, 0.30),
        _etapa("GP da Turquia", "Istanbul Park", "Turquia", "🇹🇷", 58, "15 nov", 0.55, 0.50, 2.4, 0.60),
        _etapa("GP do Bahrein", "Sakhir", "Bahrein", "🇧🇭", 57, "29 nov", 0.60, 0.55, 2.0, 0.20),
        _etapa("GP de Abu Dhabi", "Yas Marina", "Emirados Árabes", "🇦🇪", 58, "13 dez", 0.55, 0.45, 1.9, 0.10),
    ]
    return _hist(
        _meta_hist(
            2020,
            "A temporada da pandemia: Hamilton iguala Schumacher com o sétimo título e a Mercedes "
            "domina um calendário remendado — sem Índia, sem China, sem Canadá e sem Brasil, e com "
            "novidades como Mugello, Portimão e Istambul. Pontuação 25-18-15-12-10-8-6-4-2-1.",
            [25, 18, 15, 12, 10, 8, 6, 4, 2, 1],
        ),
        equipes,
        pilotos,
        motores,
        calendario,
        ["mercedes", "honda", "ferrari", "renault"],
        hall=[
            {
                "nome": "Michael Schumacher",
                "pais": "Alemanha",
                "bandeira": "🇩🇪",
                "titulos": 7,
                "vitorias": 91,
                "anos": "1991-2012",
            },
            {
                "nome": "Juan Manuel Fangio",
                "pais": "Argentina",
                "bandeira": "🇦🇷",
                "titulos": 5,
                "vitorias": 24,
                "anos": "1950-1958",
            },
            {
                "nome": "Ayrton Senna*",
                "pais": "Brasil",
                "bandeira": "🇧🇷",
                "titulos": 3,
                "vitorias": 41,
                "anos": "1984-1994",
            },
            {
                "nome": "Alain Prost",
                "pais": "França",
                "bandeira": "🇫🇷",
                "titulos": 4,
                "vitorias": 51,
                "anos": "1980-1993",
            },
            {
                "nome": "Jim Clark",
                "pais": "Reino Unido",
                "bandeira": "🇬🇧",
                "titulos": 2,
                "vitorias": 25,
                "anos": "1960-1968",
            },
        ],
    )


_HIST_BUILDERS = {
    1950: _hist_1950,
    1960: _hist_1960,
    1970: _hist_1970,
    1980: _hist_1980,
    1990: _hist_1990,
    2000: _hist_2000,
    2010: _hist_2010,
    2020: _hist_2020,
}
_HIST_CACHE = {}


def db_f1_historica(ano):
    """DB da temporada histórica (1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020).
    Construída uma vez e em cache; ano desconhecido cai na de 1950."""
    try:
        ano = int(ano)
    except (TypeError, ValueError):
        ano = 1950
    if ano not in _HIST_BUILDERS:
        ano = 1950
    if ano not in _HIST_CACHE:
        _HIST_CACHE[ano] = _HIST_BUILDERS[ano]()
    return _HIST_CACHE[ano]
