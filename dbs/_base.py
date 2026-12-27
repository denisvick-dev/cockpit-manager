"""Construtores de DB: os helpers que montam equipe, piloto, fornecedor e etapa, além de slug e pontuação de papéis."""

import re
import unicodedata


PAPEIS_TITULARES = ("P1", "P2", "P3", "P4")


def slugificar(texto, padrao="item"):
    t = unicodedata.normalize("NFKD", str(texto or "")).encode("ascii", "ignore").decode()
    t = re.sub(r"[^a-zA-Z0-9]+", "_", t.lower()).strip("_")
    return t or padrao


def _unicos(ids):
    vistos, saida = {}, []
    for i in ids:
        vistos[i] = vistos.get(i, 0) + 1
        saida.append(i if vistos[i] == 1 else f"{i}{vistos[i]}")
    return saida


# ------------------------------------------------------------ construtores
def _attrs(ovr, **ajustes):
    a = {
        "velocidade": ovr + 1,
        "chuva": ovr - 1,
        "concentracao": ovr,
        "largada": ovr - 1,
        "ultrapassagem": ovr,
        "acerto": ovr - 1,
        "fisico": ovr,
    }
    a.update(ajustes)
    return {k: int(max(35, min(99, v))) for k, v in a.items()}


def _piloto(
    nome,
    sigla,
    numero,
    pais,
    bandeira,
    idade,
    equipe_id,
    papel,
    salario,
    ovr,
    potencial=None,
    auge=(25, 32),
    contrato=2,
    **ajustes,
):
    return {
        "id": slugificar(nome),
        "nome": nome,
        "sigla": sigla,
        "numero": numero,
        "pais": pais,
        "bandeira": bandeira,
        "idade": idade,
        "equipe_id": equipe_id,
        "papel": papel,
        "salario_corrida": salario,
        "contrato_anos": contrato,
        "auge_inicio": auge[0],
        "auge_fim": max(auge[1], idade + 2) if idade > auge[1] else auge[1],
        "potencial": potencial if potencial is not None else min(99, ovr + (6 if idade < auge[0] else 0)),
        "atributos": _attrs(ovr, **ajustes),
    }


def _equipe(
    nome,
    pais,
    bandeira,
    cor,
    fornecedor_id,
    nivel,
    caixa,
    prestigio,
    investimento,
    patrocinador="Seguros Prisma",
    nome_completo=None,
    conf=88,
    titulos=0,
    proprio=False,
):
    return {
        "id": slugificar(nome),
        "nome": nome,
        "nome_completo": nome_completo or nome,
        "pais": pais,
        "bandeira": bandeira,
        "cor": cor,
        "motor_id": fornecedor_id,
        "motor_proprio": proprio,
        "nivel_carro": nivel,
        "confiabilidade": conf,
        "caixa": float(caixa),
        "prestigio": prestigio,
        "investimento_corrida": investimento,
        "titulos_construtores": titulos,
        "patrocinador": patrocinador,
    }


def _fornecedor(nome, potencia, conf, preco, desc, proprio_de=None):
    return {
        "id": slugificar(nome),
        "nome": nome,
        "potencia": potencia,
        "confiabilidade": conf,
        "preco": float(preco),
        "proprio_de": proprio_de,
        "desc": desc,
    }


def _etapa(gp, circuito, pais, bandeira, voltas, data, pot, ultrap, desgaste, chuva, sprint=False):
    return {
        "gp": gp,
        "circuito": circuito,
        "pais": pais,
        "bandeira": bandeira,
        "voltas": voltas,
        "data": data,
        "sprint": sprint,
        "potencia": pot,
        "ultrap": ultrap,
        "desgaste": desgaste,
        "chuva": chuva,
    }


def _fallback(nome="Fornecedor da organização (compulsório)"):
    return {
        "id": "fia",
        "nome": nome,
        "potencia": 50,
        "confiabilidade": 95,
        "preco": 0.0,
        "proprio_de": None,
        "desc": "Sem caixa para pagar um fornecedor decente? A organização empresta um com 50% de desempenho.",
    }
