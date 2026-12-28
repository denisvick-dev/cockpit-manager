"""Validação e normalização de DBs: o que a comunidade manda em .json entra aqui antes de virar jogo."""

import copy

import dados2026 as _f1
import seguranca

from ._base import PAPEIS_TITULARES, _fallback, _fornecedor, _unicos, slugificar


# =====================================================================
#  Validação / normalização (usado pelo editor e por DBs carregadas)
# =====================================================================
# Cada etapa abaixo normaliza uma parte da DB e deixa no `ctx` o que as
# seguintes precisam (ids de motor, mapa de equipes...). `validar_e_normalizar`
# só orquestra: assim cada bloco fica legível e testável sozinho, em vez de uma
# função de 200 linhas com 31 desvios.


def _normalizar_meta(d, erros, avisos):
    """Meta: texto sanitizado, ano, pontuações e importâncias sugeridas."""
    meta = d.get("meta") or {}
    # texto de terceiros entra aqui: DBs são baixadas, compartilhadas e carregadas
    seguranca.sanitizar_campos(
        meta, ("nome", "categoria", "descricao", "rotulo_fornecedor", "rotulo_corrida2")
    )
    meta.setdefault("id", slugificar(meta.get("nome", "minha_db")))
    meta.setdefault("nome", "DB Personalizada")
    meta.setdefault("categoria", "Categoria Personalizada")
    try:
        meta["ano"] = int(meta.get("ano", 2026))
    except (TypeError, ValueError):
        avisos.append(f"Ano '{meta.get('ano')}' inválido na DB — usando 2026.")
        meta["ano"] = 2026
    meta.setdefault("descricao", "")
    meta.setdefault("rotulo_fornecedor", "Motor")
    if meta.get("rotulo_corrida2") in ("", "Nenhuma", "nenhuma"):
        meta["rotulo_corrida2"] = None
    for chave, padrao in (("pontos_corrida", _f1.PONTOS_CORRIDA), ("pontos_corrida2", _f1.PONTOS_SPRINT)):
        v = meta.get(chave) or padrao
        try:
            meta[chave] = [int(x) for x in v if str(x).strip() != ""] or list(padrao)
        except Exception:
            meta[chave] = list(padrao)
            avisos.append(f"Pontuação '{chave}' inválida — usando padrão F1.")
    meta.setdefault("importancia_carro_sugerida", 0.55)
    meta.setdefault("fator_pontos_bonus", 1.0)
    meta.setdefault("pontua_abandono", False)
    d["meta"] = meta


def _normalizar_motores(d, avisos, ctx):
    """Fornecedores: ids únicos, faixas de atributo e um padrão quando vazio."""
    motores = d.get("motores") or []
    ids = _unicos([slugificar(m.get("id") or m.get("nome", f"motor{i}")) for i, m in enumerate(motores)])
    motores_ok = []
    for m, mid in zip(motores, ids, strict=True):
        motores_ok.append(
            {
                "id": mid,
                "nome": seguranca.texto_seguro(m.get("nome", mid)) or mid,
                "potencia": int(max(30, min(99, float(m.get("potencia", 85))))),
                "confiabilidade": int(max(30, min(99, float(m.get("confiabilidade", 85))))),
                "preco": float(m.get("preco", 10) or 0),
                "proprio_de": m.get("proprio_de"),
                "desc": seguranca.texto_seguro(m.get("desc", ""), 200),
            }
        )
    if not motores_ok:
        motores_ok = [_fornecedor("Motor Padrão", 88, 88, 10.0, "Fornecedor padrão criado automaticamente.")]
        motores_ok[0]["id"] = "motor_padrao"
        avisos.append("Nenhum fornecedor definido — criei um 'Motor Padrão'.")
    ctx["motores_ok"] = motores_ok
    ctx["mapa_motor_nome"] = {m["nome"].lower(): m["id"] for m in motores_ok}
    ctx["ids_motores"] = {m["id"] for m in motores_ok}


def _normalizar_equipes(d, erros, avisos, ctx):
    """Equipes: nome obrigatório, fornecedor válido e faixas de atributo."""
    equipes = [e for e in (d.get("equipes") or []) if str(e.get("nome", "")).strip()]
    if len(equipes) < 2:
        erros.append("A DB precisa de pelo menos 2 equipes com nome.")
    ids_e = _unicos([slugificar(e.get("id") or e.get("nome")) for e in equipes])
    mapa_eq_nome = {str(e.get("nome", "")).lower(): eid for e, eid in zip(equipes, ids_e, strict=True)}
    motores_ok = ctx["motores_ok"]
    ids_motores = ctx["ids_motores"]
    mapa_motor_nome = ctx["mapa_motor_nome"]
    equipes_ok = []
    for e, eid in zip(equipes, ids_e, strict=True):
        mid = e.get("motor_id") or mapa_motor_nome.get(str(e.get("motor", "")).lower())
        if mid not in ids_motores:
            mid = motores_ok[0]["id"]
            avisos.append(f"Equipe '{e['nome']}': fornecedor ajustado para {motores_ok[0]['nome']}.")
        equipes_ok.append(
            {
                "id": eid,
                "nome": seguranca.texto_seguro(e["nome"]),
                "nome_completo": seguranca.texto_seguro(e.get("nome_completo") or e["nome"]),
                "pais": seguranca.texto_seguro(e.get("pais", "Brasil"), 40),
                "bandeira": seguranca.texto_seguro(e.get("bandeira", "🏁"), 12),
                "cor": seguranca.cor_segura(e.get("cor")),
                "motor_id": mid,
                "motor_proprio": bool(e.get("motor_proprio", False)),
                "nivel_carro": float(max(30, min(99, float(e.get("nivel_carro", 80))))),
                "confiabilidade": float(max(30, min(99, float(e.get("confiabilidade", 85))))),
                "caixa": float(e.get("caixa", 80) or 0),
                "prestigio": int(max(0, min(99, float(e.get("prestigio", 70))))),
                "investimento_corrida": int(float(e.get("investimento_corrida", 900) or 0)),
                "titulos_construtores": int(float(e.get("titulos_construtores", 0) or 0)),
                "patrocinador": seguranca.texto_seguro(e.get("patrocinador") or "Seguros Prisma"),
            }
        )
    ctx["equipes_ok"] = equipes_ok
    ctx["ids_equipes"] = {e["id"] for e in equipes_ok}
    ctx["mapa_eq_nome"] = mapa_eq_nome


def _normalizar_piloto(p, pid, eq_id, papel, avisos):
    """Um piloto: atributos, idade e faixas — já com equipe e papel resolvidos."""
    at = p.get("atributos") or {}
    atributos = {k: int(max(1, min(99, float(at.get(k, 75))))) for k in _f1.ATRIBUTOS}
    try:
        idade = int(float(p.get("idade", 25)))
    except (TypeError, ValueError):
        avisos.append(f"Piloto '{p.get('nome', '?')}': idade '{p.get('idade')}' inválida — usando 25.")
        idade = 25
    return {
        "id": pid,
        "nome": seguranca.texto_seguro(p["nome"]),
        "sigla": seguranca.texto_seguro(p.get("sigla") or p["nome"][:3].upper(), 4),
        "numero": int(float(p.get("numero", 0) or 0)),
        "pais": seguranca.texto_seguro(p.get("pais", "Brasil"), 40),
        "bandeira": seguranca.texto_seguro(p.get("bandeira", "🏁"), 12),
        "idade": max(14, min(70, idade)),
        "equipe_id": eq_id,
        "papel": papel,
        "salario_corrida": int(float(p.get("salario_corrida", 100) or 0)),
        "contrato_anos": int(float(p.get("contrato_anos", 2) or 0)),
        "auge_inicio": int(float(p.get("auge_inicio", 25))),
        "auge_fim": int(float(p.get("auge_fim", 32))),
        "potencial": int(max(1, min(99, float(p.get("potencial", 85))))),
        "atributos": atributos,
    }


def _normalizar_pilotos(d, erros, avisos, ctx):
    """Pilotos: vínculo com equipe, papel válido, faixas e titulares por equipe."""
    ids_equipes = ctx["ids_equipes"]
    mapa_eq_nome = ctx["mapa_eq_nome"]
    pilotos = [p for p in (d.get("pilotos") or []) if str(p.get("nome", "")).strip()]
    if len(pilotos) < 4:
        erros.append("A DB precisa de pelo menos 4 pilotos com nome.")
    ids_p = _unicos([slugificar(p.get("id") or p.get("nome")) for p in pilotos])
    pilotos_ok, titulares_por_equipe = [], dict.fromkeys(ids_equipes, 0)
    for p, pid in zip(pilotos, ids_p, strict=True):
        eq_id = p.get("equipe_id") or mapa_eq_nome.get(str(p.get("equipe", "")).lower())
        papel = str(p.get("papel") or "livre")
        if papel not in (*PAPEIS_TITULARES, "teste", "livre"):
            papel = "livre"
        if eq_id not in ids_equipes:
            if papel != "livre":
                avisos.append(f"Piloto '{p['nome']}' sem equipe válida — virou agente livre.")
            eq_id, papel = None, "livre"
        if papel in PAPEIS_TITULARES and eq_id:
            titulares_por_equipe[eq_id] += 1
        pilotos_ok.append(_normalizar_piloto(p, pid, eq_id, papel, avisos))
    equipes_ok = ctx["equipes_ok"]
    for eid, qtd in titulares_por_equipe.items():
        if qtd == 0:
            nome_eq = next(e["nome"] for e in equipes_ok if e["id"] == eid)
            erros.append(f"A equipe '{nome_eq}' não tem nenhum piloto titular (P1/P2/...).")
        if qtd > 4:
            avisos.append("Uma equipe tem mais de 4 titulares — o excedente pode ser ajustado pelo tamanho do grid.")
    ctx["pilotos_ok"] = pilotos_ok


def _normalizar_calendario(d, erros):
    """Calendário: etapas válidas, faixas e ordem pela data real da temporada."""
    calendario = [c for c in (d.get("calendario") or []) if str(c.get("gp", "")).strip()]
    if not calendario:
        erros.append("A DB precisa de pelo menos 1 etapa no calendário.")
    cal_ok = [
        {
            "gp": seguranca.texto_seguro(c["gp"]),
            "circuito": seguranca.texto_seguro(c.get("circuito", c["gp"])),
            "pais": seguranca.texto_seguro(c.get("pais", "Brasil"), 40),
            "bandeira": seguranca.texto_seguro(c.get("bandeira", "🏁"), 12),
            "voltas": int(max(1, float(c.get("voltas", 30) or 30))),
            "data": seguranca.texto_seguro(c.get("data", ""), 20),
            "sprint": bool(c.get("sprint", False)),
            "potencia": float(max(0, min(1, float(c.get("potencia", 0.5))))),
            "ultrap": float(max(0, min(1, float(c.get("ultrap", 0.5))))),
            "desgaste": float(max(0.5, min(4, float(c.get("desgaste", 2))))),
            "chuva": float(max(0, min(1, float(c.get("chuva", 0.2))))),
        }
        for c in calendario
    ]
    # segue a data real da temporada ("12 mar" = 12 de março, em ordem cronológica)
    _meses_ord = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]

    def _chave_data(c):
        partes = str(c.get("data", "")).lower().split()
        if len(partes) == 2 and partes[0].isdigit() and partes[1][:3] in _meses_ord:
            return (_meses_ord.index(partes[1][:3]), int(partes[0]))
        return (99, 99)

    cal_ok.sort(key=_chave_data)
    return cal_ok


def _finalizar(d, avisos, ctx, cal_ok):
    """Motor compulsório, vínculos órfãos, hall da fama e patrocinadores."""
    motores_ok = ctx["motores_ok"]
    ids_equipes = ctx["ids_equipes"]

    # motor compulsório obrigatório
    if "fia" not in {m["id"] for m in motores_ok}:
        motores_ok.append(_fallback())
    for m in motores_ok:  # próprio_de precisa apontar para equipe existente
        if m.get("proprio_de") not in ids_equipes:
            m["proprio_de"] = None

    hall = d.get("hall_da_fama") or []
    for h in hall:
        seguranca.sanitizar_campos(h, ("nome", "pais", "bandeira", "anos"))

    d.update(
        {
            "equipes": ctx["equipes_ok"],
            "pilotos": ctx["pilotos_ok"],
            "motores": motores_ok,
            "calendario": cal_ok,
            "hall_da_fama": hall,
            "patrocinadores": d.get("patrocinadores") or copy.deepcopy(_f1.PATROCINADORES),
        }
    )


def validar_e_normalizar(db_dados):
    """Retorna (db_normalizada, erros, avisos). Não levanta exceção."""
    erros, avisos = [], []
    try:
        d = copy.deepcopy(db_dados)
    except Exception:
        return None, ["Conteúdo inválido (não é um objeto de DB)."], []
    if not isinstance(d, dict):
        return None, ["A DB precisa ser um objeto JSON (dicionário)."], []

    ctx = {}
    _normalizar_meta(d, erros, avisos)
    _normalizar_motores(d, avisos, ctx)
    _normalizar_equipes(d, erros, avisos, ctx)
    _normalizar_pilotos(d, erros, avisos, ctx)
    cal_ok = _normalizar_calendario(d, erros)
    _finalizar(d, avisos, ctx, cal_ok)

    if erros:
        return None, erros, avisos
    return d, [], avisos
