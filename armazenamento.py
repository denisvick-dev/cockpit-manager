"""Armazenamento das carreiras: slots locais, auto-save, migração e exportação.

- **Slots**: cada carreira é um `.json` em `saves/<usuário>/` (fora do Git). O
  jogador pode salvar com nome, carregar e apagar pela tela *Salvar / Carregar*.
- **Por usuário**: o mesmo disco pode ser visitado por mais de uma pessoa (no
  Streamlit Community Cloud a pasta é compartilhada entre todos os visitantes).
  Cada usuário tem sua própria subpasta, então uma carreira não sobrescreve a
  outra. O identificador vem do cookie da sessão (`paginas/comum.identidade`).
- **Escrita atômica**: o save é gravado num arquivo temporário na mesma pasta e
  só então promovido com `os.replace`. Se o processo cair no meio, o slot
  anterior continua íntegro em vez de virar JSON truncado.
- **Índice**: `saves/<usuário>/_slots.json` guarda os metadados de cada slot.
  Listar os slots não precisa abrir (e parsear) todos os saves — que com
  várias temporadas passam de 1 MB cada.
- **Auto-save**: a cada etapa concluída o jogo grava `_autosave.json`.
- **Migração**: todo save carrega `versao`. `migrar_save()` completa campos que
  não existiam nas versões anteriores, **sanitiza textos** vindos de fora (um
  `.json` baixado de outra pessoa) e avisa o que foi ajustado.
- **CSV**: `csv_bytes()` gera CSV com `;` e BOM (abre certo no Excel em pt-BR).
"""

from __future__ import annotations

import json
import os
import re
import time
from contextlib import suppress

import seguranca
from disco import gravar_atomico, raiz_dados

VERSAO_SAVE = 4
PASTA_SAVES = "saves"
NOME_AUTOSAVE = "_autosave"
NOME_INDICE = "_slots"
USUARIO_PADRAO = "local"

# variáveis de ambiente que indicam filesystem efêmero (some no restart)
_MARCAS_EFEMERAS = ("STREAMLIT_SHARING_MODE", "STREAMLIT_SHARING", "STREAMLIT_CLOUD", "ST_CLOUD")


# ------------------------------------------------------------------ caminhos
# `raiz_dados` vem de disco.py (compartilhado com as DBs pessoais).


def pasta_saves(criar: bool = True, usuario: str = USUARIO_PADRAO) -> str:
    """Pasta dos slots de um usuário (fora do Git)."""
    # PASTA_SAVES absoluto (usado pelos testes) vence o join
    base = os.path.join(raiz_dados(criar=False), PASTA_SAVES)
    pasta = os.path.join(base, nome_seguro(usuario, padrao=USUARIO_PADRAO))
    if criar:
        os.makedirs(pasta, exist_ok=True)
    return pasta


def nome_seguro(nome: str, padrao: str | None = None) -> str:
    """Transforma o nome digitado num nome de arquivo previsível."""
    limpo = re.sub(r"[^0-9A-Za-zÀ-ÿ _.-]", "", (nome or "").strip())
    limpo = re.sub(r"\s+", "_", limpo).strip("._-")
    if limpo:
        return limpo[:60]
    return padrao or f"save_{time.strftime('%Y%m%d_%H%M')}"


def caminho_slot(nome: str, usuario: str = USUARIO_PADRAO) -> str:
    # o auto-save tem nome reservado (o "_" inicial identifica o slot automático)
    if nome == NOME_AUTOSAVE:
        return os.path.join(pasta_saves(usuario=usuario), f"{NOME_AUTOSAVE}.json")
    return os.path.join(pasta_saves(usuario=usuario), f"{nome_seguro(nome)}.json")


def caminho_indice(usuario: str = USUARIO_PADRAO) -> str:
    return os.path.join(pasta_saves(usuario=usuario), f"{NOME_INDICE}.json")


def persistente() -> bool:
    """O disco sobrevive a um restart do servidor?

    No Streamlit Community Cloud não sobrevive (e é compartilhado entre
    visitantes). `CM_STORAGE=disco|efemero` força a resposta quando o ambiente
    não é reconhecido.
    """
    forcar = (os.environ.get("CM_STORAGE") or "").strip().lower()
    if forcar in ("disco", "persistente", "volume"):
        return True
    if forcar in ("efemero", "efêmero", "memoria", "cloud"):
        return False
    return not any(os.environ.get(v) for v in _MARCAS_EFEMERAS)


def aviso_ambiente() -> str | None:
    """Mensagem para a UI quando os slots não vão durar (ou `None`)."""
    if persistente():
        return None
    return (
        "⚠️ Este servidor apaga os arquivos ao reiniciar: os slots abaixo valem só "
        "para esta sessão. Use **⬇️ Baixar save (.json)** para guardar a carreira "
        "no seu computador."
    )


# ------------------------------------------------------- escrita atômica/índice
def _ler_indice(usuario: str = USUARIO_PADRAO) -> dict:
    caminho = caminho_indice(usuario)
    if not os.path.exists(caminho):
        return {}
    try:
        with open(caminho, encoding="utf-8") as fh:
            dados = json.load(fh)
    except (OSError, ValueError):
        return {}
    return dados if isinstance(dados, dict) else {}


def _gravar_indice(indice: dict, usuario: str = USUARIO_PADRAO) -> None:
    # o índice é cache: falhar nele não pode derrubar o jogo
    with suppress(OSError):
        gravar_atomico(caminho_indice(usuario), json.dumps(indice, ensure_ascii=False, indent=1))


def _metadados(caminho: str, nome: str) -> dict:
    """Metadados de um slot já lido do disco (sem abrir o JSON inteiro)."""
    info = {
        "nome": nome,
        "arquivo": f"{nome}.json",
        "caminho": caminho,
        "mtime": os.path.getmtime(caminho),
        "modificado": time.strftime("%d/%m %H:%M", time.localtime(os.path.getmtime(caminho))),
        "tamanho_kb": round(os.path.getsize(caminho) / 1024, 1),
        "ano": "—",
        "rodada": "—",
        "equipe": "—",
        "posicao": None,
        "pontos": None,
        "caixa": None,
        "titulos": None,
        "auto": nome == NOME_AUTOSAVE,
        "versao": 1,
    }
    try:
        with open(caminho, encoding="utf-8") as fh:
            dados = json.load(fh)
        info["ano"] = dados.get("ano", "—")
        info["rodada"] = int(dados.get("rodada", 0)) + 1
        eq_id = dados.get("equipe_jogador")
        equipes = dados.get("equipes") or []
        info["equipe"] = next((e.get("nome", "—") for e in equipes if e.get("id") == eq_id), "—")
        info["versao"] = dados.get("versao", 1)
        # posição/pontos da equipe do jogador: a mesma ordenação de `tabela_construtores`
        # (pontos, vitórias, pódios) — calculada aqui para não importar o motor
        tabela = sorted(equipes, key=lambda e: (-e.get("pontos", 0), -e.get("vitorias", 0), -e.get("podios", 0)))
        minha = next((e for e in tabela if e.get("id") == eq_id), None)
        if minha is not None:
            info["posicao"] = tabela.index(minha) + 1
            info["pontos"] = minha.get("pontos", 0)
            info["caixa"] = minha.get("caixa")
            info["titulos"] = minha.get("titulos_construtores", 0)
    except (OSError, ValueError, TypeError):
        info["equipe"] = "arquivo ilegível"
    return info


# ------------------------------------------------------------------ migração
def _padroes() -> dict:
    """Campos obrigatórios de um save na versão atual (e seus valores padrão)."""
    import dados2026 as db

    meta_padrao = {
        "nome": "Save (F1 2026)",
        "categoria": "Fórmula 1",
        "rotulo_fornecedor": "Motor",
        "rotulo_corrida2": "Sprint",
        "pontos_corrida": list(db.PONTOS_CORRIDA),
        "pontos_corrida2": list(db.PONTOS_SPRINT),
        "fator_pontos_bonus": 1.0,
        "pontua_abandono": False,
    }
    return {
        "rodada": 0,
        # RNG: o motor lê com `game[...]`, então um save antigo sem estes campos
        # quebraria no primeiro sorteio (tests/test_armazenamento.py garante a lista)
        "semente": 0,
        "contador_rng": 0,
        "calendario": [],
        "resultados": [],
        "historico_pontos": [],
        "historico_caixa": [],
        "historico_temporadas": [],
        "noticias": [],
        "extrato": [],
        "contratos_proxima": {},
        "negociacoes": {},
        "motor_proxima": None,
        "patrocinador_proxima": None,
        "hall_da_fama": [],
        "conquistas": [],
        "temporadas_completas": 0,
        "regen_usados": 0,
        "importancia_carro": 0.6,
        "incluir_canceladas": False,
        "meta": meta_padrao,
    }


def _remover_sprint_f1(dados: dict) -> int:
    """Zera o sprint das etapas de saves da F1 (Stock Car, DTM e F1 Academy mantêm
    suas duas corridas por fim de semana). Devolve quantas etapas mudaram."""
    meta = dados.get("meta") or {}
    categoria = str(meta.get("categoria") or "")
    db_id = str(dados.get("db_id") or meta.get("id") or "")
    if not (categoria.strip().lower() == "fórmula 1" or db_id == "f1_2026"):
        return 0
    quantas = 0
    for chave in ("calendario", "calendario_base"):
        for etapa in dados.get(chave) or []:
            if etapa.get("sprint"):
                etapa["sprint"] = False
                quantas += 1
    return quantas


# campos de texto que um save traz de fora (DB importada + save baixado)
_CAMPOS_SAVE = {
    "equipes": ("nome", "nome_completo", "pais", "bandeira", "patrocinador"),
    "pilotos": ("nome", "sigla", "pais", "bandeira"),
    "motores": ("nome", "desc"),
    "calendario": ("gp", "circuito", "pais", "bandeira", "data"),
    "calendario_base": ("gp", "circuito", "pais", "bandeira", "data"),
    "hall_da_fama": ("nome", "pais", "bandeira", "anos"),
    "noticias": ("texto",),
    "extrato": ("descricao",),
    "patrocinadores": ("nome", "descricao", "desc"),
}

# campos soltos no topo do save (texto livre digitado pelo jogador, que viaja
# no arquivo compartilhado e é renderizado dentro de HTML no Escritório)
_CAMPOS_ESCALARES_SAVE = ("gerente",)


def _sanitizar_save(dados: dict) -> int:
    """Neutraliza marcações HTML nos textos de um save importado.

    Devolve quantos textos foram ajustados (vira aviso na tela de carregar).
    """
    ajustados = 0
    for chave, campos in _CAMPOS_SAVE.items():
        itens = dados.get(chave)
        if not isinstance(itens, list):
            continue
        for item in itens:
            if not isinstance(item, dict):
                continue
            for campo in campos:
                if campo in item and item[campo] is not None:
                    novo = seguranca.texto_seguro(item[campo], 400 if campo == "texto" else 120)
                    if novo != str(item[campo]):
                        ajustados += 1
                    item[campo] = novo
    for campo in _CAMPOS_ESCALARES_SAVE:
        if campo in dados and dados[campo] is not None:
            novo = seguranca.texto_seguro(dados[campo], 60)
            if novo != str(dados[campo]):
                ajustados += 1
            dados[campo] = novo
    meta = dados.get("meta")
    if isinstance(meta, dict):
        for campo in ("nome", "categoria", "descricao", "rotulo_fornecedor", "rotulo_corrida2"):
            if campo in meta and meta[campo] is not None:
                meta[campo] = seguranca.texto_seguro(meta[campo])
    for equipe in dados.get("equipes") or []:
        if isinstance(equipe, dict) and "cor" in equipe:
            equipe["cor"] = seguranca.cor_segura(equipe["cor"])
    return ajustados


def migrar_save(dados: dict) -> tuple[dict, list[str]]:
    """Deixa um save de qualquer versão no formato atual.

    Devolve `(save, avisos)`; `avisos` é a lista do que precisou ser ajustado
    (mostrada ao jogador na tela de carregar).
    """
    if not isinstance(dados, dict):
        raise ValueError("O arquivo não parece um save do Cockpit Manager.")
    for chave in ("equipes", "pilotos", "ano"):
        if chave not in dados:
            raise ValueError(f"Save incompleto: falta o campo '{chave}'.")

    avisos: list[str] = []
    versao = int(dados.get("versao") or 1)
    if versao > VERSAO_SAVE:
        avisos.append(
            f"Este save foi criado numa versão mais nova do jogo (v{versao}); "
            "os campos desconhecidos foram preservados."
        )
    elif versao < VERSAO_SAVE:
        avisos.append(f"Save migrado da versão {versao} para a {VERSAO_SAVE}.")

    # v1 -> v2: histórico de temporadas, caixa e conquistas
    if versao < 2:
        dados.setdefault("historico_temporadas", [])
        dados.setdefault("historico_caixa", [])
        dados.setdefault("conquistas", [])
        dados.setdefault("temporadas_completas", 0)
    # v2 -> v3: negociações em rodadas e voltas rápidas
    if versao < 3:
        dados.setdefault("negociacoes", {})
    # v3 -> v4: a F1 não tem mais corrida sprint (fim de semana de corrida única)
    if versao < 4:
        quantas = _remover_sprint_f1(dados)
        if quantas:
            avisos.append(f"A F1 não tem mais corrida sprint: {quantas} etapa(s) do calendário viraram corrida única.")

    padroes = _padroes()
    faltando = []
    for chave, valor in padroes.items():
        if chave not in dados:
            dados[chave] = valor
            faltando.append(chave)
    if faltando:
        avisos.append("Campos novos preenchidos com o padrão: " + ", ".join(faltando) + ".")

    meta = dict(padroes["meta"])
    meta.update(dados.get("meta") or {})
    dados["meta"] = meta
    if not dados.get("calendario"):
        dados["calendario"] = dados.get("calendario_base") or []
    dados.setdefault("calendario_base", dados["calendario"])
    if dados.get("patrocinadores") is None:
        import dados2026 as db

        dados["patrocinadores"] = db.PATROCINADORES

    for p in dados["pilotos"]:
        p["voltas_rapidas"] = int(p.get("voltas_rapidas") or 0)
        p.setdefault("aposentado", False)

    ajustados = _sanitizar_save(dados)
    if ajustados:
        avisos.append(
            f"{ajustados} texto(s) do arquivo tinham marcações e foram limpos "
            "por segurança (o conteúdo é exibido como texto puro)."
        )

    dados["versao"] = VERSAO_SAVE
    return dados, avisos


# ------------------------------------------------------- (de)serialização
def serializar(game: dict, identado: bool = False) -> str:
    """JSON pronto para gravar/baixar (sempre com a versão atual do schema).

    Não altera o `game` em memória: a versão é carimbada numa cópia rasa.
    """
    dados = dict(game)
    dados["versao"] = VERSAO_SAVE
    return json.dumps(dados, ensure_ascii=False, indent=1 if identado else None)


def desserializar(texto) -> tuple[dict, list[str]]:
    """Lê o JSON (texto ou bytes) e devolve `(save migrado, avisos)`."""
    if isinstance(texto, bytes):
        texto = texto.decode("utf-8-sig")
    try:
        dados = json.loads(texto)
    except ValueError as e:
        raise ValueError(f"O arquivo não é um JSON válido: {e}") from e
    return migrar_save(dados)


# ------------------------------------------------------------------- slots
def salvar(game: dict, nome: str, usuario: str = USUARIO_PADRAO) -> str:
    """Grava o save num slot e devolve o caminho do arquivo."""
    caminho = caminho_slot(nome, usuario)
    gravar_atomico(caminho, serializar(game, identado=True))
    indice = _ler_indice(usuario)
    slot = nome_seguro(nome) if nome != NOME_AUTOSAVE else NOME_AUTOSAVE
    indice[slot] = _metadados(caminho, slot)
    _gravar_indice(indice, usuario)
    return caminho


def carregar(nome: str, usuario: str = USUARIO_PADRAO) -> tuple[dict, list[str]]:
    with open(caminho_slot(nome, usuario), encoding="utf-8") as fh:
        return desserializar(fh.read())


def apagar(nome: str, usuario: str = USUARIO_PADRAO) -> bool:
    caminho = caminho_slot(nome, usuario)
    if not os.path.exists(caminho):
        return False
    os.remove(caminho)
    indice = _ler_indice(usuario)
    if indice.pop(nome_seguro(nome) if nome != NOME_AUTOSAVE else NOME_AUTOSAVE, None) is not None:
        _gravar_indice(indice, usuario)
    return True


def listar_saves(usuario: str = USUARIO_PADRAO) -> list[dict]:
    """Slots disponíveis, do mais recente para o mais antigo.

    Usa o índice (`_slots.json`) e só abre o save quando o metadado está faltando
    ou o arquivo mudou por fora — listar não custa parsear cada carreira.
    """
    pasta = pasta_saves(usuario=usuario)
    indice = _ler_indice(usuario)
    itens, mudou = [], False
    for arq in sorted(os.listdir(pasta)):
        if not arq.endswith(".json") or arq == f"{NOME_INDICE}.json":
            continue
        caminho = os.path.join(pasta, arq)
        nome = arq[:-5]
        guardado = indice.get(nome)
        if guardado and guardado.get("mtime") == os.path.getmtime(caminho):
            info = dict(guardado)
            info["caminho"] = caminho
        else:
            info = _metadados(caminho, nome)
            indice[nome] = info
            mudou = True
        itens.append(info)
    if mudou:
        _gravar_indice(indice, usuario)
    return sorted(itens, key=lambda x: x["mtime"], reverse=True)


# ---------------------------------------------------------------- auto-save
def auto_salvar(game: dict, usuario: str = USUARIO_PADRAO) -> str:
    """Grava o auto-save (silencioso: nunca derruba o jogo por erro de disco)."""
    try:
        return salvar(game, NOME_AUTOSAVE, usuario)
    except OSError:
        return ""


def auto_save_info(usuario: str = USUARIO_PADRAO) -> dict | None:
    """Metadados do auto-save, se existir (usado na barra lateral).

    Lê só o índice (ou, no máximo, o arquivo do auto-save): a barra lateral roda
    em toda interação e não pode varrer a pasta inteira de slots.
    """
    caminho = caminho_slot(NOME_AUTOSAVE, usuario)
    if not os.path.exists(caminho):
        return None
    guardado = _ler_indice(usuario).get(NOME_AUTOSAVE)
    if guardado and guardado.get("mtime") == os.path.getmtime(caminho):
        return dict(guardado, caminho=caminho)
    info = _metadados(caminho, NOME_AUTOSAVE)
    if info["equipe"] == "arquivo ilegível":
        return None
    indice = _ler_indice(usuario)
    indice[NOME_AUTOSAVE] = info
    _gravar_indice(indice, usuario)
    return info


# --------------------------------------------------------------------- CSV
def csv_bytes(df, separador: str = ";") -> bytes:
    """CSV compatível com o Excel em português (BOM + ponto e vírgula)."""
    return df.to_csv(index=False, sep=separador).encode("utf-8-sig")
