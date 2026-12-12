# Mecânica Quântica I · Módulos 4 e 5 (livro Quarto)

Para gerar o livro: `quarto render` nesta pasta. O resultado sai em `_site/` (a página de entrada é `_site/index.html`). Para publicar no GitHub Pages: `quarto publish gh-pages`.

- É um projeto `book` do Quarto (`_quarto.yml`). Os capítulos são `index.qmd` (como usar o livro), `modulo4.qmd` (A equação de Schrödinger) e `modulo5.qmd` (Sistemas quânticos em três dimensões).
- Cada capítulo inclui as suas partes: `_m4_p0.qmd` (apresentação) a `_m4_p8.qmd` (potencial delta) e `_m5_p0.qmd` a `_m5_p7.qmd` (átomo de hidrogênio). Os ids de seção do Módulo 4 começam com `sec-m4-`.
- **Numeração dos capítulos.** O Quarto numera os capítulos de um livro como 1, 2, ... e ignora `number-offset`. O script `tools/renumber.py` roda sozinho depois de cada render (`post-render` em `_quarto.yml`) e troca o número do capítulo pelo do módulo (1 → 4, 2 → 5) nos títulos, na navegação, nas seções, nas equações, nas referências cruzadas e na busca. Ao acrescentar ou reordenar capítulos, atualize `CAPITULO_MODULO` no script.
- As equações da apostila usam rótulos `{#eq-4-N}` e `{#eq-5-N}`, com N igual ao número na apostila. Por isso cada rótulo aparece uma única vez e na ordem da apostila.
- Se você acrescentar ou mover uma equação numerada, rode `python tools/tags.py` (no Windows pode ser `py tools/tags.py`) antes do `quarto render`. No Módulo 5, o script atualiza as etiquetas com o número na versão explicada; nos dois módulos, confere se a sequência (4.1 a 4.227, 5.1 a 5.358) continua completa.
- Os gráficos interativos ficam em `_widgets.html` (JavaScript puro, sem bibliotecas). Cada um é uma função registrada em `W` e aparece onde houver `::: {.widget data-w="nome"}`.

## Exercícios e perguntas interativas

- O shortiquiz é o fork `Wizorx/shortiquiz` (ramo `latex-answers`), em `_extensions/Wizorx/shortiquiz/`; o `skyfroger/stepbystep` fica em `_extensions/skyfroger/`. Os dois são ativados em `filters:` no `_quarto.yml`.
- O fork aceita respostas em LaTeX: `{{< qinput "\frac{\sqrt3}{2}" latex=true >}}` confere pelo valor, então `\sin(\pi/3)`, `sqrt(3)/2` e `0,866` também valem (com `tol`). Para expressões, liste os símbolos: `vars="hbar,theta"`. Várias respostas: separe com `;;`. Detalhes no README do fork.
- Menus com fórmulas: `{{< qselect "\frac{\hbar}{\sqrt2}\ket{1,1};; 0;; \hbar\ket{1,0}" latex=true >}}`. Opções separadas por `;;` (a primeira é a certa); cada opção é LaTeX, e uma opção com `$...$` é texto com fórmulas. Os macros do módulo (`\ket`, `\J`, `\Lop`, `\Sop`) funcionam. Os 37 menus com fórmulas já foram convertidos.
- A tradução `pt` dos botões já está no fork. Para atualizar: `quarto add Wizorx/shortiquiz@latex-answers`. O `stepbystep` continua com a tabela `pt` acrescentada à mão em `_extensions/skyfroger/stepbystep/localize.lua`.
- Os exercícios estão dentro de blocos `.exercicio`, no lugar do texto onde se encaixam: Listas 5, 6, 7 e os opcionais 1 e 2 da Lista 8 no Módulo 4; o resto das Listas 8 e 9 e a Lista 10 no Módulo 5. Exercícios com itens (a, b, c...) são `.pagebypage` com uma página por item, cada uma com o seu `.qsolution`.
- Trechos `.qgate name=...` abrem quando todas as perguntas com `gate=` igual ao `name` forem respondidas certo.
- Nos menus `qselect`, a barra `|` separa as alternativas. Para kets, use o caractere `∣` (parecido, mas diferente). Evite aspas e apóstrofos nas alternativas.
- Os exemplos em páginas (`.pagebypage`) usam títulos de nível 6 (`######`) para separar as páginas.

## Matemática com KaTeX (carregamento rápido)

- A página usa KaTeX (`html-math-method: katex` em `_quarto.yml`), mais rápido que o MathJax.
- Os macros em `_macros.qmd` usam `\gdef` (no KaTeX, um `\newcommand` vale só dentro da fórmula onde foi definido).
- `_katex-fast.html` desenha todas as fórmulas de uma vez ao fim da página. O carregador padrão do Pandoc percorre uma lista "viva" de elementos e reexamina a página inteira a cada fórmula: com ~3200 fórmulas, isso levava uns 8 s. Com ele, a página fica pronta em ~3 s.
- Nada passa da margem direita, nem no celular. Equações longas rolam para o lado dentro da coluna de texto (CSS em `theme.scss`). Quando o número da equação não cabe ao lado da fórmula, ele vem logo depois dela, para não ficar por cima (`_katex-fast.html`). Tabelas largas e as raras fórmulas no meio do texto mais largas que a linha também rolam dentro da coluna (`_overflow.html`).
- Os diagramas dos mapas (do livro e de cada módulo) é desenhado como PNG na hora de renderizar (`mermaid-format: png`), para não carregar os 2,7 MB do Mermaid. Renderizar exige o Chrome instalado. O texto alternativo de cada diagrama fica no fim de `_widgets.html`, escolhido pelo título da página (o Quarto descarta o `fig-alt` de diagramas em PNG).
- Comandos que o KaTeX não conhece aparecem em vermelho na página: confira depois de escrever fórmulas novas.

## Convenções de escrita das resoluções

- Nas resoluções (`.qsolution` e caixas `.passo`), as contas aparecem inteiras, não só o resultado: integrais, somas, comutadores e normalizações são escritos em equações de bloco alinhadas pelo sinal de igual (`\begin{aligned} A &= B \\ &= C \end{aligned}`), um passo por linha. Dentro de um item de `.qsolution`, o bloco `$$` fica recuado 3 espaços, sem linha em branco antes.
- Nas integrais, o diferencial vem no **fim** do integrando: `\int_0^\infty r^2|R|^2\,\dd r`, nunca `\int_0^\infty \dd r\, r^2|R|^2`. Em integrais aninhadas, o diferencial da integral de dentro vem primeiro.
