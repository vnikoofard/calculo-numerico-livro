"""Gera a capa do livro, desenhada por programa.

Saídas:
  livro/figuras/capa.png  capa para o site e para o README (1654 x 2339 px, A4 a 200 dpi);
  latex/livro/capa.pdf    capa vetorial, primeira página do PDF.

O desenho:
  - fundo escuro com uma nuvem de pontos ciano, como a do LIVIA;
  - à direita, o método de Newton: a curva, as retas tangentes e as iterações
    x_0, x_1, x_2, ... caindo sobre o zero;
  - embaixo, a mesma onda amostrada com passos h, h/2, h/4, ...: a cada faixa a
    malha fica mais fina e os pontos se aproximam da curva contínua da última
    faixa. É a ideia do livro inteiro: aproximar, refinar e verificar.

Uso: python scripts/figura_capa.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager

RAIZ = Path(__file__).resolve().parent.parent
# Fontes livres (OFL): Inter (pacote fonts-inter do Ubuntu) e Source Serif 4,
# baixada do repositório google/fonts na primeira execução.
FONTES = Path.home() / ".cache" / "cnlivro-fontes"
URL_SERIF = ("https://raw.githubusercontent.com/google/fonts/main/ofl/sourceserif4/"
             "SourceSerif4-Italic%5Bopsz,wght%5D.ttf")

# Paleta da capa (a mesma do CSS do site, livro/estilo.css)
FUNDO = "#0B1724"
TINTA = "#F3EEE4"   # creme
CIANO = "#5BD1E0"
AMBAR = "#F2B544"
CINZA = "#8FA3B5"

FONTES.mkdir(parents=True, exist_ok=True)
if not (FONTES / "SourceSerif4-Italic.ttf").exists():
    import urllib.request

    urllib.request.urlretrieve(URL_SERIF, FONTES / "SourceSerif4-Italic.ttf")
for arq in FONTES.glob("*.ttf"):
    font_manager.fontManager.addfont(str(arq))
for arq in Path("/usr/share/fonts/opentype/inter").glob("*.otf"):
    font_manager.fontManager.addfont(str(arq))

plt.rcParams.update({"mathtext.fontset": "stix", "pdf.fonttype": 42, "svg.fonttype": "none"})

TITULO = dict(family="Inter Display", weight="bold")
SANS = dict(family="Inter")
SERIF_IT = dict(family="Source Serif 4", style="italic")

L, A = 8.27, 11.69  # A4 em polegadas
fig = plt.figure(figsize=(L, A), facecolor=FUNDO)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, L)
ax.set_ylim(0, A)
ax.axis("off")
ax.add_patch(plt.Rectangle((0, 0), L, A, color=FUNDO, zorder=0))

rng = np.random.default_rng(7)

# ---- nuvem de pontos ao fundo (canto superior direito) -------------------
u, v = np.meshgrid(np.linspace(0, 1, 70), np.linspace(0, 1, 70))
xs = 4.2 + 5.0 * u + 0.35 * np.sin(6 * v + 3 * u)
ys = 6.2 + 6.0 * v + 0.45 * np.cos(5 * u - 2 * v)
d = np.hypot(xs - 9.0, ys - 12.0)
alfa = np.clip(1.15 - d / 5.5, 0, 1) ** 2 * 0.55
ax.scatter(xs.ravel(), ys.ravel(), s=1.1, c=CIANO, alpha=alfa.ravel(), lw=0, zorder=1)

# ---- método de Newton, à direita do subtítulo ---------------------------------
def f(x):
    return 0.12 * (x - 5.6) ** 3 + 0.35 * (x - 5.6)


def df(x):
    return 0.36 * (x - 5.6) ** 2 + 0.35


y0n = 6.0  # origem do desenho
xx = np.linspace(4.45, 7.62, 300)
ax.plot(xx, y0n + f(xx), color=TINTA, lw=1.6, alpha=0.85, zorder=3)
ax.plot([4.3, 7.8], [y0n, y0n], color=CINZA, lw=0.8, alpha=0.6, zorder=2)
xk = 7.45
for k in range(4):
    yk = f(xk)
    xn = xk - yk / df(xk)
    ax.plot([xk, xk], [y0n, y0n + yk], color=CINZA, lw=0.8, ls=(0, (2, 2)), zorder=2)
    ax.plot([xk, xn], [y0n + yk, y0n], color=AMBAR, lw=1.3, alpha=0.95, zorder=4)
    ax.scatter([xk], [y0n + yk], s=16, color=AMBAR, zorder=5, lw=0)
    if k < 3:
        ax.text(xk, y0n - 0.22, f"$x_{k}$", color=CINZA, fontsize=10, ha="center", va="top", zorder=5)
    xk = xn
ax.scatter([5.6], [y0n], s=34, facecolor=FUNDO, edgecolor=CIANO, lw=1.5, zorder=6)
ax.text(5.6, y0n - 0.22, r"$x^{*}$", color=CIANO, fontsize=10, ha="center", va="top", zorder=5)

# ---- faixas de amostragem: h, h/2, h/4, ... ------------------------------
def onda(x):
    return 0.22 * np.sin(2.1 * x) + 0.10 * np.sin(5.3 * x + 0.7)


passos = [0.62, 0.31, 0.155, 0.078, 0.039]
y_base = 4.15
for i, h in enumerate(passos):
    yc = y_base - i * 0.52
    x = np.arange(-0.2, L + 0.2, h)
    cor = CIANO if i < len(passos) - 1 else TINTA
    alfa_i = 0.45 + 0.12 * i
    ax.plot(x, yc + onda(x), color=cor, lw=0.9, alpha=alfa_i * 0.7, zorder=2)
    ax.scatter(x, yc + onda(x), s=max(14 - 2.6 * i, 2.2), color=cor, alpha=alfa_i, lw=0, zorder=3)
yc = y_base - len(passos) * 0.52
xf = np.linspace(0, L, 800)
ax.plot(xf, yc + onda(xf), color=AMBAR, lw=2.2, zorder=3)
ax.text(L - 0.55, y_base + 0.42, r"$h$", color=CINZA, fontsize=11, ha="right")
ax.text(L - 0.55, yc - 0.48, r"$h \to 0$", color=AMBAR, fontsize=11, ha="right")

# ---- textos ---------------------------------------------------------------
xm = 0.75
ax.text(xm, A - 0.95, "LIVRO-TEXTO  ·  ENGENHARIA  ·  PYTHON E AGENTES DE IA",
        color=AMBAR, fontsize=8.6, **SANS, weight="semibold", va="baseline")
ax.plot([xm, xm + 0.75], [A - 1.15, A - 1.15], color=AMBAR, lw=1.3)
ax.text(xm, A - 2.05, "Cálculo", color=TINTA, fontsize=58, **TITULO, va="baseline")
ax.text(xm, A - 2.95, "Numérico", color=TINTA, fontsize=58, **TITULO, va="baseline")
ax.text(xm, A - 3.65, "na era dos agentes", color=AMBAR, fontsize=33, **TITULO, va="baseline")
ax.text(xm, A - 4.3, "Métodos numéricos para engenharia,\ncom Python e agentes de IA",
        color=TINTA, fontsize=15, **SERIF_IT, va="top", linespacing=1.35, alpha=0.92)

formulas = [r"$x_{k+1}=x_k-\dfrac{f(x_k)}{f\,'(x_k)}$", r"$A\mathbf{x}=\mathbf{b}$",
            r"$y_{n+1}=y_n+h\,f(t_n,y_n)$", r"$\varepsilon=2^{-52}$"]
ax.text(xm, 4.95, "      ".join(formulas), color=CINZA, fontsize=10.5, va="center")

# ---- rodapé ---------------------------------------------------------------
ax.add_patch(plt.Rectangle((0, 0), L, 0.95, color=TINTA, zorder=6))
ax.plot([0, L], [0.95, 0.95], color=AMBAR, lw=3, zorder=7)
ax.text(xm, 0.56, "VAHID NIKOOFARD", color=FUNDO, fontsize=12.5, **TITULO, va="center", zorder=8)
ax.text(xm, 0.28, "Faculdade de Tecnologia · UERJ-Resende · LIVIA", color="#4A5A6A", fontsize=8.5,
        **SANS, va="center", zorder=8)
ax.text(L - xm, 0.56, "17 capítulos · 3 apêndices", color=FUNDO, fontsize=9.5, **SANS, weight="semibold",
        ha="right", va="center", zorder=8)
ax.text(L - xm, 0.28, "vnikoofard.github.io/calculo-numerico-livro", color="#4A5A6A", fontsize=8.5,
        **SANS, ha="right", va="center", zorder=8)

saida_png = RAIZ / "livro" / "figuras" / "capa.png"
saida_pdf = RAIZ / "latex" / "livro" / "capa.pdf"
fig.savefig(saida_png, dpi=200, facecolor=FUNDO)
fig.savefig(saida_pdf, facecolor=FUNDO)
print(saida_png, saida_pdf)
