# The Goldilocks Rate

A book in progress by Nick Gogerty about why central banks aim for a little inflation, and whether 2% is the right number.

Site: https://nickgogerty.github.io/the-goldilocks-rate/ (served from `index.html` on `main`, so a merge publishes it)

## Editing the site

| To do this | Edit this |
|---|---|
| Turn on email signup | `substack` in `assets/site/config.js` |
| Turn on the sample chapter links | put the text in `sample/index.html`, then set `sample` in `assets/site/config.js` |
| Change the words | `index.html` |
| Change the look | `assets/site/site.css` |
| Change the charts | `assets/site/site.js` |
| Change the inflation targets | `data/inflation-targets.csv` and the matching list in `assets/site/site.js` |

Fonts are Schibsted Grotesk and Source Serif 4, both under the SIL Open Font License, served from this repository.

## Editing the book

The book is in `prepress/`. This is the only current text; the drafts in `docs/`, `book.html` and `book_v2.html` are out of date.

| To do this | Edit this |
|---|---|
| Change the words | `prepress/chapters/*.tex`, one file per chapter |
| Change the order of chapters | `prepress/body.tex` |
| Name a number for the floor | `\floornumbertrue` and `\floorvalue` in `prepress/goldilocks_book.tex` |
| Change a figure | `prepress/figures/make_figures.py`, with its data in `prepress/figures/data/` |
| Build the PDFs | `prepress/build.sh digital`, or `prepress`, `kdp`, `all` |

Do not run `prepress/md_to_latex.py`. It would overwrite the text with an old draft.

The second edition (December 2026) has 23 chapters, an annex and 83 figures. Every figure is drawn in black, white and gray, so the interior can be printed without color.

Chapters 16 to 18 grew out of the sample chapter in `sample/`. The sample is a shorter version of them, with the same wording and results.

Figure data come from the World Bank, FRED, the BIS, the IMF and the sources named in each caption. The files in `prepress/figures/data/` are the calculated results that the charts draw.

## Claims

Why 2% works, if it does, is an open question on the site. A rebuilt test did not support the draft's formula tying the best inflation rate to growth, so do not present that formula as a finding. The February 2026 drafts (`book.html`, `book_v2.html`, `docs/`, the PDFs in the root folder) contain numbers with no source, including a 27-year currency lifespan, a count of 95 currencies, a growth comparison and simulation results. Do not reuse them.

## Older material

### Structure

```
├── theme/goldilocks-rate/    WordPress custom theme (v3)
├── assets/
│   ├── graphics/             60 interactive HTML visualisations
│   └── book-cover.png        Old cover, do not use: it wrongly names a co-author
├── deploy/
│   ├── goldilocks-rate-export.xml   WXR import file for WordPress.com
│   ├── deploy_to_wpcom.py          API deployment script
│   ├── update-content-v2.php       WP-CLI content enrichment
│   ├── upload-cover.php             WP-CLI media upload
│   └── DEPLOY-TO-WPCOM.md          Deployment guide
└── docs/
    └── goldilocks_book.md           Full manuscript
```

### Deploy to WordPress.com

See `deploy/DEPLOY-TO-WPCOM.md` for full instructions.

**Quick import:**
1. Go to wordpress.com/import/thegoldilocksrate.wordpress.com
2. Upload `deploy/goldilocks-rate-export.xml`
3. Set homepage under Settings → Reading

### Graphics on GitHub Pages

Enable GitHub Pages on the `assets/graphics` folder to host interactive visualisations.

### JEL Classification

E31, E52, D85, G12
