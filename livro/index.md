---
title: Cálculo Numérico na era dos agentes
short_title: Apresentação
site:
  hide_title_block: true
  hide_outline: true
  hide_toc: true
---

<!-- Página inicial do site (o PDF não a inclui: começa na capa e no sumário).
O visual vem de livro/estilo.css; a capa, de scripts/figura_capa.py.
Ao mudar o sumário (myst.yml), atualizar também os cartões dos capítulos. -->

:::::{div}
:class: cn-hero

::::{div}
:class: cn-hero-texto

Livro-texto · Engenharia · Python e agentes de IA

:::{div}
:class: cn-titulo
Cálculo Numérico

na era dos agentes
:::

*Métodos numéricos para engenharia, com Python e agentes de IA.* O agente escreve o código; você entende o método, verifica o resultado e sabe quando ele falha.

[Começar a ler](./00-como-usar.md) [Baixar o PDF](https://vnikoofard.github.io/calculo-numerico-livro/calculo-numerico.pdf) [Ver os capítulos](#sumario)
::::

:::{div}
:class: cn-hero-capa

![Capa do livro Cálculo Numérico na era dos agentes, de Vahid Nikoofard: título em creme e âmbar sobre fundo escuro, o método de Newton convergindo para um zero e uma onda amostrada com passos cada vez menores.](figuras/capa.png)
:::
:::::

::::{div}
:class: cn-numeros

:::{div}
**17**

capítulos
:::

:::{div}
**3**

apêndices
:::

:::{div}
**7**

seções iguais em cada capítulo
:::

:::{div}
**2**

semestres de curso
:::

:::{div}
**0**

instalações para ler e executar
:::
::::

(o-livro)=
::::{div}
:class: cn-secao cn-duas-colunas

:::{div}
Sobre o livro

> Hoje um agente de IA escreve em segundos o código de qualquer método deste livro. O que ele não faz é responder pelo resultado.

Um código numérico pode rodar sem erro, devolver números plausíveis e estar errado. Quem assina o projeto de uma ponte, de uma tubulação ou de um circuito precisa saber **por que** o número está certo.

Por isso o foco do livro não é programar os métodos, e sim **entendê-los, especificá-los, verificar e criticar** o código que o agente devolve. Cada capítulo parte de um problema de engenharia, que vai do começo ao fim do capítulo: o salto de um paraquedista, a perda de carga numa tubulação, a órbita de um satélite, o calor num chip.
:::

:::{div}
### Para quem é

Escrito a partir das disciplinas **Cálculo Numérico 1 e 2** da Faculdade de Tecnologia da UERJ, em Resende.

- Estudantes de engenharia que já usam agentes de IA e querem saber quando confiar no que eles devolvem.
- Professores que procuram um material em português, com problemas de engenharia e figuras interativas.
- Engenheiros que usam bibliotecas numéricas e querem entender o que acontece por dentro.

### Sobre a capa

A capa foi desenhada por programa. No alto, o método de Newton: cada reta tangente leva a uma aproximação melhor, até o zero da função. Embaixo, a mesma onda amostrada com passo $h$, $h/2$, $h/4$, …: a cada faixa a malha fica mais fina e os pontos se aproximam da curva. Aproximar, refinar e verificar: é o livro inteiro.
:::
::::

(metodo)=
::::{div}
:class: cn-secao

O método

## Quatro passos para trabalhar com um agente

Em todos os capítulos, o trabalho com o agente segue o mesmo ciclo. O capítulo [Como usar este livro](./00-como-usar.md) o apresenta em detalhe.
::::

::::{div}
:class: cn-passos

:::{div}
01

### Entender

Explicar o método com um desenho e uma frase, saber em que hipóteses ele funciona e quão rápido converge.

*Eu saberia dizer o que o método faz, sem código?*
:::

:::{div}
02

### Especificar

Escrever o pedido: o que entra, o que sai, como parar, o que fazer em caso de falha e como testar.

*O agente tem tudo o que precisa para não adivinhar?*
:::

:::{div}
03

### Verificar

Confirmar com testes e gráficos que o código faz o que a teoria diz: resíduo, solução conhecida, ordem de convergência.

*Como eu saberia se isso estivesse errado?*
:::

:::{div}
04

### Criticar

Procurar os casos em que o método, ou o código, falha, e decidir o que usar no lugar.

*Onde isso quebra, e o que eu uso então?*
:::
::::

::::{div}
:class: cn-secao

### Sete seções, sempre na mesma ordem

1. **Problema de engenharia**: um caso real que motiva o método e vai até o fim do capítulo.
2. **A ideia em uma imagem**: a intuição geométrica, antes de qualquer equação.
3. **Formulação matemática**: o método passo a passo, um exemplo numérico e depois a análise de erro.
4. **À mão**: duas ou três iterações no papel.
5. **Explore**: gráficos e controles interativos para variar os parâmetros.
6. **Trabalhando com o agente**: especificar, gerar e verificar o código.
7. **Quando falha**: os casos em que o método, ou o código do agente, erra.
::::

(sumario)=
::::{div}
:class: cn-secao

Sumário

## Dezessete capítulos e três apêndices

Para dois semestres de curso. Cada capítulo pode ser lido no site, com as figuras interativas, ou aberto no Google Colab para executar e modificar o código.
::::

:::{div}
:class: cn-parte
**Parte I** · Fundamentos
:::

::::{div}
:class: cn-capitulos

:::{div}
:class: cn-capitulo
Capítulo 1

### Modelagem e o ciclo da computação científica

O salto de paraquedas: do modelo físico à discretização, e quanto erramos ao trocar a derivada por uma diferença.

[Ler o capítulo](./01-modelagem.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/01-modelagem.ipynb)
:::

:::{div}
:class: cn-capitulo
Capítulo 2

### Erros e aritmética de ponto flutuante

O relógio do míssil Patriot: o padrão IEEE 754, o cancelamento catastrófico e o erro de truncamento.

[Ler o capítulo](./02-erros.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/02-erros.ipynb)
:::

::::

:::{div}
:class: cn-parte
**Parte II** · Equações e sistemas
:::

::::{div}
:class: cn-capitulos

:::{div}
:class: cn-capitulo
Capítulo 3

### Raízes de equações

A perda de carga numa tubulação: bisseção, falsa posição, ponto fixo, Newton e secante na equação de Colebrook.

[Ler o capítulo](./03-raizes.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/03-raizes.ipynb)
:::

:::{div}
:class: cn-capitulo
Capítulo 4

### Sistemas de equações lineares

A temperatura numa placa: eliminação de Gauss, pivotamento, condicionamento, métodos iterativos e gradiente conjugado.

[Ler o capítulo](./04-sistemas-lineares.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/04-sistemas-lineares.ipynb)
:::

:::{div}
:class: cn-capitulo
Capítulo 5

### Sistemas não lineares e otimização

Um bloco pendurado em duas molas: Newton para sistemas, o equilíbrio como mínimo de energia, gradiente e BFGS.

[Ler o capítulo](./05-otimizacao.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/05-otimizacao.ipynb)
:::

::::

:::{div}
:class: cn-parte
**Parte III** · Dados e aproximação
:::

::::{div}
:class: cn-capitulos

:::{div}
:class: cn-capitulo
Capítulo 6

### Interpolação

A viscosidade de um óleo: Lagrange, Newton, nós de Chebyshev, splines cúbicas e o perigo de extrapolar.

[Ler o capítulo](./06-interpolacao.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/06-interpolacao.ipynb)
:::

:::{div}
:class: cn-capitulo
Capítulo 7

### Mínimos quadrados e ajuste de modelos

Calibrar um termopar: ajustar um modelo a dados com ruído e julgar o ajuste pelos resíduos.

[Ler o capítulo](./07-minimos-quadrados.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/07-minimos-quadrados.ipynb)
:::

:::{div}
:class: cn-capitulo
Capítulo 8

### Autovalores, autovetores e SVD

Um prédio e uma máquina no telhado: modos de vibração, o método da potência, o algoritmo QR e a SVD.

[Ler o capítulo](./08-autovalores-svd.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/08-autovalores-svd.ipynb)
:::

:::{div}
:class: cn-capitulo
Capítulo 9

### Do ajuste de curvas ao aprendizado de máquina

O arrasto de uma esfera: uma rede neural como ajuste de curvas, sobreajuste e redes informadas pela física, com PyTorch.

[Ler o capítulo](./09-aprendizado-de-maquina.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/09-aprendizado-de-maquina.ipynb)
:::

::::

:::{div}
:class: cn-parte
**Parte IV** · Cálculo
:::

::::{div}
:class: cn-capitulos

:::{div}
:class: cn-capitulo
Capítulo 10

### Derivação numérica e diferenciação automática

O conforto de um elevador: diferenças finitas, o passo ótimo, Richardson e a diferenciação automática do PyTorch.

[Ler o capítulo](./10-derivacao.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/10-derivacao.ipynb)
:::

:::{div}
:class: cn-capitulo
Capítulo 11

### Integração numérica

Quanto tempo para esvaziar um tanque? Newton-Cotes, Romberg, Gauss, integração adaptativa e Monte Carlo.

[Ler o capítulo](./11-integracao.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/11-integracao.ipynb)
:::

::::

:::{div}
:class: cn-parte
**Parte V** · Equações diferenciais
:::

::::{div}
:class: cn-capitulos

:::{div}
:class: cn-capitulo
Capítulo 12

### EDOs: problemas de valor inicial

Onde estará o satélite daqui a três dias? Euler, Runge-Kutta e passo adaptativo.

[Ler o capítulo](./12-edo-valor-inicial.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/12-edo-valor-inicial.ipynb)
:::

:::{div}
:class: cn-capitulo
Capítulo 13

### Estabilidade e rigidez

A temperatura de um módulo de potência: regiões de estabilidade, métodos implícitos, integradores simpléticos e caos.

[Ler o capítulo](./13-estabilidade-rigidez.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/13-estabilidade-rigidez.ipynb)
:::

:::{div}
:class: cn-capitulo
Capítulo 14

### Problemas de contorno

O que o termopar realmente mede? Método do tiro, diferenças finitas e colocação.

[Ler o capítulo](./14-problemas-de-contorno.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/14-problemas-de-contorno.ipynb)
:::

:::{div}
:class: cn-capitulo
Capítulo 15

### EDPs com diferenças finitas

Fechar ou não a captação de água? Laplace, calor e advecção, a condição CFL e a difusão numérica.

[Ler o capítulo](./15-edp-diferencas-finitas.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/15-edp-diferencas-finitas.ipynb)
:::

:::{div}
:class: cn-capitulo
Capítulo 16

### Método das linhas e bibliotecas

O espalhador de calor de um chip: a EDP vira um sistema de EDOs, a jacobiana esparsa e os elementos finitos.

[Ler o capítulo](./16-metodo-das-linhas.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/16-metodo-das-linhas.ipynb)
:::

::::

:::{div}
:class: cn-parte
**Apêndices** · Ferramentas
:::

::::{div}
:class: cn-capitulos

:::{div}
:class: cn-capitulo
Apêndice A

### Incerteza e sensibilidade

A pilha de bagaço vai pegar fogo? Monte Carlo, propagação linear e sensibilidades.

[Ler o capítulo](./A-incerteza.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/A-incerteza.ipynb)
:::

:::{div}
:class: cn-capitulo
Apêndice B

### Desempenho e GPU

100 mil pilhas de bagaço: complexidade, vetorização, Numba e GPU com PyTorch.

[Ler o capítulo](./B-desempenho-gpu.ipynb) [Abrir no Colab](https://colab.research.google.com/github/vnikoofard/calculo-numerico-livro/blob/main/livro/B-desempenho-gpu.ipynb)
:::

:::{div}
:class: cn-capitulo
Apêndice C

### Referência rápida do pacote cnlivro

O que faz cada função do pacote que acompanha o livro, e o equivalente no NumPy, no SciPy e no PyTorch.

[Ler o capítulo](./C-referencia.md)
:::

::::

(ler)=
::::{div}
:class: cn-secao

Como ler

## No navegador, no Colab, no seu computador ou no papel
::::

::::{div}
:class: cn-formas

:::{div}
### No site

As figuras são interativas: zoom, valores ao passar o mouse e controles para variar os parâmetros. O botão de executar, no topo de cada página, roda o código no navegador, sem instalar nada.
:::

:::{div}
### No Google Colab

Cada capítulo tem um link para o Colab, onde você edita e roda tudo, com o PyTorch já instalado, e pode pedir ajuda a um agente.
:::

:::{div}
### No seu computador

Clone o [repositório](https://github.com/vnikoofard/calculo-numerico-livro) e instale as dependências com `pip install -r requirements.txt`. É o melhor ambiente para trabalhar com agentes de código.
:::

:::{div}
### Em PDF

[Baixe o livro em PDF](https://vnikoofard.github.io/calculo-numerico-livro/calculo-numerico.pdf), com as mesmas figuras em forma estática, atualizado a cada nova versão do site.
:::
::::

(autor)=
::::{div}
:class: cn-secao cn-autor

Sobre o autor

## Vahid Nikoofard

Professor da Faculdade de Tecnologia (FAT) da Universidade do Estado do Rio de Janeiro (UERJ), em Resende, onde ensina Cálculo Numérico 1 e 2. Este livro reescreve as notas de aula dessas disciplinas, a partir do que funcionou, e do que não funcionou, em sala. As notas antigas continuam no repositório [numerical_methods_using_python](https://github.com/vnikoofard/numerical_methods_using_python).

A leitura de apoio é o livro *Numerical Methods for Engineers*, de Steven Chapra e Raymond Canale.

![LIVIA (Laboratório Interdisciplinar Virtual de Inteligência Artificial), Universidade do Estado do Rio de Janeiro (UERJ) e Faculdade de Tecnologia (FAT), UERJ-Resende](figuras/instituicoes.png)
::::

(citar)=
::::{div}
:class: cn-secao

Como citar

## Usou o livro em aula ou em pesquisa?

**ABNT NBR 6023**

NIKOOFARD, Vahid. **Cálculo Numérico na era dos agentes**: métodos numéricos para engenharia, com Python e agentes de IA. Resende: Faculdade de Tecnologia, UERJ, 2026. Disponível em: https://vnikoofard.github.io/calculo-numerico-livro/.

**BibTeX**

```bibtex
@book{nikoofard2026calculo,
  author    = {Nikoofard, Vahid},
  title     = {Cálculo Numérico na era dos agentes: métodos numéricos para engenharia, com Python e agentes de IA},
  publisher = {Faculdade de Tecnologia, UERJ},
  address   = {Resende},
  year      = {2026},
  url       = {https://vnikoofard.github.io/calculo-numerico-livro/}
}
```
::::
