"""Builds why-two-percent.html and why-two-percent.pdf. Needs pandoc, Node and Playwright's Chromium."""
import re
import subprocess
from pathlib import Path

import figures

HERE = Path(__file__).parent
CAPTIONS = {
    "fig1": ("New Zealand aimed low, and inflation fell fast",
             "Consumer price inflation, yearly average, 1970 to 2025. The shaded band is the target: 0% to 2%, then 0% to 3% from 1996 and 1% to 3% from 2002. Source: World Bank; McDermott and Williams (2018)."),
    "fig2": ("Rich countries agree on 2%. The rest of the world does not",
             "Each dot is one inflation target. Ranges are shown at their midpoint. Source: IMF how-to note 2026/004, tables 1 and 2."),
    "fig3": ("Faster growth cuts costs sooner, but not one for one",
             "Yearly fall in unit cost under Wright’s law when output has long grown at a steady rate, for three learning rates. Red dots: output growth of 2% cuts costs by 0.6%, and growth of 6.5% cuts them by 2%. Source: author’s calculation."),
    "fig4": ("Falling prices make an old debt heavier",
             "Real weight of a fixed yearly payment, with the first payment set to 100. Source: author’s calculation."),
    "fig5": ("The rule: lean with growth, but never below the floor",
             "Illustration of the hypothesis. The slope and the height of the floor are not measured."),
    "fig6": ("The hill: too little inflation and too much both get in the way of trade",
             "Illustration of the hypothesis. The dashed line shows the same inflation once people expect it to get worse."),
    "fig7": ("Targets lean with potential growth. They do not match it",
             "45 inflation targets against potential growth, 2010 to 2019. Source: IMF how-to note 2026/004; World Bank Potential Growth Database; author’s calculation."),
}


def main():
    for draw in (figures.fig1, figures.fig2, figures.fig3, figures.fig4, figures.fig5, figures.fig6, figures.fig7):
        draw()
    source = (HERE / "why-two-percent.md").read_text()
    meta, body_md = source.split("---\n", 2)[1:]
    info = dict(re.findall(r'^(\w+): "(.*)"$', meta, re.M))
    body = subprocess.run(["pandoc", "-f", "markdown+smart", "-t", "html5"], input=body_md, capture_output=True, text=True, check=True).stdout
    for n, (key, (title, caption)) in enumerate(CAPTIONS.items(), 1):
        svg = (HERE / "figures" / f"{key}.svg").read_text()
        block = f'<figure id="{key}"><p class="ft">{title}</p>{svg}<figcaption><b>Figure {n}.</b> {caption}</figcaption></figure>'
        body, hits = re.subn(rf'<div id="{key}" class="figure">\s*</div>', lambda _: block, body)
        assert hits == 1, key
    body, hits = re.subn(r'(<(?:section|div|aside)[^>]*footnotes[^>]*>)\s*(?:<hr\s*/?>)?', r"\1<h2>Sources and notes</h2>", body)
    assert hits == 1
    html = f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{info['title']} | The Goldilocks Rate</title><meta name="description" content="{info['subtitle']}">
<link rel="stylesheet" href="style.css"></head><body>
<header><p class="book">The Goldilocks Rate: sample chapter</p><h1>{info['title']}</h1>
<p class="sub">{info['subtitle']}</p><p class="author">{info['author']}</p></header>
<main>{body}</main></body></html>"""
    (HERE / "why-two-percent.html").write_text(html)
    script = ("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
              f"await p.goto('file://{HERE.resolve()}/why-two-percent.html');await p.evaluate(()=>document.fonts.ready);"
              f"await p.pdf({{path:'{HERE.resolve()}/why-two-percent.pdf',preferCSSPageSize:true,printBackground:true,tagged:true,outline:true}});await b.close()}})()")
    subprocess.run(["node", "-e", script], check=True)


if __name__ == "__main__":
    main()
