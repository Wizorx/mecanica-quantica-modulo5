"""Pós-render: o livro numera os capítulos 1, 2, ... pela ordem em _quarto.yml,
mas cada capítulo é um módulo da apostila, com a numeração dela (Módulo 4 tem
as equações 4.N). Livros do Quarto ignoram `number-offset`, então este script
troca, nos HTML gerados e no índice de busca, o número do capítulo pelo número
do módulo.

Só mexe em números que o próprio Quarto gera (título, migalhas, navegação,
seções, \\tag{} das equações, links de referência cruzada, busca). Texto
escrito à mão, como "(5.81)", não é tocado. Rodar duas vezes não muda nada.

Ao acrescentar ou reordenar capítulos em _quarto.yml, atualize CAPITULO_MODULO.
"""
import json, os, re, glob

# número do capítulo no livro -> número do módulo na apostila
CAPITULO_MODULO = {1: 4, 2: 5}

os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")
OUT = "_site"


def mod(m_num):
    n = int(m_num)
    return str(CAPITULO_MODULO.get(n, n))


def fix_html(s):
    sub = lambda pat, s: re.sub(pat, lambda m: m.group(1) + mod(m.group(2)), s)
    s = sub(r'(<span class="chapter-number">)(\d+)(?=</span>)', s)
    s = sub(r"(<span class='chapter-number'>)(\d+)(?=</span>)", s)
    s = sub(r'(data-number=")(\d+)(?=[."])', s)
    s = sub(r'(<span class="header-section-number">)(\d+)(?=[.<])', s)
    s = sub(r'(\\tag\{)(\d+)(?=\.)', s)
    s = sub(r'(<title>)(\d+)(?=&nbsp;)', s)
    # links de referência cruzada: "Eq.&nbsp;<span>1.5</span>", "<span>Seção 1.2</span>"
    def xref(m):
        inner = re.sub(r'(?<![\w.])(\d+)(?=(?:\.\d+)*</span>)', lambda k: mod(k.group(1)), m.group(2))
        return m.group(1) + inner + m.group(3)
    s = re.sub(r'(<a [^>]*class="quarto-xref"[^>]*>)(.*?)(</a>)', xref, s, flags=re.S)
    return s


def fix_text(t):
    t = re.sub(r'((?:Eq\.|Equation|Seção|Section|Capítulo|Chapter|Figura|Tabela)[\xa0 ])(\d+)(?=[.\s]|$)', lambda m: m.group(1) + mod(m.group(2)), t)
    t = re.sub(r'(\\tag\{)(\d+)(?=\.)', lambda m: m.group(1) + mod(m.group(2)), t)
    t = re.sub(r'(?m)^(\d+)(?=(?:\.\d+)+ )', lambda m: mod(m.group(1)), t)
    return t


n_html = 0
for f in glob.glob(f"{OUT}/**/*.html", recursive=True):
    s = open(f, encoding="utf-8").read()
    s2 = fix_html(s)
    if s2 != s:
        open(f, "w", encoding="utf-8", newline="\n").write(s2)
        n_html += 1

busca = f"{OUT}/search.json"
if os.path.exists(busca):
    d = json.load(open(busca, encoding="utf-8"))
    for e in d:
        if isinstance(e.get("title"), str):
            e["title"] = re.sub(r'^(\d+)(?=\xa0)', lambda m: mod(m.group(1)), e["title"])
            e["title"] = re.sub(r'^(\d+)(?=(?:\.\d+)+ )', lambda m: mod(m.group(1)), e["title"])
        if isinstance(e.get("section"), str):
            e["section"] = re.sub(r'^(\d+)(?=(?:\.\d+)+ )', lambda m: mod(m.group(1)), e["section"])
        if isinstance(e.get("text"), str):
            e["text"] = fix_text(e["text"])
        if isinstance(e.get("crumbs"), list):
            e["crumbs"] = [fix_html(c) if isinstance(c, str) else c for c in e["crumbs"]]
    json.dump(d, open(busca, "w", encoding="utf-8"), ensure_ascii=False)

print(f"renumber: {n_html} páginas ajustadas (capítulo -> módulo: {CAPITULO_MODULO})")
