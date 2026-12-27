"""Stock Car 2026: SUVs V8, sprint + principal por fim de semana."""

import copy

import dados2026 as _f1

from ._base import _equipe, _etapa, _fallback, _fornecedor, _piloto
from ._pontuacao import PONTOS_STOCK_PRINCIPAL, PONTOS_STOCK_SPRINT


# =====================================================================
#  DB STOCK CAR PRO SERIES 2026
# =====================================================================
def db_stock_2026():
    def E(nome, mot, nivel, caixa, prest, inv, cor="#888888", completo=None, titulos=0):
        return _equipe(
            nome, "Brasil", "🇧🇷", cor, mot, nivel, caixa, prest, inv, nome_completo=completo or nome, titulos=titulos
        )

    equipes = [
        E("Eurofarma RC", "mitsubishi_stock", 93, 70, 95, 950, "#F6C90E"),
        E("A.Mattheis Vogel", "chevrolet_stock", 91, 65, 92, 900, "#D22630"),
        E("Full Time Gazoo", "toyota_stock", 89, 66, 90, 880, "#EB0A1E", "Full Time Toyota Gazoo Racing"),
        E("Blau Motorsport", "mitsubishi_stock", 88, 58, 86, 800, "#0057B8"),
        E("Mercado Livre Racing", "toyota_stock", 88, 68, 88, 900, "#FFE600"),
        E("Time Lubrax TMG", "chevrolet_stock", 88, 60, 87, 820, "#00A859"),
        E("Cavaleiro Sports", "chevrolet_stock", 87, 55, 84, 780, "#111111"),
        E("Scuderia Bandeiras", "mitsubishi_stock", 86, 56, 85, 800, "#8A1538"),
        E("Crown Racing", "toyota_stock", 84, 52, 80, 720, "#F26522"),
        E("CAR Racing", "toyota_stock", 83, 50, 78, 700, "#5B2D90"),
        E("A.Mattheis TMG", "toyota_stock", 83, 54, 82, 740, "#0072CE"),
        E("Scuderia Chiarelli", "chevrolet_stock", 82, 50, 80, 700, "#B58500"),
        E("RC Team", "mitsubishi_stock", 82, 48, 76, 680, "#666666"),
        E("Car Racing Sports", "mitsubishi_stock", 81, 46, 74, 650, "#2E7D6B"),
        E("Scuderia Bandeiras Sports", "chevrolet_stock", 84, 54, 83, 760, "#34495E"),
        E("SG28 Racing", "mitsubishi_stock", 78, 44, 68, 600, "#D6336C"),
    ]
    P = lambda n, s, num, idade, eq, papel, sal, ovr, **k: _piloto(
        n, s, num, "Brasil", "🇧🇷", idade, eq, papel, sal, ovr, **k
    )
    pilotos = [
        P("Felipe Fraga", "FRA", 1, 30, "eurofarma_rc", "P1", 220, 94, velocidade=97),
        P("Gaetano di Mauro", "MAU", 11, 28, "eurofarma_rc", "P2", 180, 91, concentracao=94),
        P("Gabriel Casagrande", "CAS", 83, 31, "a_mattheis_vogel", "P1", 210, 93),
        P("Lucas Foresti", "FOR", 12, 33, "a_mattheis_vogel", "P2", 120, 86),
        P("Ricardo Zonta", "ZON", 10, 50, "full_time_gazoo", "P1", 150, 88, acerto=95, auge=(25, 38)),
        P("Alfredo Ibiapina", "IBI", 80, 17, "full_time_gazoo", "P2", 40, 79, potencial=91, auge=(23, 31)),
        P("Daniel Serra", "SERI", 29, 42, "blau_motorsport", "P1", 190, 92, chuva=95, concentracao=95),
        P("Allam Khodair", "KHO", 18, 45, "blau_motorsport", "P2", 130, 87, auge=(25, 38)),
        P("Thiago Camilo", "CAM", 21, 41, "mercado_livre_racing", "P1", 180, 90),
        P("César Ramos", "RAM", 30, 38, "mercado_livre_racing", "P2", 140, 88),
        P("Hélio Castroneves", "HEL", 6, 51, "mercado_livre_racing", "P3", 160, 85, concentracao=93, auge=(25, 38)),
        P("Felipe Massa", "MAS", 19, 45, "time_lubrax_tmg", "P1", 200, 88, chuva=91, auge=(25, 37)),
        P("Júlio Campos", "JUL", 4, 44, "time_lubrax_tmg", "P2", 130, 87, auge=(25, 37)),
        P("Guilherme Salas", "SAL", 85, 31, "cavaleiro_sports", "P1", 130, 89),
        P("Ricardo Maurício", "RIC", 90, 47, "cavaleiro_sports", "P2", 150, 89, concentracao=94, auge=(25, 38)),
        P("Nelson Piquet Jr.", "PIQ", 33, 41, "scuderia_bandeiras", "P1", 150, 87),
        P("Rafael Suzuki", "SUZ", 8, 39, "scuderia_bandeiras", "P2", 120, 87, concentracao=92),
        P("Arthur Leist", "LEI", 81, 24, "crown_racing", "P1", 90, 85, potencial=91),
        P("Lucas Kohl", "KOH", 95, 28, "crown_racing", "P2", 70, 82),
        P("Rafael Reis", "RAFI", 301, 24, "car_racing", "P1", 80, 84, potencial=90),
        P("Leonardo Reis", "LEO", 293, 22, "car_racing", "P2", 50, 81, potencial=89, auge=(24, 31)),
        P("Enzo Elias", "ELI", 73, 24, "a_mattheis_tmg", "P1", 90, 86, potencial=92),
        P("Renan Guerra", "REN", 99, 36, "a_mattheis_tmg", "P2", 60, 80),
        P("Cacá Bueno", "CAC", 0, 51, "scuderia_chiarelli", "P1", 170, 86, concentracao=95, acerto=94, auge=(25, 38)),
        P("André Moraes Jr.", "AND", 22, 26, "scuderia_chiarelli", "P2", 50, 79, potencial=86),
        P("Sérgio Sette Câmara", "SET", 7, 27, "rc_team", "P1", 110, 86, potencial=91, chuva=90),
        P("Zezinho Mugiatti", "MUG", 38, 22, "rc_team", "P2", 60, 83, potencial=90, auge=(24, 31)),
        P("Felipe Baptista", "BAP", 121, 26, "car_racing_sports", "P1", 90, 86),
        P("Vicente Orige", "ORI", 444, 39, "car_racing_sports", "P2", 80, 83),
        P(
            "Rubens Barrichello",
            "RUBI",
            111,
            53,
            "scuderia_bandeiras_sports",
            "P1",
            190,
            87,
            chuva=96,
            acerto=96,
            auge=(25, 38),
        ),
        P("Átila Abreu", "ATI", 51, 39, "scuderia_bandeiras_sports", "P2", 120, 85, ultrapassagem=90),
        P("Tatiana Calderón", "TATI", 25, 33, "sg28_racing", "P1", 80, 82, pais_ignora=None)
        if False
        else _piloto("Tatiana Calderón", "TATI", 25, "Colômbia", "🇨🇴", 33, "sg28_racing", "P1", 80, 82),
        P("Bruna Tomaselli", "BRU", 97, 28, "sg28_racing", "P2", 50, 79, potencial=87),
        P("Felipe Barrichello Bartz", "BART", 24, 20, "sg28_racing", "P3", 45, 81, potencial=90, auge=(23, 31)),
        # mercado / Stock Light
        P("Dudu Barrichello", "DUDU", 91, 24, None, "livre", 70, 84, potencial=89),
        P("Vitor Baptista", "VIT", 120, 28, None, "livre", 60, 82),
        P("Diego Nunes", "DI", 70, 39, None, "livre", 70, 83),
        P("Bia Figueiredo", "BIA", 100, 41, None, "livre", 60, 81),
        P("Pedro Cardoso", "PED", 143, 26, None, "livre", 40, 79, potencial=87),
        P("Matheus Leist", "MAT", 81, 28, None, "livre", 50, 80),
    ]
    motores = [
        _fornecedor("Toyota Corolla Cross", 94, 90, 9.0, "SUV da Toyota com o retorno do V8 aspirado em 2026."),
        _fornecedor("Mitsubishi Eclipse Cross", 94, 89, 9.0, "O SUV da Mitsubishi, campeão de 2025 com Felipe Fraga."),
        _fornecedor("Chevrolet Tracker", 93, 90, 8.5, "O Tracker V8 — a maior torcida do Brasil empurrando junto."),
        _fallback("Carro da organização (compulsório)"),
    ]
    for m, mid in zip(motores, ["toyota_stock", "mitsubishi_stock", "chevrolet_stock", "fia"], strict=True):
        m["id"] = mid
    calendario = [
        _etapa(
            "Etapa de Curvelo",
            "Circuito dos Cristais, Curvelo-MG",
            "Brasil",
            "🇧🇷",
            20,
            "8 mar",
            0.5,
            0.5,
            2.0,
            0.25,
            True,
        ),
        _etapa(
            "Etapa de Cascavel", "Autódromo de Cascavel-PR", "Brasil", "🇧🇷", 32, "29 mar", 0.65, 0.55, 2.2, 0.3, True
        ),
        _etapa(
            "Etapa de Interlagos", "Interlagos, São Paulo-SP", "Brasil", "🇧🇷", 28, "26 abr", 0.55, 0.7, 2.0, 0.35, True
        ),
        _etapa(
            "Etapa de Goiânia",
            "Autódromo Ayrton Senna, Goiânia-GO",
            "Brasil",
            "🇧🇷",
            30,
            "17 mai",
            0.6,
            0.6,
            2.1,
            0.15,
            True,
        ),
        _etapa(
            "Etapa de Cuiabá (noturna)",
            "Autódromo de Cuiabá-MT",
            "Brasil",
            "🇧🇷",
            26,
            "20 jun",
            0.55,
            0.5,
            1.9,
            0.05,
            True,
        ),
        _etapa(
            "Etapa do Velocitta", "Velocitta, Mogi Guaçu-SP", "Brasil", "🇧🇷", 24, "26 jul", 0.4, 0.35, 2.3, 0.2, True
        ),
        _etapa(
            "Etapa de Santa Cruz do Sul",
            "Autódromo de Santa Cruz do Sul-RS",
            "Brasil",
            "🇧🇷",
            26,
            "9 ago",
            0.5,
            0.45,
            2.0,
            0.35,
            True,
        ),
        _etapa(
            "Etapa de Curvelo II",
            "Circuito dos Cristais, Curvelo-MG",
            "Brasil",
            "🇧🇷",
            20,
            "6 set",
            0.5,
            0.5,
            2.0,
            0.2,
            True,
        ),
        _etapa(
            "Corrida de Duplas — Brasília",
            "Autódromo de Brasília-DF",
            "Brasil",
            "🇧🇷",
            24,
            "27 set",
            0.55,
            0.55,
            1.9,
            0.15,
            True,
        ),
        _etapa(
            "Corrida Endurance — Cascavel",
            "Autódromo de Cascavel-PR",
            "Brasil",
            "🇧🇷",
            75,
            "18 out",
            0.6,
            0.55,
            2.6,
            0.3,
            True,
        ),
        _etapa(
            "Corrida do Milhão — Velopark",
            "Velopark, Nova Santa Rita-RS",
            "Brasil",
            "🇧🇷",
            34,
            "15 nov",
            0.45,
            0.4,
            2.0,
            0.3,
            True,
        ),
        _etapa(
            "Super Final — Interlagos",
            "Interlagos, São Paulo-SP",
            "Brasil",
            "🇧🇷",
            28,
            "13 dez",
            0.55,
            0.7,
            2.0,
            0.4,
            True,
        ),
    ]
    hall = [
        {
            "nome": "Ingo Hoffmann",
            "pais": "Brasil",
            "bandeira": "🇧🇷",
            "titulos": 12,
            "vitorias": 77,
            "anos": "1979-2008",
        },
        {
            "nome": "Cacá Bueno* (em atividade)",
            "pais": "Brasil",
            "bandeira": "🇧🇷",
            "titulos": 5,
            "vitorias": 37,
            "anos": "2002-",
        },
        {"nome": "Paulo Gomes", "pais": "Brasil", "bandeira": "🇧🇷", "titulos": 4, "vitorias": 27, "anos": "1979-2003"},
        {"nome": "Chico Serra", "pais": "Brasil", "bandeira": "🇧🇷", "titulos": 3, "vitorias": 33, "anos": "1981-2007"},
        {
            "nome": "Daniel Serra* (em atividade)",
            "pais": "Brasil",
            "bandeira": "🇧🇷",
            "titulos": 3,
            "vitorias": 27,
            "anos": "2013-",
        },
        {
            "nome": "Gabriel Casagrande* (em atividade)",
            "pais": "Brasil",
            "bandeira": "🇧🇷",
            "titulos": 3,
            "vitorias": 17,
            "anos": "2013-",
        },
        {
            "nome": "Ricardo Maurício* (em atividade)",
            "pais": "Brasil",
            "bandeira": "🇧🇷",
            "titulos": 3,
            "vitorias": 34,
            "anos": "2004-",
        },
        {"nome": "Marcos Gomes", "pais": "Brasil", "bandeira": "🇧🇷", "titulos": 1, "vitorias": 17, "anos": "2005-2023"},
    ]
    return {
        "meta": {
            "id": "stock_2026",
            "nome": "Stock Car 2026",
            "categoria": "Stock Car Pro Series",
            "ano": 2026,
            "descricao": "A maior categoria do Brasil: SUVs V8, 34 carros, sprint no sábado e principal no domingo, Corrida do Milhão e até prova Endurance.",
            "rotulo_fornecedor": "Montadora",
            "rotulo_corrida2": "Corrida sprint",
            "pontos_corrida": list(PONTOS_STOCK_PRINCIPAL),
            "pontos_corrida2": list(PONTOS_STOCK_SPRINT),
            "importancia_carro_sugerida": 0.40,
            "fator_pontos_bonus": 0.35,
            "pontua_abandono": False,
        },
        "equipes": equipes,
        "pilotos": pilotos,
        "motores": motores,
        "calendario": calendario,
        "hall_da_fama": hall,
        "patrocinadores": copy.deepcopy(_f1.PATROCINADORES),
    }
