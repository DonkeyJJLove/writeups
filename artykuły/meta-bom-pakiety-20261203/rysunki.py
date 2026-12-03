"""Generate package charts and individual evidence diagrams from the published registers."""
import json
from pathlib import Path
import textwrap
from xml.sax.saxutils import escape

import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
INK, GREEN, BLUE, RUST, MUTED = "#1c333d", "#087264", "#315e86", "#a54827", "#47616a"
LIGHT, GRID = "#faf9f4", "#dce4df"
plt.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "meta-bom-pakiety-v1", "font.family": "DejaVu Sans"})


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def bars(path, plot):
    rows = plot["rows"]
    h = max(3.55, 1.75 + len(rows) * 0.57)
    fig, ax = plt.subplots(figsize=(11, h), facecolor=LIGHT)
    fig.subplots_adjust(left=.35, right=.90, top=1 - .98/h, bottom=.48/h)
    fig.text(.035, 1-.24/h, plot["title"], fontsize=18, weight="bold", color=INK, va="top")
    fig.text(.035, 1-.64/h, plot["unit"], fontsize=11, color=MUTED, va="top")
    ax.set_facecolor(LIGHT)
    ceiling = max(1, max(row[1] for row in rows))
    for i, (name, value) in enumerate(rows):
        color = [GREEN, BLUE, RUST, "#59746d", "#755769"][i % 5]
        ax.barh(i, value, height=.42, color=color)
        if value == 0:
            ax.plot(0, i, ".", color=color)
        ax.text(value + ceiling*.025, i, f"{value:,}".replace(",", " "), va="center", color=INK,
                fontsize=12, weight="bold")
    ax.set(yticks=list(range(len(rows))), yticklabels=[r[0] for r in rows], xlim=(0, ceiling*1.22))
    ax.set_ylim(len(rows)-.6, -.6)
    ax.tick_params(axis="both", length=0, labelcolor=INK, labelsize=10.5)
    ax.tick_params(axis="x", labelbottom=False)
    ax.axvline(0, color=GRID, lw=1)
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.text(.035, .12/h, plot["source"], fontsize=9, color=MUTED, va="bottom")
    fig.savefig(path, facecolor=LIGHT, metadata={"Title": plot["title"], "Description": plot["unit"], "Date": None})
    plt.close(fig)
    path.write_text("\n".join(l.rstrip() for l in path.read_text().splitlines())+"\n", encoding="utf-8", newline="\n")


def diagram(path, title, caption, cells):
    # Compare values only along a common axis. Mixed units and protocol states have separate fields.
    w, margin, gap = 960, 24, 10
    width = (w-2*margin-gap*(len(cells)-1)) / len(cells)
    def txt(x, y, value, size, color, weight="normal"):
        return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(str(value))}</text>'
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="174" viewBox="0 0 {w} 174" role="img">',
           f'<title>{escape(title)}</title><desc>{escape(caption)}</desc>',
           '<rect width="960" height="174" fill="#faf9f4"/>','<rect width="960" height="5" fill="#087264"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">', txt(24,36,title,18,INK,"bold")]
    for i,(label,value) in enumerate(cells):
        x=margin+i*(width+gap)
        out.append(f'<rect x="{x:g}" y="57" width="{width:g}" height="96" fill="#e9efeb"/>')
        out.append(txt(x+13,83,label,14,MUTED))
        words=textwrap.wrap(str(value),max(10,int((width-26)/11)))
        size=19 if len(words)>1 else 21
        for line,word in enumerate(words):
            out.append(txt(x+13,114+line*21,word,size,[GREEN,BLUE,RUST][i%3],"bold"))
    out.extend(["</g>","</svg>"])
    path.write_text("\n".join(out)+"\n",encoding="utf-8",newline="\n")


def protocol_map(path, plot):
    fig, ax = plt.subplots(figsize=(11, 4.5), facecolor=LIGHT)
    ax.set_position([.03, .08, .94, .72])
    ax.set(xlim=(0, 1), ylim=(0, 6))
    ax.axis("off")
    fig.text(.035, .93, plot["title"], color=INK, fontsize=18, weight="bold")
    fig.text(.035, .85, plot["unit"], color=MUTED, fontsize=11)
    for x, label in zip((.015, .35, .63), ("Źródło", "Powiązana próba", "Przedmiot odczytu")):
        ax.text(x, 5.65, label, fontsize=11, weight="bold", color=MUTED)
    for index, (source, study, observation) in enumerate(plot["rows"]):
        y = 4.85 - index * 1.05
        ax.axhspan(y-.37, y+.38, color="#e9efeb" if index % 2 == 0 else LIGHT)
        ax.text(.015, y, source, va="center", color=GREEN, weight="bold", fontsize=12)
        ax.annotate("", xy=(.32, y), xytext=(.24, y), arrowprops={"arrowstyle": "->", "color": MUTED})
        ax.text(.35, y, study, va="center", color=BLUE, fontsize=12)
        ax.text(.63, y, observation, va="center", color=INK, fontsize=11)
    fig.savefig(path, facecolor=LIGHT, metadata={"Title": plot["title"], "Description": plot["unit"], "Date": None})
    plt.close(fig)
    path.write_text("\n".join(line.rstrip() for line in path.read_text(encoding="utf-8").splitlines())+"\n",
                    encoding="utf-8", newline="\n")


def main():
    for plot in read(HERE/"DANE_RYSUNKOW.json"):
        path=HERE/plot["directory"]/"wynik.svg"
        if plot["kind"]=="bars":
            bars(path,plot)
        elif plot["kind"]=="protocol_map":
            protocol_map(path,plot)
        else:
            diagram(path,plot["title"],plot["unit"],plot["rows"])
    register=read(REPO/"badania/meta-bom/PUBLIKACJE.json")
    for item in register["entries"]:
        visual=item.get("diagram")
        if visual:
            diagram(REPO/visual["path"],visual["title"],item["finding"],visual["fields"])


if __name__=="__main__":
    main()
