"""Render working papers TLR-001 through TLR-006."""
from html import escape
from pathlib import Path
import csv
import re

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs/waiting-to-be-called.html"


PAPERS = {
    "TLR-001-beyond-hearing": ROOT / "docs/beyond-hearing.html",
    "TLR-002-waiting-to-be-called": OUTPUT,
    "TLR-003-amb-framework": ROOT / "docs/amb-framework.html",
    "TLR-004-cognitive-autonomy": ROOT / "docs/cognitive-autonomy.html",
    "TLR-005-trust-in-silence": ROOT / "docs/trust-in-silence.html",
    "TLR-006-measurement": ROOT / "docs/measurement.html",
}


def render_matrix():
    with (ROOT / "docs/trust-matrix.csv").open(encoding="utf-8", newline="") as source:
        rows = csv.DictReader(source)
        lines = ['<div id="matrix" lang="es">', '<h3>Matriz de confianza y fiabilidad</h3>',
                 '<p>Once situaciones ficticias para el diseño del estudio. S03 y S04 muestran mensajes incorrectos a propósito, solo para el simulador. Los tiempos son ilustrativos. Las alternativas deben estar disponibles en el lugar.</p>',
                 '<p><a href="./trust-matrix.csv" download>Descargar matriz en español (CSV)</a></p>']
        for row in rows:
            case = row.pop("Caso")
            lines.append(f'<details><summary>{escape(case)}</summary><dl>')
            for key, value in row.items():
                lines.append(f'<dt>{escape(key)}</dt><dd>{escape(value)}</dd>')
            lines.append('</dl></details>')
    return "\n".join(lines + ['</div>'])


def render(name="TLR-002-waiting-to-be-called"):
    source = (ROOT / "research" / (name + ".md")).read_text()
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
    if any(block.startswith("### Figure ") for block in blocks):
        lines[0] = lines[0].replace("</style>", """figure {margin:2rem 0;background:#eef4ef;padding:1rem;border-left:4px solid var(--sea)}
figcaption {font:1.35rem/1.3 var(--serif);margin-bottom:1rem}
figure ol {list-style:none;padding:0;counter-reset:step;display:grid;gap:.7rem}
figure li {background:white;padding:.8rem;counter-increment:step}
figure li::before {content:counter(step,decimal-leading-zero);color:var(--sea);font-weight:bold;margin-right:.6rem}
figure strong {color:var(--sea)}
figure span {display:block;margin-top:.35rem}
@media(min-width:46rem) {figure ol {grid-template-columns:1fr 1fr}}
@media print {figure {break-inside:avoid}}
</style>""")
    if name == "TLR-005-trust-in-silence":
        lines[0] = lines[0].replace("</style>", """#matrix {margin-block:2rem}
#matrix h3 {font-size:1.5rem}
#matrix summary {cursor:pointer;color:var(--sea);font-weight:600;padding:.75rem 0}
#matrix dt {font-weight:600;margin-top:1rem}
#matrix dd {margin:0}
#matrix dl {padding:0 1rem 1rem;border-left:3px solid var(--line)}
</style>""")
    if not any(block.startswith("### Figure ") for block in blocks) and any(block.startswith("1. ") for block in blocks):
        lines[0] = lines[0].replace("</style>", """article h3 {font-size:1.4rem;margin-top:1.7rem}
article ol {padding-inline-start:1.7rem}
article li {padding:0.4rem 0 0.4rem 0.25rem}
article li::marker {color:var(--sea);font-weight:bold}
</style>""")
    spanish = False
    figure_open = False
    for block in blocks:
        if block.endswith("](../docs/trust-matrix.csv)"):
            lines.append(render_matrix())
            continue
        if block.startswith("### Figure "):
            lines.append(f'<figure><figcaption>{escape(block[4:])}</figcaption>')
            figure_open = True
            continue
        if figure_open:
            lines.append('<ol role="list">')
            for step in block.splitlines():
                label, detail = step.split(". ", 1)[1].split(" — ", 1)
                lines.append(f'<li><strong>{escape(label)}</strong><span>{escape(detail)}</span></li>')
            lines.append("</ol></figure>")
            figure_open = False
            continue
        if block.startswith("### "):
            lines.append(f"<h3>{escape(block[4:])}</h3>")
            continue
        if block.startswith("1. "):
            lines.append("<ol>")
            for number, step in enumerate(block.splitlines(), 1):
                prefix = f"{number}. "
                if not step.startswith(prefix):
                    raise ValueError(f"Unexpected list numbering in {name}")
                lines.append(f"<li>{escape(step[len(prefix):])}</li>")
            lines.append("</ol>")
            continue
        tag = "h1" if block.startswith("# ") else "h2" if block.startswith("## ") else "p"
        if tag == "h2":
            spanish = block == "## Resumen"
        attr = ' lang="es"' if spanish else ''
        if block == "## Resumen":
            attr += ' id="resumen"'
        if block in ("## References and reading notes", "## Sources and study design"):
            attr += ' id="sources"'
        body = re.sub(r'\[([^]]+)\]\((https://[^)]+)\)', r'<a href="\2">\1</a>', escape(block.lstrip("# ")))
        body = re.sub(r'\[([^]]+)\]\(\.\./docs/([a-z-]+\.html)\)', r'<a href="./\2">\1</a>', body)
        body = re.sub(r'\[([^]]+)\]\(\.\./docs/gate-schedule\.csv\)', r'<a href="./gate-schedule.csv" download>\1</a>', body)
        lines.append(f"<{tag}{attr}>{body}</{tag}>")
    return "\n".join(lines) + "\n</article>\n</main>\n</body>\n</html>\n"


if __name__ == "__main__":
    for name, destination in PAPERS.items():
        destination.write_text(render(name))
