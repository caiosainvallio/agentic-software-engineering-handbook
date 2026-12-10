"""Reproduce the labs, check references and build the two distributable archives."""
import argparse
import os
import re
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
SITE = BOOK / "_book"
PRACTICE = BOOK / "pratica.zip"


def require(ok, detail):
    if not ok:
        raise SystemExit(str(detail))


def run(root, args, code, expected):
    p = subprocess.run([sys.executable, "-B", *args], cwd=root, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    require(p.returncode == code and all(x in p.stdout for x in expected),
            f"{args} returned {p.returncode}\n{p.stdout}")
    print(f"OK ({code})", *args)


def exercises(root):
    run(root, ["-m", "unittest", "discover", "-s", "laboratorio/projeto"], 0, ["OK"])
    run(root, ["laboratorio/aceite.py", "laboratorio/projeto/filtro.py"], 1,
        ["3/5", "FALHOU · último segundo local", "FALHOU · mesmo instante"])
    run(root, ["laboratorio/aceite.py", "laboratorio/solucao.py"], 0, ["5/5"])
    run(root, ["labs/integracao/check.py", "labs/integracao/starter.py"], 1,
        ["PASSOU · A isolada", "PASSOU · B isolada", "FALHOU · A + B", "esperado 1200"])
    run(root, ["labs/integracao/check.py", "labs/integracao/solution.py"], 0,
        ["PASSOU · A + B", "PASSOU · rejeitar"])
    run(root, ["labs/campo/check.py", "labs/campo/starter.py"], 1,
        ["FALHOU B (2, 25, 12.5)", "FALHOU sem aceite"])
    run(root, ["labs/campo/check.py", "labs/campo/solution.py"], 0,
        ["PASSOU B (2, 80, 40.0)", "PASSOU sem aceite"])
    with tempfile.TemporaryDirectory() as tmp:
        candidate = Path(tmp) / "filtro.py"
        test = root / "laboratorio/projeto/test_filtro.py"
        (Path(tmp) / test.name).write_bytes(test.read_bytes())
        solution = (root / "laboratorio/solucao.py").read_text()
        candidate.write_text(solution)
        run(tmp, ["-m", "unittest"], 0, ["OK"])
        candidate.write_text(solution.replace("from zoneinfo import ZoneInfo",
                                              "from datetime import timezone, timedelta")
                             .replace('ZoneInfo("America/Sao_Paulo")',
                                      "timezone(timedelta(hours=-3))"))
        run(root, ["laboratorio/aceite.py", str(candidate)], 1,
            ["4/5", "FALHOU · horário de verão"])
        candidate.write_text('def vencidos(editais, agora): return []')
        run(root, ["laboratorio/aceite.py", str(candidate)], 1, ["0/5"])
        candidate.write_text('''from zoneinfo import ZoneInfo
def vencidos(editais, agora):
    dia = agora.astimezone(ZoneInfo("America/Sao_Paulo")).date()
    saida = []
    for linha in editais:
        if linha["cancelado"] or linha["prazo"] is None:
            continue
        if linha["prazo"] < dia:
            saida.append(linha["id"])
    return saida
''')
        run(root, ["laboratorio/aceite.py", str(candidate)], 0, ["5/5"])


def archive(out, base, files):
    out.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(out, "w") as z:
        for f in sorted(files):
            entry = ZipInfo(f.relative_to(base).as_posix())
            z.writestr(entry, f.read_bytes(), compress_type=ZIP_DEFLATED)


def sources():
    files = [*ROOT.glob("*.md"), ROOT / "Makefile", BOOK / "_quarto.yml",
             BOOK / "estilo.css", *BOOK.glob("*.qmd")]
    for name in ("labs", "laboratorio", "skills", "scripts"):
        files.extend(f for f in (ROOT / name).rglob("*")
                     if f.suffix in {".py", ".md", ".json", ".cjs"})
    nav = (BOOK / "_quarto.yml").read_text()
    for f in BOOK.glob("*.qmd"):
        require(f.name in nav, f"Missing navigation: {f}")
    chapters = []
    for f in files:
        if f.suffix not in {".md", ".qmd"}:
            continue
        body = f.read_text()
        if "sinopses para redação" in body:
            chapters.extend(int(n) for n in re.findall(r"^## (\d+)\. ", body, re.M))
        for href in re.findall(r"\]\(([^)]+)\)", body):
            url = urlsplit(href)
            if url.scheme or not url.path:
                continue
            target = (f.parent / unquote(url.path)).resolve()
            require(target == PRACTICE or target in files, f"Broken link {f}: {href}")
    require(sorted(chapters) == list(range(1, 25)), "Check chapter numbering")
    archive(PRACTICE, ROOT, files)
    with tempfile.TemporaryDirectory() as tmp:
        with ZipFile(PRACTICE) as z:
            z.extractall(tmp)
        exercises(Path(tmp))


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links = set(), []
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        for key in ("href", "src"):
            if a.get(key):
                self.links.append(a[key])


def html():
    # The directory link emitted by Quarto needs an explicit file for offline reading.
    for path in SITE.glob("*.html"):
        path.write_text(path.read_text().replace('href="./"', 'href="./index.html"'))
    pages = {p.resolve(): Page(p) for p in SITE.glob("*.html")}
    for f in BOOK.glob("*.qmd"):
        require(SITE / f.with_suffix(".html").name in pages, f"Missing page: {f}")
    for path, page in pages.items():
        for href in page.links:
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if target.is_dir():
                target = target / "index.html"
            require(target.is_file() and target.is_relative_to(SITE), f"{path}: {href}")
            if target in pages and url.fragment and not url.fragment.startswith("/"):
                require(unquote(url.fragment) in pages[target].ids, f"{path}: {href}")
    require((SITE / "pratica.zip").read_bytes() == PRACTICE.read_bytes(), "Stale practice ZIP")
    require((SITE / "search.json").is_file(), "Missing search index")
    out = ROOT / "dist/handbook-html.zip"
    archive(out, SITE, [p for p in SITE.rglob("*") if p.is_file() and not p.name.startswith(".")])
    print(f"{len(pages)} HTML pages checked. {out}")


if __name__ == "__main__":
    os.chdir(ROOT)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", action="store_true")
    if parser.parse_args().html:
        html()
    else:
        sources()
