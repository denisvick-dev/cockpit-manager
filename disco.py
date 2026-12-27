"""Disco: onde ficam os dados do jogo e como gravá-los sem corromper nada.

Saves (`saves/`) e DBs pessoais (`minhas_dbs/`) passam por aqui, então as duas
coisas se comportam igual: mesma raiz configurável e escrita atômica.
"""

from __future__ import annotations

import os
import tempfile
from contextlib import suppress

def raiz_dados(criar: bool = False) -> str:
    """Pasta base dos dados do jogo (saves e DBs pessoais).

    `CM_DATA_DIR` permite apontar para um volume persistente — sem ela os dados
    ficam ao lado do código, que é o padrão de quem roda `streamlit run app.py`.
    """
    base = os.environ.get("CM_DATA_DIR") or os.path.dirname(os.path.abspath(__file__))
    if criar:
        os.makedirs(base, exist_ok=True)
    return base


def gravar_atomico(caminho: str, conteudo: str) -> None:
    """Grava `conteudo` em `caminho` sem deixar o arquivo pela metade.

    Escreve num temporário da mesma pasta (mesmo sistema de arquivos, então o
    `replace` é atômico) e promove no final. Qualquer falha apaga o temporário
    e preserva o arquivo anterior em vez de deixar JSON truncado.
    """
    pasta = os.path.dirname(caminho) or "."
    os.makedirs(pasta, exist_ok=True)
    fd, temporario = tempfile.mkstemp(prefix=".tmp_", suffix=".json", dir=pasta)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(conteudo)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(temporario, caminho)
    except BaseException:
        with suppress(OSError):
            os.remove(temporario)
        raise
