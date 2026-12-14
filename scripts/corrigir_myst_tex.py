"""Corrige o código no PDF gerado pelo MyST (jupyter-book 2.1.7).

O exportador LaTeX do MyST passa o texto dos blocos de código pelo mesmo
"escape" usado em fórmulas: ``-`` vira `` -``, ``λ`` vira ``\\lambda``, ``°`` se
perde. Dentro de ``minted`` o texto é literal, então o certo é escrevê-lo sem
mudança. Este script troca, no pacote JavaScript instalado, a única chamada
que faz isso no tratamento dos blocos de código.

Segunda correção: numa figura com vídeo e imagem substituta
(``:placeholder:``), o MyST mostra a imagem no PDF, mas não tira o vídeo, e o
LaTeX para ao tentar incluir o ``.mp4``. A correção remove o vídeo das figuras
que usam a imagem substituta (o site continua mostrando o vídeo).

Uso (no CI, depois de instalar as dependências e antes de gerar o PDF):

    python scripts/corrigir_myst_tex.py

Falha com uma mensagem clara se o trecho não for encontrado (por exemplo,
numa versão nova do jupyter-book, que talvez já tenha corrigido o problema).
"""

from __future__ import annotations

import sys
from pathlib import Path

import jupyter_book

ARQUIVO = Path(jupyter_book.__file__).parent / "dist" / "jupyter-book.cjs"

CORRECOES = [
    (
        "blocos de código do LaTeX agora são escritos sem escape",
        "    state.write(start);\n    state.text(node3.value, true);\n    state.write(end);",
        "    state.write(start);\n    state.write(node3.value);\n    state.write(end);",
    ),
    (
        "vídeos com imagem substituta saem do PDF",
        "    } else {\n      placeholders?.forEach((node3) => {\n        node3.placeholder = false;\n      });",
        "    } else {\n"
        "      if (placeholders?.length) figure.children?.forEach((child) => {\n"
        "        if (child.type === \"image\" && !child.placeholder && child.url && KNOWN_VIDEO_EXTENSIONS.includes(import_node_path20.default.extname(child.url).toLowerCase())) child.type = \"__remove__\";\n"
        "      });\n"
        "      placeholders?.forEach((node3) => {\n        node3.placeholder = false;\n      });",
    ),
]


def main() -> int:
    texto = ARQUIVO.read_text(encoding="utf-8")
    for descricao, antes, depois in CORRECOES:
        if depois in texto and antes not in texto.replace(depois, ""):
            print(f"Já corrigido: {descricao}.")
            continue
        n = texto.count(antes)
        if n != 1:
            print(f"ERRO: trecho esperado ({descricao}) encontrado {n} vezes em {ARQUIVO}. Verifique a versão do jupyter-book.")
            return 1
        texto = texto.replace(antes, depois)
        print(f"Corrigido: {descricao} ({ARQUIVO.name}).")
    ARQUIVO.write_text(texto, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
