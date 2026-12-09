# Módulo 5 · Mecânica Quântica I (Quarto)

Para gerar a página: `quarto render` nesta pasta. O resultado sai em `_site/index.html`.

- `modulo5.qmd` é o documento principal. Ele inclui as partes `_p0.qmd` (como usar) a `_p7.qmd` (átomo de hidrogênio).
- As equações da apostila usam rótulos `{#eq-5-N}`. A numeração (5.N) vem da ordem delas no texto, por isso cada rótulo aparece uma única vez e na ordem da apostila.
- As etiquetas com o número na versão explicada já estão escritas nos arquivos `_p*.qmd`. Se você acrescentar ou mover uma equação numerada, rode `python tools/tags.py` (no Windows pode ser `py tools/tags.py`) antes do `quarto render`: o script atualiza as etiquetas e confere se a sequência 5.1 a 5.358 continua completa.
- Os gráficos interativos ficam em `_widgets.html` (JavaScript puro, sem bibliotecas).

## Exercícios e perguntas interativas

- O shortiquiz é o fork `Wizorx/shortiquiz` (ramo `latex-answers`), em `_extensions/Wizorx/shortiquiz/`; o `skyfroger/stepbystep` fica em `_extensions/skyfroger/`. Os dois são ativados em `filters:` no cabeçalho de `modulo5.qmd`.
- O fork aceita respostas em LaTeX: `{{< qinput "\frac{\sqrt3}{2}" latex=true >}}` confere pelo valor, então `\sin(\pi/3)`, `sqrt(3)/2` e `0,866` também valem (com `tol`). Para expressões, liste os símbolos: `vars="hbar,theta"`. Várias respostas: separe com `;;`. Detalhes no README do fork.
- Menus com fórmulas: `{{< qselect "\frac{\hbar}{\sqrt2}\ket{1,1};; 0;; \hbar\ket{1,0}" latex=true >}}`. Opções separadas por `;;` (a primeira é a certa); cada opção é LaTeX, e uma opção com `$...$` é texto com fórmulas. Os macros do módulo (`\ket`, `\J`, `\Lop`, `\Sop`) funcionam. Os 37 menus com fórmulas já foram convertidos.
- A tradução `pt` dos botões já está no fork. Para atualizar: `quarto add Wizorx/shortiquiz@latex-answers`. O `stepbystep` continua com a tabela `pt` acrescentada à mão em `_extensions/skyfroger/stepbystep/localize.lua`.
- Os exercícios das Listas 8 e 9 estão nos `_p*.qmd`, dentro de blocos `.exercicio`. As Listas 6 e 7 e os opcionais da Lista 8 estão em `_p8.qmd` (apêndice).
- Trechos `.qgate name=...` abrem quando todas as perguntas com `gate=` igual ao `name` forem respondidas certo.
- Nos menus `qselect`, a barra `|` separa as alternativas. Para kets, use o caractere `∣` (parecido, mas diferente). Evite aspas e apóstrofos nas alternativas.
- Os exemplos em páginas (`.pagebypage`) usam títulos de nível 6 (`######`) para separar as páginas.

## Matemática com KaTeX (carregamento rápido)

- A página usa KaTeX (`html-math-method: katex` em `modulo5.qmd`), mais rápido que o MathJax.
- Os macros em `_macros.qmd` usam `\gdef` (no KaTeX, um `\newcommand` vale só dentro da fórmula onde foi definido).
- `_katex-fast.html` desenha todas as fórmulas de uma vez ao fim da página. O carregador padrão do Pandoc percorre uma lista "viva" de elementos e reexamina a página inteira a cada fórmula: com ~3200 fórmulas, isso levava uns 8 s. Com ele, a página fica pronta em ~3 s.
- O diagrama do mapa do módulo é desenhado como PNG na hora de renderizar (`mermaid-format: png`), para não carregar os 2,7 MB do Mermaid. Renderizar exige o Chrome instalado. O texto alternativo do diagrama fica no fim de `_widgets.html` (o Quarto descarta o `fig-alt` de diagramas em PNG).
- Comandos que o KaTeX não conhece aparecem em vermelho na página: confira depois de escrever fórmulas novas.
