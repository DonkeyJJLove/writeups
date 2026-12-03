"""Build the portable illustrated articles from the pinned research publication.

Run in a Git clone with Python 3 and Pandoc. Each ZIP contains a standalone
HTML article, the provenance of its sources and two SHA-256 checksums.
"""
import base64
from functools import lru_cache
import hashlib
from html import escape
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
from urllib.parse import quote, unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
REV = "9db8db22df82dc3ab13353d5d20369fbc52f2049"
HUB = "badania/meta-bom"
GITHUB = "https://github.com/DonkeyJJLove/writeups"
RAW = "https://raw.githubusercontent.com/DonkeyJJLove/writeups"
LINK = re.compile(r"(!?\[[^\]\n]*\]\()([^ )]+)(\))")
STYLE = """body{font:1.04rem/1.65 system-ui,sans-serif;color:#203639;background:#faf9f4;
max-width:54rem;margin:0 auto;padding:1.5rem} h1,h2,h3{line-height:1.2}
h2{margin-top:2.4rem} a{color:#075c52} img{max-width:100%;height:auto}
figure{margin:1rem 0} figcaption{font-size:.92em} code{overflow-wrap:anywhere}
pre{overflow:auto} table{width:100%;border-collapse:collapse;display:block;overflow-x:auto}
th,td{text-align:left;padding:.4rem;border-bottom:1px solid #ccc}
@media print{body{max-width:none}img,figure{break-inside:avoid}}"""


@lru_cache(maxsize=None)
def source(path):
    return subprocess.check_output(["git", "-C", str(REPO), "show", f"{REV}:{path}"])


def sha(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()


def group_rows(entries, roots):
    ids = set(roots)
    children = {}
    for entry in entries:
        children.setdefault(entry["parent"], []).append(entry["id"])
    queue = list(ids)
    while queue:
        for child in children.get(queue.pop(), []):
            if child not in ids:
                ids.add(child)
                queue.append(child)
    return [entry for entry in entries if entry["id"] in ids]


def remote(path, directory=False):
    if path.lower().endswith((".zip", ".webp", ".svg")):
        return f"{RAW}/{REV}/" + quote(path, safe="/")
    view = "tree" if directory else "blob"
    return f"{GITHUB}/{view}/{REV}/" + quote(path, safe="/")


def build_reader(pkg, rows):
    paper = pkg["article"]
    anchors = {paper: "artykul"}
    anchors.update({r["writeup"]: "w-" + r["id"].lower() for r in rows})
    pictures = {}
    files = {}

    def local_markdown(path):
        material = source(path)
        files[path] = sha(material)
        def resolve(match):
            prefix, target, closing = match.groups()
            parsed = urlsplit(target)
            if parsed.scheme or not parsed.path:
                return match.group()
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(parsed.path)))
            if dest.startswith("../"):
                raise ValueError(f"{path}: {dest}")
            if prefix.startswith("!"):
                data = source(dest)
                pictures[dest] = sha(data)
                mime = {".svg": "image/svg+xml", ".webp": "image/webp"}[PurePosixPath(dest).suffix]
                url = "data:" + mime + ";base64," + base64.b64encode(data).decode()
            elif dest in anchors:
                url = "#" + anchors[dest]
            elif posixpath.join(dest, "README.md") in anchors:
                url = "#" + anchors[posixpath.join(dest, "README.md")]
            else:
                directory = parsed.path.endswith("/") or (REPO / dest).is_dir()
                url = remote(dest, directory) + ("#" + parsed.fragment if parsed.fragment else "")
            return prefix + url + closing
        return LINK.sub(resolve, material.decode())

    parts = ['<span id="artykul"></span>', local_markdown(paper)]
    if rows:
        parts.append("## Spis opisów dostępnych w tym pliku")
        parts.append("\n".join(f"- [{r['id']} · {r['title']}](#{anchors[r['writeup']]})" for r in rows))
    for row in rows:
        text = local_markdown(row["writeup"])
        text = re.sub(r"^(#{1,4}) ", r"\1# ", text, flags=re.MULTILINE)
        parts += [f'<span id="{anchors[row["writeup"]]}"></span>', text, "[Powrót do artykułu](#artykul)"]
    body = subprocess.check_output(["pandoc", "-f", "gfm", "-t", "html5", "--wrap=none"],
                                   input="\n\n".join(parts).encode())
    title = source(paper).decode().splitlines()[0].lstrip("# ")
    html = (f'<!doctype html><html lang="pl"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{escape(title)}</title><style>{STYLE}</style></head><body>').encode() + body + b"</body></html>\n"
    citation = {"package": pkg["id"], "source_commit": REV, "article": paper,
                "original_archive": pkg["url"], "original_archive_sha256": pkg["sha256"],
                "writeup_ids": [e["id"] for e in rows], "document_sha256": files,
                "illustration_sha256": pictures}
    members = {"ARTYKUL.html": html, "POCHODZENIE.json": json_bytes(citation)}
    members["SHA256SUMS.txt"] = "".join(f"{sha(data)}  {name}\n" for name, data in members.items()).encode()
    path = REPO / pkg["reader"]
    with ZipFile(path, "w") as archive:
        for name, data in members.items():
            info = ZipInfo(name, (2026, 12, 3, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    return dict(package=pkg["id"], reader=pkg["reader"], article=paper,
                bytes=path.stat().st_size, sha256=sha(path.read_bytes()),
                writeups=len(rows), images=len(pictures))


def main():
    register = json.loads(source(HUB + "/PUBLIKACJE.json"))
    entries = register["entries"]
    results = []
    for pkg in register["article_packages"]:
        root = f'{HUB}/stages/20261203/threads/{pkg["id"]}'
        view = dict(id=pkg["id"], article=pkg["article"], sha256=pkg["zip_sha256"],
                    url=pkg["zip"], reader=root + "/ARTYKUL.zip")
        results.append(build_reader(view, group_rows(entries, pkg["original_records"])))
    master, m7 = register["additional_packages"]
    archive_roots = [r["id"] for r in entries if r.get("original_run_id")]
    results.append(build_reader(dict(**master, reader=str(PurePosixPath(master["article"]).parent / "ARTYKUL.zip")),
                                group_rows(entries, archive_roots)))
    results.append(build_reader(dict(**m7, url=remote(m7["path"]), reader=HUB + "/walidacje/20261203-m7/ARTYKUL.zip"),
                                group_rows(entries, ["M7-ANCHOR-20261203"])))
    (HERE / "PAKIETY-DO-LEKTURY.json").write_bytes(json_bytes({"source_commit": REV, "packages": results}))


if __name__ == "__main__":
    main()
