"""Pre-render: insere, abaixo de cada equação rotulada {#eq-5-N}, a numeração
correspondente na apostila original e na versão explicada, e gera o apêndice
de correspondência. Idempotente."""
import re, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")
LAB = re.compile(r"\{#eq-5-(\d+)\}")
def expl(n):
    if n <= 27: return f"5.{n}"
    if n <= 32: return None
    return f"5.{n-5}"
def tag(n):
    e = expl(n)
    s = f"na versão explicada: ({e})" if e else "na versão explicada: sem número (incorporada ao texto)"
    return f"[{s}]{{.aposref}}"
found = {}
files = sorted(glob.glob("_p[0-9].qmd"))
for f in files:
    lines = open(f, encoding="utf-8").read().split("\n")
    out = []; i = 0
    while i < len(lines):
        l = lines[i]; out.append(l); i += 1
        m = LAB.search(l)
        if m and l.strip().startswith("$$"):
            n = int(m.group(1)); found.setdefault(n, f)
            k = i
            while k < len(lines) and lines[k].strip() == "": k += 1
            if k < len(lines) and ".aposref}" in lines[k]:
                i = k + 1
            out += ["", tag(n)]
            if i < len(lines) and lines[i].strip() != "": out.append("")
    open(f, "w", encoding="utf-8").write("\n".join(out))
seq = []
for f in files:
    for l in open(f, encoding="utf-8"):
        for m in LAB.finditer(l):
            if l.strip().startswith("$$"): seq.append(int(m.group(1)))
prob = [f"{a}->{b}" for a,b in zip(seq, seq[1:]) if b != a+1]
print(f"tags: {len(seq)} equações; primeira {seq[0] if seq else '-'}, última {seq[-1] if seq else '-'}")
if prob: print("ATENÇÃO, sequência quebrada em:", ", ".join(prob))
