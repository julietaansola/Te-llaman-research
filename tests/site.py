"""Check both languages, the protocol references and navigation without JavaScript."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import csv
import runpy
import os
import re
from threading import Thread
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
docs = root / "docs"
repo = "https://github.com/julietaansola/Te-llaman-research/blob/main/"
runpy.run_path(str(root / "tests/pilot.py"))["verify"]()
for md in [*root.glob("*.md"), *root.glob("protocols/*.md"), *root.glob("research/**/*.md")]:
    for path in re.findall(r'\]\(([^)]+)\)', md.read_text()):
        if not urlparse(path).scheme:
            assert (md.parent / path).is_file(), path

renderer = runpy.run_path(str(root / "scripts/render_tlr002.py"))
for name, destination in renderer["PAPERS"].items():
    assert renderer["render"](name) == destination.read_text()
with (docs / "trust-matrix.csv").open(encoding="utf-8", newline="") as source:
    cases = list(csv.DictReader(source))
assert [row["Caso"].split()[0] for row in cases] == [f"S{i:02}" for i in range(1, 12)]
assert all(len(row) == 7 and all(row.values()) for row in cases)
for correct, hidden in ((0, 2), (1, 3)):
    assert cases[correct]["Texto de interfaz propuesto"] == cases[hidden]["Texto de interfaz propuesto"]
library = (docs / "library.html").read_text()
bib = (root / "bibliography/references.bib").read_text()
with (root / "bibliography/evidence-matrix.csv").open() as matrix:
    records = list(csv.DictReader(matrix))
assert len(records) == len(set(row["ID"] for row in records)) == 24
for row in records:
    key = row["ID"]
    note = (root / "bibliography/reviews" / (key + ".md")).read_text()
    entry = bib.split("{" + key.replace("-", "") + ",", 1)[1].split("\n}", 1)[0]
    assert key in library and key in note
    for field in ("DOI", "PMID"):
        if row[field]:
            assert all(row[field] in text for text in (entry, note, library))
        else:
            assert key in ("REF-010", "REF-011", "REF-020")
            url = re.search(r"url = [{]([^}]+)", entry).group(1)
            assert url in library and url in note

# Match external citations to the exact record, including excluded sources.
for paper in (root / "research").glob("TLR-*.md"):
    for line in paper.read_text().splitlines():
        for url in re.findall(r"\]\((https://(?!github\.com/)[^)]+)\)", line):
            citation = re.search(r"REF-\d{3}", line)
            assert citation, (paper, url)
            key = citation.group()
            entry = bib.split("{" + key.replace("-", "") + ",", 1)[1].split("\n}", 1)[0]
            row = next(record for record in records if record["ID"] == key)
            assert url in entry or url in (
                "https://doi.org/" + row["DOI"],
                "https://pubmed.ncbi.nlm.nih.gov/" + row["PMID"] + "/",
            ), (paper, key, url)

with ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=docs)) as server, sync_playwright() as pw:
    Thread(target=server.serve_forever, daemon=True).start()
    origin = "http://127.0.0.1:" + str(server.server_port)
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
    for width in (320, 390, 768, 900, 1280):
        for route, lang, switch in (("/", "es-AR", "en"), ("/en.html", "en", "es-AR")):
            page = browser.new_page(viewport={"width": width, "height": 850}, java_script_enabled=False)
            errors = []
            page.on("response", lambda r: errors.append(r.url) if r.status >= 400 or not r.url.startswith(origin) else None)
            page.goto(origin + route)
            assert page.locator("html").get_attribute("lang") == lang
            assert page.locator("main h1").count() == 1
            assert not page.locator("script, form, iframe").count()
            assert page.evaluate("Array.from(document.images).every(img => img.naturalWidth > 0)")
            page.keyboard.press("Tab")
            assert page.locator(".skip:focus").count() == 1
            page.keyboard.press("Enter")
            page.wait_for_url("**/#contenido" if route == "/" else "**/en.html#contenido", timeout=3000)
            for link in page.locator('a[href^="#"]').all():
                assert page.locator(link.get_attribute("href")).count() == 1
            targets = [link.get_attribute("href").removeprefix(repo) for link in page.locator(f'a[href^="{repo}"]').all()]
            assert set(targets) == {"JOURNAL.md", *(str(p.relative_to(root)) for p in root.glob("protocols/*.md"))}
            for summary in page.locator("summary").all():
                summary.focus()
                summary.press("Enter")
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert page.locator("details[open]").count() == 2
            page.locator(".language").click()
            assert page.locator("html").get_attribute("lang") == switch
            assert not errors, errors
            page.close()
            print(lang, width, "OK")
    for width in (320, 390, 1280):
        page = browser.new_page(viewport={"width": width, "height": 850}, java_script_enabled=False)
        for home in ("/", "/en.html"):
            page.goto(origin + home)
            assert page.locator('#documentos a[download]').count() == 2
            paths = page.locator('#documentos a[href$=".html"]').evaluate_all("links => links.map(a=>a.href)")
            assert len(paths) == 2
            for route, lang, count in (("library", "es", 21), ("beyond-hearing", "en", 0), ("waiting-to-be-called", "en", 1), ("amb-framework", "en", 0), ("cognitive-autonomy", "en", 1), ("trust-in-silence", "en", 1), ("measurement", "en", 0)):
                page.goto(origin + home)
                page.locator(f'a[href="./{route}.html"]').click()
                assert page.locator("html").get_attribute("lang") == lang
                assert page.locator("main h1").count() == 1
                revised = {
                    "beyond-hearing": (2, 10, 0),
                    "waiting-to-be-called": (2, 3, 0),
                    "amb-framework": (3, 9, 2),
                    "cognitive-autonomy": (3, 6, 2),
                }
                if route in revised:
                    paragraphs, dois, lists = revised[route]
                    assert "v0.2" in page.locator("article p").first.inner_text()
                    assert page.get_by_text("Research ongoing.", exact=True).count() == 1
                    assert page.locator('article p[lang="es"]').count() == paragraphs
                    assert page.locator('article a[href^="https://doi.org/"]').count() == dois
                    assert page.locator("article ol").count() == lists
                    for steps in page.locator("article ol").all():
                        assert steps.locator("li").count() == 4
                    for link in page.locator('a[href^="#"]').all():
                        assert page.locator(link.get_attribute("href")).count() == 1
                if route in ("trust-in-silence", "measurement"):
                    assert page.locator('article p[lang="es"]').count() == 3
                    assert page.locator("figure figcaption").count() == 2
                    for figure in page.locator("figure").all():
                        assert figure.locator("ol li").count() == 4
                    for link in page.locator('a[href^="#"]').all():
                        assert page.locator(link.get_attribute("href")).count() == 1
                    expected = {"measurement": 2, "trust-in-silence": 4}.get(route, 6)
                    assert page.locator('article a[href^="https://doi.org/"]').count() == expected
                if route == "measurement":
                    assert page.locator('article a[href="./gate-schedule.csv"][download]').count() == 1
                    assert page.locator("article p").first.inner_text() != ""
                    assert page.get_by_text("Research ongoing.", exact=True).count() == 1
                if route == "trust-in-silence":
                    assert page.locator('#matrix[lang="es"] summary').count() == 11
                    assert page.locator('#matrix a[download][href="./trust-matrix.csv"]').count() == 1
                    for summary in page.locator("#matrix summary").all():
                        summary.press("Enter")
                    assert page.locator("#matrix details[open] dd").count() == 66
                assert page.locator('a[href^="https://pubmed.ncbi.nlm.nih.gov/"]').count() == count
                assert not page.locator("script, iframe, form").count()
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            for path in paths:
                assert page.goto(path).ok
                assert page.locator("h1").count() == 1
                page.locator("summary").press("Enter")
                for a in page.locator('a[href^="#"]').all():
                    assert page.locator(a.get_attribute("href")).count() == 1
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                filename = Path(urlparse(path).path).with_suffix(".pdf").name
                assert (docs / "papers" / filename).read_bytes().startswith(b"%PDF-")
                assert page.locator(f'a[href="./{filename}"]').count() == 1
        page.close()
    browser.close()
    server.shutdown()
