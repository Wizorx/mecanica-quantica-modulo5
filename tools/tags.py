"""Pré-render. Módulo 5: insere, abaixo de cada equação rotulada {#eq-5-N}, a
numeração correspondente na versão explicada da apostila. Módulo 4: a versão
explicada tem a mesma numeração, então só confere a sequência. Nos dois, avisa
se a sequência de rótulos (na ordem dos arquivos) pular ou repetir um número.
Idempotente."""
import re, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")

MODULOS = {
    # módulo: (arquivos na ordem do capítulo, última equação, insere etiquetas?)
    4: ("_m4_p[0-9].qmd", 227, False),
    5: ("_m5_p[0-9].qmd", 358, True),
}


def expl5(n):
    if n <= 27: return f"5.{n}"
    if n <= 32: return None
    return f"5.{n-5}"


def tag5(n):
    e = expl5(n)
    s = f"na versão explicada: ({e})" if e else "na versão explicada: sem número (incorporada ao texto)"
    return f"[{s}]{{.aposref}}"


ok = True
for mod, (padrao, ultima, etiquetas) in MODULOS.items():
    LAB = re.compile(r"\{#eq-%d-(\d+)\}" % mod)
    files = sorted(glob.glob(padrao))
    if etiquetas:
        for f in files:
            lines = open(f, encoding="utf-8").read().split("\n")
            out = []; i = 0
            while i < len(lines):
                l = lines[i]; out.append(l); i += 1
                m = LAB.search(l)
                if m and "$$" in l:
                    n = int(m.group(1))
                    k = i
                    while k < len(lines) and lines[k].strip() == "": k += 1
                    if k < len(lines) and ".aposref}" in lines[k]:
                        i = k + 1
                    out += ["", tag5(n)]
                    if i < len(lines) and lines[i].strip() != "": out.append("")
            open(f, "w", encoding="utf-8").write("\n".join(out))
    seq = []
    for f in files:
        for l in open(f, encoding="utf-8"):
            for m in LAB.finditer(l):
                if "$$" in l: seq.append(int(m.group(1)))
    prob = [f"{a}->{b}" for a, b in zip(seq, seq[1:]) if b != a + 1]
    print(f"módulo {mod}: {len(seq)} equações; primeira {seq[0] if seq else '-'}, última {seq[-1] if seq else '-'} (esperado 1 a {ultima})")
    if prob:
        ok = False; print("  ATENÇÃO, sequência quebrada em:", ", ".join(prob))
    if seq and (seq[0] != 1 or seq[-1] != ultima):
        ok = False; print("  ATENÇÃO, a sequência não vai de 1 a", ultima)
if not ok:
    raise SystemExit(1)
