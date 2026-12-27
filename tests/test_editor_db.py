"""Editor de DBs: tabelas editáveis, reconstrução, validação e persistência."""

import json
import os

import pandas as pd
import pytest

import dbs
import editor_db


@pytest.fixture()
def db_f1():
    return dbs.db_f1_2026()


def _reconstruir(db_dados, **parciais):
    """Passa a DB pelas tabelas do editor e volta (é o que o botão Validar faz)."""
    tabelas = {
        "meta": dict(db_dados["meta"]),
        "dfe": editor_db.df_equipes(db_dados),
        "dfp": editor_db.df_pilotos(db_dados),
        "dfc": editor_db.df_calendario(db_dados),
        "dfm": editor_db.df_fornecedores(db_dados),
    }
    tabelas.update(parciais)
    return editor_db.reconstruir(
        tabelas["meta"], tabelas["dfe"], tabelas["dfp"], tabelas["dfc"], tabelas["dfm"], db_dados
    )


def test_ida_e_volta_pelas_tabelas_devolve_uma_db_valida(db_f1):
    norm, erros, _ = dbs.validar_e_normalizar(_reconstruir(db_f1))

    assert erros == []
    assert norm is not None
    assert len(norm["equipes"]) == len(db_f1["equipes"])
    assert len(norm["pilotos"]) == len(db_f1["pilotos"])
    assert len(norm["calendario"]) == len(db_f1["calendario"])


def test_reconstruir_preserva_nomes_e_atributos_do_piloto(db_f1):
    original = db_f1["pilotos"][0]
    norm, _, _ = dbs.validar_e_normalizar(_reconstruir(db_f1))
    mesmo = next(p for p in norm["pilotos"] if p["nome"] == original["nome"])

    assert mesmo["atributos"] == original["atributos"]
    assert mesmo["idade"] == original["idade"]
    assert mesmo["papel"] == original["papel"]


def test_linha_em_branco_digitada_no_editor_e_descartada(db_f1):
    dfe = pd.concat([editor_db.df_equipes(db_f1), pd.DataFrame([{"Nome": ""}])], ignore_index=True)
    dfp = pd.concat([editor_db.df_pilotos(db_f1), pd.DataFrame([{"Nome": "  "}])], ignore_index=True)
    dfc = pd.concat([editor_db.df_calendario(db_f1), pd.DataFrame([{"Etapa": ""}])], ignore_index=True)
    dfm = pd.concat([editor_db.df_fornecedores(db_f1), pd.DataFrame([{"Nome": None}])], ignore_index=True)

    bruta = _reconstruir(db_f1, dfe=dfe, dfp=dfp, dfc=dfc, dfm=dfm)

    assert len(bruta["equipes"]) == len(db_f1["equipes"])
    assert len(bruta["pilotos"]) == len(db_f1["pilotos"])
    assert len(bruta["calendario"]) == len(db_f1["calendario"])
    assert len(bruta["motores"]) == len(editor_db.df_fornecedores(db_f1))


def test_texto_digitado_no_editor_e_sanitizado_na_validacao(db_f1):
    """Quem edita uma DB também pode colar marcação — não pode virar HTML."""
    dfe = editor_db.df_equipes(db_f1).copy()
    nome_antes = dfe.loc[0, "Nome"]
    dfe.loc[0, "Nome"] = "<img src=x onerror=alert(1)>"
    dfe.loc[0, "Cor"] = "red;background:url(x)"
    # renomear a equipe no editor leva os pilotos junto (eles apontam pelo nome)
    dfp = editor_db.df_pilotos(db_f1).copy()
    dfp.loc[dfp["Equipe"] == nome_antes, "Equipe"] = dfe.loc[0, "Nome"]

    norm, erros, _ = dbs.validar_e_normalizar(_reconstruir(db_f1, dfe=dfe, dfp=dfp))

    assert erros == []
    assert "<" not in norm["equipes"][0]["nome"]
    assert norm["equipes"][0]["cor"] == "#3366FF"  # cor fora do padrão hex


def test_db_com_poucas_equipes_e_rejeitada_com_erro(db_f1):
    dfe = editor_db.df_equipes(db_f1).iloc[:1]
    norm, erros, _ = dbs.validar_e_normalizar(_reconstruir(db_f1, dfe=dfe))

    assert norm is None
    assert any("pelo menos 2 equipes" in e for e in erros)


@pytest.mark.parametrize(
    "texto,esperado",
    [
        ("25,18,15,12", [25, 18, 15, 12]),
        ("25, 18 , 15", [25, 18, 15]),
        ("", None),  # vazio → padrão
        ("abc", None),  # lixo → padrão
        ("25,,18", [25, 18]),
    ],
)
def test_parse_pontos(texto, esperado):
    padrao = [10, 8, 6]
    resultado = editor_db._parse_pontos(texto, padrao)
    assert resultado == (padrao if esperado is None else esperado)


def test_db_personalizada_grava_e_volta_na_lista(db_f1, tmp_path, monkeypatch):
    monkeypatch.setenv("CM_DATA_DIR", str(tmp_path))
    bruta = _reconstruir(db_f1)
    bruta["meta"]["nome"] = "Minha Categoria"
    bruta["meta"]["id"] = "minha_categoria"
    norm, erros, _ = dbs.validar_e_normalizar(bruta)
    assert erros == []

    ok, info = dbs.salvar_db_personalizada(norm)
    assert ok, info
    assert (tmp_path / "minhas_dbs" / "minha_categoria.json").exists()
    # nada de temporário deixado para trás
    assert not [a for a in (tmp_path / "minhas_dbs").iterdir() if a.name.startswith(".tmp_")]

    carregadas, problemas = dbs.carregar_dbs_personalizadas()
    assert problemas == []
    assert "custom:minha_categoria" in carregadas
    assert carregadas["custom:minha_categoria"]["meta"]["nome"] == "Minha Categoria"


def test_db_personalizada_corrompida_vira_problema_e_nao_excecao(tmp_path, monkeypatch):
    monkeypatch.setenv("CM_DATA_DIR", str(tmp_path))
    pasta = dbs.pasta_dbs(criar=True)
    (pasta / "quebrada.json").write_text("{ não é json", encoding="utf-8")

    carregadas, problemas = dbs.carregar_dbs_personalizadas()
    assert carregadas == {}
    assert any("quebrada.json" in p for p in problemas)


def test_json_baixado_do_editor_abre_no_carregador(db_f1):
    """O .json que o editor oferece para compartilhar tem de ser lido de volta."""
    norm, _, _ = dbs.validar_e_normalizar(_reconstruir(db_f1))
    texto = json.dumps(norm, ensure_ascii=False, indent=1)

    de_novo, erros, _ = dbs.validar_e_normalizar(json.loads(texto))
    assert erros == []
    assert de_novo["meta"]["id"] == norm["meta"]["id"]
    assert len(de_novo["pilotos"]) == len(norm["pilotos"])


# ------------------------------------------------------------------- telas
def test_aba_do_editor_abre_e_valida(db_f1):
    from streamlit.testing.v1 import AppTest

    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    app = AppTest.from_file(os.path.join(raiz, "app.py"), default_timeout=120)
    app.run()
    assert not app.exception

    botao = next(b for b in app.button if "Validar DB" in b.label)
    botao.click().run()
    assert not app.exception
    # a DB da F1 já vem válida: a tela confirma em vez de listar erros
    assert any("DB válida" in s.value for s in app.success)
    assert not app.error
