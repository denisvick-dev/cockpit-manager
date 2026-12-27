# -*- coding: utf-8 -*-
"""
Bandeiras como IMAGENS (e não emoji).

Por quê? O Windows não renderiza emojis de bandeira de país — mostra apenas
as letrinhas ("GB", "AU", "MX"...). Então o jogo usa arquivos PNG locais
(pasta assets/bandeiras/, fonte: flagcdn.com — bandeiras de domínio público),
convertendo o emoji guardado nas DBs (par de indicadores regionais) em
código ISO do país e daí para a imagem.
"""

import base64
import re
from functools import lru_cache
from pathlib import Path

import seguranca

PASTA = Path(__file__).resolve().parent / "assets" / "bandeiras"
_RE_BANDEIRA = re.compile(r"[\U0001F1E6-\U0001F1FF]{2}")

# País sem PNG local: retângulo neutro em SVG (data URI) em vez de buscar na
# internet — o jogo não deve depender de requisição externa para desenhar a tela.
_PLACEHOLDER = "data:image/svg+xml;base64," + base64.b64encode(
    b'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="18" viewBox="0 0 24 18">'
    b'<rect width="24" height="18" rx="2" fill="#2A3441"/></svg>'
).decode()


def codigo_bandeira(emoji):
    """'🇧🇷' -> 'br' | '🏁'/texto qualquer -> None"""
    if not emoji:
        return None
    m = _RE_BANDEIRA.search(str(emoji))
    if not m:
        return None
    return "".join(chr(ord(c) - 0x1F1E6 + ord("A")) for c in m.group(0)).lower()


@lru_cache(maxsize=256)
def _data_uri(codigo):
    arq = PASTA / f"{codigo}.png"
    try:
        return "data:image/png;base64," + base64.b64encode(arq.read_bytes()).decode()
    except OSError:
        return None


def url_bandeira(emoji):
    """URL (data URI local) para colunas de imagem; vazio se não for bandeira."""
    codigo = codigo_bandeira(emoji)
    if not codigo:
        return ""
    return _data_uri(codigo) or _PLACEHOLDER


TAMANHOS = {"mini": 13, "padrao": 15, "destaque": 20, "titulo": 26, "hero": 36}


def img_bandeira(emoji, altura=15):
    """Tag <img> HTML da bandeira. altura em px ou nome: mini/padrao/destaque/titulo/hero.

    Sem código de país válido devolve o texto **escapado** — nunca cru, porque
    esse retorno entra em `unsafe_allow_html`.
    """
    codigo = codigo_bandeira(emoji)
    if not codigo:
        return seguranca.esc(emoji)
    if isinstance(altura, str):
        altura = TAMANHOS.get(altura, 15)
    src = url_bandeira(emoji)
    return f'<img class="flag-img" src="{src}" alt="{codigo.upper()}" style="height:{int(altura)}px;width:auto;">'


def com_bandeira(emoji, texto, altura=15):
    """Bandeira + texto, prontos para HTML. O texto é escapado (pode vir de DB)."""
    img = img_bandeira(emoji, altura)
    texto = seguranca.esc(texto)
    return f"{img} {texto}" if img else texto


def substituir_emojis(texto, altura=14):
    """Troca todos os emojis de bandeira dentro de um texto por <img>.

    O texto é escapado antes da troca: emoji de bandeira não é caractere HTML,
    então continua sendo substituído, e qualquer marcação que venha junto (por
    exemplo de uma notícia num save importado) fica inofensiva.
    """
    if not texto:
        return texto
    return _RE_BANDEIRA.sub(lambda m: img_bandeira(m.group(0), altura), seguranca.esc(texto))


def codigo_texto(emoji):
    """'GB' — para seletores (selectbox não aceita imagem, só texto)."""
    codigo = codigo_bandeira(emoji)
    return codigo.upper() if codigo else str(emoji or "")
