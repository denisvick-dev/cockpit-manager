"""Armazenamento: escrita atômica, slots por usuário, índice e sanitização."""

import json
import os

import pytest

import armazenamento
import simulacao as sim


def _save_minimo(game):
    return game


def test_salvar_e_atomoico_e_nao_deixa_temporarios(game, tmp_path, monkeypatch):
    monkeypatch.setattr(armazenamento, "PASTA_SAVES", str(tmp_path))
    caminho = armazenamento.salvar(game, "slot")
    assert os.path.exists(caminho)
    arquivos = os.listdir(os.path.dirname(caminho))
    assert not [a for a in arquivos if a.startswith(".tmp_")]
    # o conteúdo é JSON válido e íntegro
    with open(caminho, encoding="utf-8") as fh:
        assert json.load(fh)["versao"] == armazenamento.VERSAO_SAVE


def test_falha_na_escrita_preserva_o_slot_anterior(game, tmp_path, monkeypatch):
    monkeypatch.setattr(armazenamento, "PASTA_SAVES", str(tmp_path))
    caminho = armazenamento.salvar(game, "slot")
    with open(caminho, encoding="utf-8") as fh:
        antes = fh.read()

    def _explodir(*_a, **_k):
        raise OSError("disco cheio")

    monkeypatch.setattr(armazenamento.os, "replace", _explodir)
    with pytest.raises(OSError):
        armazenamento.salvar(game, "slot")

    with open(caminho, encoding="utf-8") as fh:
        assert fh.read() == antes  # slot anterior intacto, sem JSON truncado
    assert not [a for a in os.listdir(os.path.dirname(caminho)) if a.startswith(".tmp_")]


def test_slots_ficam_separados_por_usuario(game, tmp_path, monkeypatch):
    monkeypatch.setattr(armazenamento, "PASTA_SAVES", str(tmp_path))
    armazenamento.salvar(game, "mesmo_nome", usuario="ana")
    armazenamento.salvar(game, "mesmo_nome", usuario="bruno")

    assert os.path.exists(tmp_path / "ana" / "mesmo_nome.json")
    assert os.path.exists(tmp_path / "bruno" / "mesmo_nome.json")
    assert [s["nome"] for s in armazenamento.listar_saves("ana")] == ["mesmo_nome"]
    assert [s["nome"] for s in armazenamento.listar_saves("bruno")] == ["mesmo_nome"]

    armazenamento.apagar("mesmo_nome", usuario="ana")
    assert armazenamento.listar_saves("ana") == []
    assert armazenamento.listar_saves("bruno")  # o do outro não foi afetado


def test_listar_saves_usa_indice_e_atualiza_quando_o_arquivo_muda(game, tmp_path, monkeypatch):
    monkeypatch.setattr(armazenamento, "PASTA_SAVES", str(tmp_path))
    caminho = armazenamento.salvar(game, "slot")
    indice = armazenamento.caminho_indice()
    assert os.path.exists(indice)

    primeiro = armazenamento.listar_saves()
    assert primeiro[0]["ano"] == game["ano"]

    # save alterado por fora (outra versão do jogo): o índice não pode mentir
    game["rodada"] = 7
    with open(caminho, "w", encoding="utf-8") as fh:
        fh.write(armazenamento.serializar(game, identado=True))
    depois = armazenamento.listar_saves()
    assert depois[0]["rodada"] == 8


def test_auto_save_info_nao_quebra_com_indice_corrompido(game, tmp_path, monkeypatch):
    monkeypatch.setattr(armazenamento, "PASTA_SAVES", str(tmp_path))
    armazenamento.auto_salvar(game)
    with open(armazenamento.caminho_indice(), "w", encoding="utf-8") as fh:
        fh.write("{ quebrado")
    info = armazenamento.auto_save_info()
    assert info is not None and info["ano"] == game["ano"]


def test_serializar_nao_altera_o_game_em_memoria(game):
    game.pop("versao", None)
    texto = armazenamento.serializar(game)
    assert "versao" not in game  # a versão é carimbada numa cópia rasa
    assert json.loads(texto)["versao"] == armazenamento.VERSAO_SAVE


def test_desserializar_rejeita_json_invalido_com_mensagem_clara():
    with pytest.raises(ValueError, match="JSON"):
        armazenamento.desserializar("{ não é json")


# ------------------------------------------------------------------ segurança
def test_migracao_limpa_marcacoes_de_texto_de_fora(game):
    jogo = json.loads(armazenamento.serializar(game))
    jogo["equipes"][0]["nome"] = "<img src=x onerror=alert(1)>"
    jogo["equipes"][0]["cor"] = "red;background:url(x)"
    jogo["pilotos"][0]["nome"] = "<script>alert(2)</script>"
    jogo["calendario"][0]["gp"] = "<svg onload=alert(3)>"
    jogo["noticias"].append({"texto": "<b>outra</b> notícia", "ano": 2026, "rodada": 1})

    migrado, avisos = armazenamento.migrar_save(jogo)

    assert "<" not in migrado["equipes"][0]["nome"]
    assert "<" not in migrado["pilotos"][0]["nome"]
    assert "<" not in migrado["calendario"][0]["gp"]
    assert "<" not in migrado["noticias"][-1]["texto"]
    assert migrado["equipes"][0]["cor"] == "#3366FF"  # cor fora do padrão hex
    assert any("segurança" in a for a in avisos)


def test_migracao_preserva_texto_normal_com_e_comercial(game):
    jogo = json.loads(armazenamento.serializar(game))
    jogo["equipes"][0]["nome"] = "A&B Racing"
    migrado, _ = armazenamento.migrar_save(jogo)
    # '&' não vira entidade: o mesmo nome aparece em selectbox e em HTML
    assert migrado["equipes"][0]["nome"] == "A&B Racing"


def test_persistente_e_aviso_do_ambiente(monkeypatch):
    for var in ("STREAMLIT_SHARING_MODE", "STREAMLIT_CLOUD", "ST_CLOUD", "CM_STORAGE"):
        monkeypatch.delenv(var, raising=False)
    assert armazenamento.persistente() is True
    assert armazenamento.aviso_ambiente() is None

    monkeypatch.setenv("STREAMLIT_SHARING_MODE", "true")
    assert armazenamento.persistente() is False
    assert "Baixar save" in armazenamento.aviso_ambiente()

    monkeypatch.setenv("CM_STORAGE", "disco")
    assert armazenamento.persistente() is True


def test_raiz_dados_respeita_cm_data_dir(monkeypatch, tmp_path):
    monkeypatch.setenv("CM_DATA_DIR", str(tmp_path))
    monkeypatch.setattr(armazenamento, "PASTA_SAVES", "saves")
    assert armazenamento.raiz_dados() == str(tmp_path)
    assert armazenamento.pasta_saves().startswith(str(tmp_path))


# ------------------------------------------------------------------ histórico
def test_pagina_save_oferece_csv_do_historico(app_com_jogo, game):
    """Com corridas no histórico, a aba de download traz o export de carreira."""
    for etapa in game["calendario"][:2]:
        grid = sim.simular_classificacao(game, etapa, False)
        resultado, _ = sim.simular_corrida(game, etapa, grid, {}, False)
        sim.aplicar_resultado(game, etapa, grid, resultado, False)

    app = app_com_jogo
    app.session_state["menu"] = "💾 Salvar / Carregar"
    app.run()

    assert not app.exception
    assert any("Exportar histórico" in d.label for d in app.download_button)


def test_resultado_salvo_nao_guarda_grid_nem_eventos(game, etapa):
    grid = sim.simular_classificacao(game, etapa, False)
    resultado, eventos = sim.simular_corrida(game, etapa, grid, {}, False)
    sim.aplicar_resultado(game, etapa, grid, resultado, False, eventos=eventos)
    registro = game["resultados"][-1]
    assert "grid" not in registro
    assert "eventos" not in registro
    assert registro["resultado"][0]["estrategia"]  # o que as telas leem continua


def test_compactar_historico_encolhe_e_preserva_o_que_as_telas_usam(game):
    etapas = game["calendario"][:2]
    for etapa in etapas:
        grid = sim.simular_classificacao(game, etapa, False)
        resultado, _ = sim.simular_corrida(game, etapa, grid, {}, False)
        sim.aplicar_resultado(game, etapa, grid, resultado, False)

    antes = len(armazenamento.serializar(game))
    piloto_id = game["resultados"][-1]["resultado"][0]["piloto_id"]

    game["ano"] += 2  # simula duas temporadas depois
    assert sim.compactar_historico(game) == 2
    depois = len(armazenamento.serializar(game))

    assert depois < antes
    linha = game["resultados"][0]["resultado"][0]
    assert "estrategia" not in linha
    assert {"piloto_id", "pos", "pontos", "dnf"} <= set(linha)
    # a forma recente do piloto (1·3·2·5·D) continua funcionando
    assert sim.ultimas_corridas(game, piloto_id)
    # idempotente
    assert sim.compactar_historico(game) == 0


def test_historico_carreira_exporta_todas_as_temporadas(game):
    for etapa in game["calendario"][:2]:
        grid = sim.simular_classificacao(game, etapa, False)
        resultado, _ = sim.simular_corrida(game, etapa, grid, {}, False)
        sim.aplicar_resultado(game, etapa, grid, resultado, False)
    game["ano"] += 2
    sim.compactar_historico(game)

    linhas = sim.historico_carreira(game)

    assert len(linhas) == 2 * len(sim.titulares(game))
    assert {"Temporada", "GP", "Piloto", "Posição", "Pontos"} <= set(linhas[0])
    assert all(l["Temporada"] == game["ano"] - 2 for l in linhas)
    # o CSV sai com BOM e ';' (Excel pt-BR)
    import pandas as pd

    bruto = armazenamento.csv_bytes(pd.DataFrame(linhas))
    assert bruto.startswith(b"\xef\xbb\xbf") and b";" in bruto


# ------------------------------------------------- bugs encontrados na revisão
def test_gerente_de_save_compartilhado_e_sanitizado(game):
    """`gerente` é texto livre que viaja no save e vai para HTML no Escritório."""
    import json

    jogo = json.loads(armazenamento.serializar(game))
    jogo["gerente"] = "<img src=x onerror=alert(document.cookie)>"

    migrado, avisos = armazenamento.migrar_save(jogo)

    assert "<" not in migrado["gerente"]
    assert migrado["gerente"] == "img src=x onerror=alert(document.cookie)"
    assert any("segurança" in a for a in avisos)


def test_save_antigo_sem_semente_nao_quebra_o_motor(game):
    """Save de versão anterior sem semente/contador_rng derrubava no 1º sorteio."""
    import json

    jogo = json.loads(armazenamento.serializar(game))
    for chave in ("semente", "contador_rng"):
        jogo.pop(chave, None)

    migrado, _ = armazenamento.migrar_save(jogo)

    assert migrado["contador_rng"] == 0
    rng = sim._rng(migrado)  # antes: KeyError: 'contador_rng'
    assert rng.random() >= 0


def test_schema_minimo_garante_tudo_que_o_motor_le(game):
    """Todo `game["x"]` do motor tem de existir num save migrado de versão antiga.

    Guarda a classe do bug do `contador_rng`: a migração preenche `_padroes()`, e
    um campo lido com colchetes que não está nem lá nem no jogo novo derruba a
    carreira no meio da temporada.
    """
    import ast
    import os

    sim.simular_etapas(game, quantas=1)  # materializa os campos criados preguiçosamente
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(raiz, "simulacao.py"), encoding="utf-8") as fh:
        arvore = ast.parse(fh.read())

    lidas = set()
    for no in ast.walk(arvore):
        if not (isinstance(no, ast.Subscript) and isinstance(no.value, ast.Name)):
            continue
        if no.value.id != "game" or not isinstance(no.slice, ast.Constant):
            continue
        if isinstance(no.slice.value, str):
            lidas.add(no.slice.value)

    assert lidas, "nenhum game[...] encontrado no motor — o teste perdeu a graça"
    garantidas = set(game) | set(armazenamento._padroes())
    assert lidas <= garantidas, f"sem garantia na migração: {sorted(lidas - garantidas)}"


def test_slot_salvo_aparece_na_tela_inicial(app_com_jogo, tmp_path, monkeypatch):
    """Tela de Salvar e tela inicial têm de olhar a MESMA pasta de slots."""
    from paginas import inicio as pagina_inicio
    from paginas import save as pagina_save

    monkeypatch.setattr(armazenamento, "PASTA_SAVES", str(tmp_path))
    # identidade diferente do padrão ("local"): se alguma tela esquecer
    # identidade(), ela olha saves/local/ e o slot some
    for modulo in (pagina_inicio, pagina_save):
        monkeypatch.setattr(modulo, "identidade", lambda: "ana")

    app = app_com_jogo
    app.session_state["menu"] = "💾 Salvar / Carregar"
    app.run()
    app.text_input(key="slot_nome").set_value("carreira_ana").run()
    app.button(key="slot_salvar").click().run()
    assert not app.exception
    assert (tmp_path / "ana" / "carreira_ana.json").exists()

    app.session_state["game"] = None
    app.run()
    assert not app.exception
    # AppTest expõe os rótulos (já passados pelo format_func), não os valores
    opcoes = app.selectbox(key="inicio_slot").options
    assert len(opcoes) == 1 and "carreira_ana" in opcoes[0]


def test_nome_digitado_na_tela_inicial_entra_limpo_no_jogo(app):
    """O nome do gerente é HTML de verdade na tela: entra limpo no jogo, não escapa do escape.

    Fecha a porta na entrada (a sanitização na carga cobre saves vindos de fora).
    """
    app.text_input[0].set_value("<img src=x onerror=alert(1)> Ana").run()
    assert not app.exception

    app.button[[b.label for b in app.button].index("🚥 Iniciar carreira")].click().run()
    assert not app.exception

    assert app.session_state["game"]["gerente"] == "img src=x onerror=alert(1) Ana"


def test_metadados_do_slot_trazem_posicao_e_pontos(game):
    """A comparação de carreiras lê posição/pontos/caixa do índice, sem abrir o save inteiro."""
    from paginas.inicio import _linhas_comparacao, _melhor_carreira

    g = sim.criar_novo_jogo(
        game["equipes"][0]["id"], semente=31, db_dados=sim._db_legado_f1()
    )
    for _ in range(3):
        sim.simular_etapas(g, quantas=1)
    armazenamento.salvar(g, "carreira_p1", "ana")
    g2 = sim.criar_novo_jogo(game["equipes"][4]["id"], semente=32, db_dados=sim._db_legado_f1())
    armazenamento.salvar(g2, "carreira_p2", "ana")

    slots = armazenamento.listar_saves("ana")
    assert len(slots) == 2
    for s in slots:
        assert s["posicao"] and 1 <= s["posicao"] <= len(g["equipes"])
        assert s["pontos"] is not None and s["caixa"] is not None

    linhas = _linhas_comparacao(slots)
    assert len(linhas) == 2
    assert {"Slot", "Equipe", "Posição", "Pontos", "Caixa", "Títulos"} <= set(linhas[0])

    melhor = _melhor_carreira(slots)
    assert melhor["nome"] in {s["nome"] for s in slots}
    assert melhor["posicao"] == min(s["posicao"] for s in slots)


def test_comparacao_sem_posicao_nao_escolhe_melhor():
    from paginas.inicio import _melhor_carreira

    assert _melhor_carreira([{"nome": "a", "posicao": None, "pontos": None}]) is None
    assert _melhor_carreira([]) is None
