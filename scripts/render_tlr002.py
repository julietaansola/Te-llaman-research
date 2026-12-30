"""Render TLR-002 from its headings, paragraphs and inline HTTPS links."""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs/waiting-to-be-called.html"


def render():
    source = (ROOT / "research/TLR-002-waiting-to-be-called.md").read_text()
    blocks = source.strip().split("\n\n")
    title = escape(blocks[0].removeprefix("# "))
    lines = [f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Te llaman Research</title>
<link rel="stylesheet" href="./research.css">
<style>
main {{width:min(100% - 2rem,67ch);margin:2rem auto 5rem;overflow-wrap:anywhere}}
main h1 {{font-size:clamp(2rem,6vw,3.6rem)}}
main h2 {{border-top:1px solid var(--line);padding-top:1em;margin:1.6em 0 .6em;font-size:1.8rem}}
main p {{margin:1rem 0}}
main a {{text-decoration:underline}}
@media print {{nav,.skip {{display:none}} h2 {{break-after:avoid}}}}
</style>
</head>
<body>
<a class="skip" href="#paper">Skip to paper</a>
<main>
<nav aria-label="Research"><a href="./index.html" lang="es">Inicio</a> · <a href="./en.html">Home</a> · <a href="./library.html" lang="es">Biblioteca</a> · <a href="#resumen" lang="es">Resumen</a> · <a href="#sources">Sources</a></nav>
<article id="paper">"""]
    spanish = False
    for block in blocks:
        tag = "h1" if block.startswith("# ") else "h2" if block.startswith("## ") else "p"
        if tag == "h2":
            spanish = block == "## Resumen"
        attr = ' lang="es"' if spanish else ''
        if block == "## Resumen":
            attr += ' id="resumen"'
        if block == "## References and reading notes":
            attr += ' id="sources"'
        body = re.sub(r'\[([^]]+)\]\((https://[^)]+)\)', r'<a href="\2">\1</a>', escape(block.lstrip("# ")))
        lines.append(f"<{tag}{attr}>{body}</{tag}>")
    return "\n".join(lines) + "\n</article>\n</main>\n</body>\n</html>\n"


if __name__ == "__main__":
    OUTPUT.write_text(render())
