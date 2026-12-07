"""SVG i źródła Mermaid. Graphviz dot oraz matplotlib."""
from pathlib import Path
import csv
import subprocess
import itertools
from math import comb
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
out = root / "grafy"
out.mkdir(exist_ok=True)
plt.rcParams.update({"svg.fonttype":"none","font.size":11,"axes.spines.top":False,"axes.spines.right":False})
graphs = {
1: (["API A · mandat","Podpisane świadectwo","API B · walidacja lokalna","Znacznik zasobu","Aktualny mandat"],[(0,1),(1,2),(2,3),(0,4)]),
2: (["Wydano świadectwo","H₁ · ta sama generacja","H₂ · nowa generacja","B · poprawny podpis","Audyt H₁ · zgodność","Audyt H₂ · naruszenie"],[(0,1),(0,2),(1,3),(2,3),(3,4),(3,5)]),
4: (["Historia i porządek zdarzeń","Kontekst obserwowany","Ukryte zmiany relacji","Rozkład P(z | kontekst)","Wybór odczytu","Świadectwo źródłowe"],[(0,1),(0,2),(1,3),(3,4),(2,5),(4,5)]),
6: (["Częstość zmian","Kontekst i wersja","Opóźnienie","Porządek zdarzeń","Generacja mandatu","Tożsamość obiektu","Warunki kontraktu","Zgodność skutku"],[(0,3),(2,3),(1,6),(3,4),(3,5),(4,7),(5,7),(6,7)]),
7: (["Kontekst","Estymacja zmian","Wybór świadectwa","Odczyt przy zasobie","Sprzeczność","Brak danych","Kolejne pole","Decyzja bramki"],[(0,1),(1,2),(2,3),(3,4),(3,5),(3,6),(6,2),(4,7),(5,7)]),
8: (["PERCEPTION","MODEL","CANDIDATE","VERIFY","AUTHORIZATION","CONSTRAINED EXECUTION","REAL EFFECT","OBSERVATION","RECEIPT","Stan źródłowy"],[(i,i+1) for i in range(8)]+[(9,3),(9,5)])}
for k,(nodes,edges) in graphs.items():
    import json
    ids = [f'n{i}' for i in range(len(nodes))]
    dot = 'digraph G { graph [rankdir=TB,bgcolor="white",pad=.22]; node [shape=box,style="rounded,filled",fillcolor="#e8f4f4",fontname="DejaVu Sans",color="#257074"]; edge [color="#49616b"];'
    dot += ''.join(f'{ids[i]} [label={json.dumps(s,ensure_ascii=False)}];' for i,s in enumerate(nodes))
    dot += ''.join(f'n{i}->n{j};' for i,j in edges)+'}'
    subprocess.run(["dot","-Tsvg","-o",str(out/f"G{k}.svg")],input=dot.encode(),check=True)
    mm = "flowchart TD\n"+"\n".join(f'  n{i}["{s}"]' for i,s in enumerate(nodes))+"\n"+"\n".join(f"  n{i} --> n{j}" for i,j in edges)
    (out/f"G{k}.mmd").write_text(mm+"\n")
def save(k):
    plt.tight_layout()
    plt.savefig(out/f"G{k}.svg",bbox_inches="tight")
    plt.close()
n=list(range(1,13))
plt.figure(figsize=(7,3.8))
plt.semilogy(n,[2**i for i in n],"o-",label="konfiguracje n bitów")
plt.semilogy(n,[comb(2*i,i) for i in n],"s-",label="przeplot dwóch łańcuchów po n zdarzeń")
plt.xlabel("n"); plt.ylabel("Liczba (skala logarytmiczna)"); plt.legend();save(3)
fig,ax=plt.subplots(figsize=(7,3.8))
ax.axhspan(-.45,.45,color="#e1f3eb")
ax.plot([0,1,2],[0,0,0],"o-",color="#006958",label="ciągłość zachowana")
ax.plot([0,1,2],[0,1,1],"s--",color="#963d36",label="zmiana przed skutkiem")
ax.scatter([2,2],[0,1],s=[140,550],alpha=.16,color="black",label="umowna masa obserwacji")
ax.set_xticks([0,1,2],["wydanie","zmiana / brak","skutek"])
ax.set_yticks([0,1],["zgodność","rozbieżność"]);ax.legend(loc="center left");save(5)
with (root/"dowody/wyniki.csv").open() as f:
    data={r["policy"]:r for r in csv.DictReader(f) if r["phase"]=="sample"}
keys=["local","static","full","gate","adaptive"]
fig,axes=plt.subplots(1,2,figsize=(8,3.6))
for ax,col,title in zip(axes,["unsafe","reads"],["Niedopuszczalne skutki","Odczyty relacji"]):
    vals=[int(data[k][col]) for k in keys]
    bars=ax.barh(keys,vals,color="#286c73");ax.bar_label(bars);ax.set_xlim(0,max(vals)*1.25);ax.set_title(title)
save(9)
with (root/"dowody/falsyfikacja.csv").open() as f:
    ab=list(csv.DictReader(f))[:5]
fig,ax=plt.subplots(figsize=(8,3.2))
bars=ax.bar(["pełna","bez generacji","bez obiektu","bez kontraktu","bez kontekstu"],[int(r["licznik"]) for r in ab],color="#36717c")
ax.set_ylabel("Pary o przeciwnych decyzjach\nscalone przez projekcję");ax.set_ylim(0,4);ax.bar_label(bars);save(10)
