"""Internacionalização: fallback, idioma inválido e rótulos de menu/perfil."""

import pytest

import i18n


@pytest.mark.parametrize("idioma", list(i18n.IDIOMAS))
def test_todos_os_idiomas_tem_as_mesmas_chaves(idioma):
    """Nenhum idioma pode ficar com chave a menos: o fallback esconderia a falta."""
    base = set(i18n.TEXTOS[i18n.IDIOMA_PADRAO])
    faltando = base - set(i18n.TEXTOS[idioma])
    assert not faltando, f"{idioma} sem tradução de: {sorted(faltando)[:5]}"


def test_chave_inexistente_devolve_a_propria_chave(monkeypatch):
    monkeypatch.setitem(i18n.st.session_state, "idioma", "en")
    assert i18n.t("nao.existe.essa.chave") == "nao.existe.essa.chave"


def test_idioma_invalido_cai_no_padrao(monkeypatch):
    monkeypatch.setitem(i18n.st.session_state, "idioma", "xx")
    assert i18n.idioma_atual() == i18n.IDIOMA_PADRAO


def test_traducao_com_argumentos(monkeypatch):
    monkeypatch.setitem(i18n.st.session_state, "idioma", "en")
    texto = i18n.t("inicio.save_carregado", ano=2027, etapa=3)
    assert texto == "Save loaded: season 2027, round 3."


def test_rotulo_de_menu_traduzido():
    """O valor interno do menu continua em pt-BR (é chave de estado); só o rótulo muda."""
    pt = i18n.TEXTOS["pt"]["menu.escritorio"]
    en = i18n.TEXTOS["en"]["menu.escritorio"]
    assert pt != en
    assert i18n.rotulo_menu("item desconhecido") == "item desconhecido"


def test_rotulo_de_perfil_traduzido():
    assert i18n.rotulo_perfil("💼 Investidor sério") != i18n.rotulo_perfil("🥾 Estreante pé-rapado")
    assert i18n.rotulo_perfil("perfil desconhecido") == "perfil desconhecido"
