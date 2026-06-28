# The Goldilocks Rate

Static mirror of *The Goldilocks Rate* — a book site exploring currency protocols, monetary stability, and the mathematics of optimal rates.

**Live site:** https://nickgogerty.github.io/the-goldilocks-rate/

## Structure

```
site/                          # GitHub Pages root
├── index.html                 # Home
├── chapter/<slug>/            # Book chapters
├── part/part-i..v/            # Part landing pages
├── journal/                   # Journal index
└── wp-content/                # Theme assets, uploads, graphics
```

Source: WordPress site `the-goldilocks-rate.local` (Local-by-Flywheel),
mirrored with `wget --mirror --convert-links` and rewritten so absolute
URLs resolve under the Pages path `/the-goldilocks-rate/`.

## Refreshing the mirror

```bash
cd ~/Projects/the-goldilocks-rate
rm -rf site && mkdir site && cd site
wget --mirror --convert-links --adjust-extension --page-requisites \
     --no-parent --no-host-directories --restrict-file-names=windows \
     --span-hosts --domains=the-goldilocks-rate.local -e robots=off \
     --reject-regex '/wp-admin|/wp-login|xmlrpc|/feed|wp-json|/comments/feed' \
     http://the-goldilocks-rate.local/
# Rewrite absolute host refs → /the-goldilocks-rate
python3 -c "import os,re; pat=re.compile(r'https?://(?:www\.)?the-goldilocks-rate\.local'); \
[open(os.path.join(r,f),'w').write(pat.sub('/the-goldilocks-rate', open(os.path.join(r,f),encoding='utf-8',errors='ignore').read())) \
 for r,_,fs in os.walk('.') for f in fs if os.path.splitext(f)[1].lower() in {'.html','.htm','.css','.js','.xml','.txt'}]"
touch .nojekyll
cd .. && git add -A && git commit -m "Refresh mirror" && git push
```

## Publishing config

GitHub Pages: **branch `main`, folder `/site`**. `.nojekyll` present to
keep Jekyll out of `wp-content/`.
