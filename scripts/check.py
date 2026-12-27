"""Reproduce the labs, check references and build the distributable archives."""
import argparse
import os
import re
import shutil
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
CHALLENGE = BOOK / "desafio.zip"
ORDERS = BOOK / "pedidos.zip"
ROOMS = BOOK / "salas.zip"
SKILLS = ("software-change-design", "software-delivery-review")
PACKAGES = (PRACTICE, CHALLENGE, ORDERS, ROOMS, *(BOOK / (n + ".zip") for n in SKILLS))
L07 = ROOT / "labs/revisao"
L07_PUBLIC = ("README.md", "a.py", "b.py", "base.py", "c.py", "comentario.md",
              "oficina.py", "parecer.md", "rodadas.py", "solution.json", "starter.json", "suite.py")
L12 = ROOT / "labs/transferencia"
PARTICIPANT = ("README.md", "exemplo.json", "agenda_salas.py", "expansao.py", "salas.py", "tests/test_antigo.py")
# Publish only the teaching material. A local evaluation may contain private cases.
INSTRUCTOR = ("README.md", "alternativa.py", "calibrar.py", "casos.py", "check.py",
              "decisao-local.md", "decisao.md", "evidencia.json", "ficha.md", "filtro.py",
              "preparar.py", "referencia.py", "regressao.py", "retorno.py", "segunda.md")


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
    run(root, ["-m", "unittest", "discover", "-s", "tests"], 0, ["Ran 46 tests", "OK"])
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp) / "rodada"
        run(root, ["estudos/pocock/ensaio.py", "--preparar", str(dest)], 0,
            ["original mesmo ZIP=True, mesmos arquivos=True, testes próprios 2/2, grupos 7/7",
             "reembalado mesmo ZIP=False, mesmos arquivos=True, testes próprios 2/2, grupos 7/7",
             "trocado mesmo ZIP=False, mesmos arquivos=False, testes próprios 2/2, grupos 4/7"])
        require({p.name for p in dest.iterdir()} == {
            "base", "proposta", "PEDIDO.md", "pacote-1.zip", "pacote-2.zip", "pacote-3.zip"
        }, "Confira os insumos da revisão de Salas")
    run(root, ["scripts/transferencia.py", "--pacote", str(ROOMS)], 0, ["Calibração reproduzida"])
    run(root, ["scripts/operacao.py"], 0, ["Operação reproduzida"])
    run(root, ["scripts/manutencao.py", "--pacote", str(ORDERS)], 0, ["Oficina reproduzida"])
    for nome, codigo, representacao, ordem in [
        ("laboratorio/projeto/filtro.py", 1, 60, 50),
        ("laboratorio/solucao.py", 0, 100, 50),
        ("labs/revisao/a.py", 0, 100, 50),
        ("labs/revisao/c.py", 1, 100, 28),
    ]:
        run(root, ["laboratorio/propriedades.py", nome], codigo,
            [f"representação {representacao}/100", f"ordem {ordem}/50",
             "cancelamento 50/50", "preservação 50/50"])
    run(root, ["labs/descoberta/oficina.py", "--perguntar", "historico"], 0, ["sexta"])
    for arquivo, codigo, n, parecer in [
        ("starter.json", 1, 1, "2/2 · falsas rejeições 1/1"),
        ("solution.json", 0, 8, "0/2 · falsas rejeições 0/1"),
    ]:
        for lab, sinal in [("descoberta", f"{n}/8"), ("revisao", parecer)]:
            run(root, [f"labs/{lab}/oficina.py", "--avaliar", f"labs/{lab}/{arquivo}"],
                codigo, [sinal])
    run(root, ["labs/revisao/rodadas.py", "--help"], 0, ["confirmar", "conferir", "expor"])
    for nome in "abc":
        run(root, ["labs/revisao/oficina.py", "--diff", nome], 0,
            ["Conteúdo da proposta", "OK", "Ran 1 test" if nome == "c" else "Ran 2 tests"])
    run(root, ["labs/implementacao/check.py", "labs/implementacao/starter.py"], 1,
        ["2/7 consultas", "tela ['Z', 'A', 'S', 'C', 'F']"])
    run(root, ["labs/implementacao/check.py", "agenda/tela.py"], 0, ["7/7 consultas"])
    run(root, ["laboratorio/aceite.py", "agenda/dominio.py"], 0, ["5/5"])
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


def challenge():
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)
        (dest / "agenda").mkdir()
        (dest / "tests").mkdir()
        for name in ("__init__.py", "__main__.py", "web.py", "dominio.py", "CONTRATO.md"):
            shutil.copy(ROOT / "agenda" / name, dest / "agenda" / name)
        lab = ROOT / "labs/implementacao"
        shutil.copy(lab / "starter.py", dest / "agenda/tela.py")
        shutil.copy(lab / "PEDIDO.md", dest / "README.md")
        shutil.copy(lab / "test_inicial.py", dest / "tests/test_inicial.py")
        archive(CHALLENGE, dest, [p for p in dest.rglob("*") if p.is_file()])
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)
        with ZipFile(CHALLENGE) as z:
            z.extractall(dest)
        run(dest, ["-m", "unittest", "discover", "-s", "tests"], 0, ["OK"])
        cmd = ["labs/implementacao/check.py", "--projeto", str(dest)]
        run(ROOT, cmd, 1, ["2/7 consultas"])
        shutil.copy(ROOT / "tests/test_agenda.py", dest / "tests/test_agenda.py")
        suite = ["-m", "unittest", "discover", "-s", "tests"]
        run(dest, suite, 1, ["FAIL: test_regressao_da_tela", "failures=1"])
        shutil.copy(ROOT / "agenda/tela.py", dest / "agenda/tela.py")
        run(dest, suite, 0, ["OK"])
        run(ROOT, cmd, 0, ["7/7 consultas"])
        # Change only the download link in the returned application. A verifier
        # that builds its own URL or imports the reference would miss this.
        web = dest / "agenda/web.py"
        source = web.read_text()
        web.write_text(source.replace('urlencode({"visao": visao})',
                                      'urlencode({"visao": "todos"})'))
        run(ROOT, cmd, 1, ["arquivo diverge da tela", "2/7 consultas"])


def skill_packages():
    included = []
    shared = {}
    for name in SKILLS:
        folder = ROOT / "skills" / name
        refs = ("discovery", "slices", "brief") if name == SKILLS[0] else ("verification", "release", "report")
        common = ["scripts/handoff.py", "references/handoff.md",
                  *("example/" + f for f in ("plan.json", "observations.json", "witness.md",
                                             "change.md", "bundle.md"))]
        for path in common:
            data = (folder / path).read_bytes()
            require(shared.setdefault(path, data) == data, f"Skill copies differ: {path}")
        paths = [*common, "SKILL.md", "agents/openai.yaml", "references/sources.md",
                 *(f"references/{r}.md" for r in refs)]
        if name == "software-delivery-review":
            paths.extend(["references/security-context.md", "references/security-audit.json"])
        files = [folder / path for path in paths]
        included.extend(files)
        require(all(f.is_file() and not f.is_symlink() for f in files), name)
        require(f"name: {name}\n" in (folder / "SKILL.md").read_text(), name)
        require("$" + name in (folder / "agents/openai.yaml").read_text(), name)
        package = BOOK / (name + ".zip")
        archive(package, folder.parent, files)
        with tempfile.TemporaryDirectory() as tmp:
            with ZipFile(package) as z:
                z.extractall(tmp)
            root = Path(tmp) / name
            for f in root.rglob("*.md"):
                for href in re.findall(r"\]\(([^)]+)\)", f.read_text()):
                    url = urlsplit(href)
                    if not url.scheme and url.path:
                        target = (f.parent / unquote(url.path)).resolve()
                        require(target.is_relative_to(root.resolve()) and target.is_file(), href)
            run(root, ["scripts/handoff.py", "plan", "example/plan.json"], 0, ["plan_sha256"])
            run(root, ["scripts/handoff.py", "review", "example/plan.json",
                       "example/observations.json", "--candidate", "example/change.md",
                       "--artifact", "example/bundle.md", "--target", "sandbox"], 0,
                ["integration eligible", "release eligible"])

    return included


def sources():
    files = [*ROOT.glob("*.md"), ROOT / "Makefile", BOOK / "_quarto.yml",
             BOOK / "estilo.css", *BOOK.glob("*.qmd")]
    # Keep private series and review files out of the public practice archive.
    files.extend(ROOT / "evaluation" / name for name in
                 ("README.md", "baseline.py", "cases.json", "test_baseline.py"))
    files.extend(L07 / name for name in L07_PUBLIC)
    files.extend((ROOT / "tests").glob("test_*.py"))
    for name in ("labs", "laboratorio", "scripts", "agenda", "pedidos"):
        files.extend(f for f in (ROOT / name).rglob("*")
                     if not f.is_relative_to(L12) and not f.is_relative_to(L07) and f.suffix in {".py", ".md", ".json", ".cjs"})
    files.append(ROOT / "skills/README.md")
    files.extend(ROOT / "estudos/pocock" / n for n in ("README.md", "ensaio.py"))
    files.extend(ROOT / "skills/evaluation" / n for n in ("prepare.py", "protocol.md", "results.md"))
    files.extend(skill_packages())
    files.extend(L12 / nome for nome in INSTRUCTOR)
    files.extend(L12 / "inicio" / nome for nome in PARTICIPANT)
    nav = (BOOK / "_quarto.yml").read_text()
    for f in BOOK.glob("*.qmd"):
        require(f.name in nav, f"Missing navigation: {f}")
    chapters = []
    for f in files:
        if f.suffix not in {".md", ".qmd"}:
            continue
        body = f.read_text()
        if f.suffix == ".qmd":
            chapters.extend(int(n) for n in re.findall(r"^# (\d+)\. ", body, re.M))
        for href in re.findall(r"\]\(([^)]+)\)", body):
            url = urlsplit(href)
            if url.scheme or not url.path:
                continue
            target = (f.parent / unquote(url.path)).resolve()
            require(target in PACKAGES or target in files, f"Broken link {f}: {href}")
    require(sorted(chapters) == list(range(1, 25)), "Check chapter numbering")
    challenge()
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp) / "incidente"
        run(ROOT, ["labs/ambiente/preparar.py", "curto", str(dest)], 0, ["Cópia criada"])
        archive(ORDERS, dest, [p for p in dest.rglob("*") if p.is_file()])
        run(dest, ["-m", "unittest", "discover", "-s", "tests"], 0, ["OK"])
    inicio = L12 / "inicio"
    archive(ROOMS, inicio, [inicio / nome for nome in PARTICIPANT])
    archive(PRACTICE, ROOT, files)
    with tempfile.TemporaryDirectory() as tmp:
        with ZipFile(PRACTICE) as z:
            require({n for n in z.namelist() if n.startswith("labs/revisao/")} ==
                    {"labs/revisao/" + n for n in L07_PUBLIC}, "unexpected L07 files")
            require(z.testzip() is None, "invalid practice ZIP")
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
        require(not re.search(r'<script\b[^>]*\bsrc="https?://', path.read_text()),
                f"Offline page loads remote script: {path}")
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
    for package in PACKAGES:
        require((SITE / package.name).read_bytes() == package.read_bytes(), f"Stale {package.name}")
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
