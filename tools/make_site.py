"""Turn the Claude Design page (Main.dc.html) into a standalone site for GitHub Pages."""
import re, sys, pathlib

SRC = pathlib.Path('/home/claude/canvas/project/Main.dc.html')
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/site')
MAP = [l.split() for l in pathlib.Path('/home/claude/scripts/assetmap.txt').read_text().splitlines() if l.strip()]
RUNTIME = pathlib.Path('/home/claude/scripts/runtime.js').read_text()

s = SRC.read_text()
helmet = re.search(r'<helmet>(.*?)</helmet>', s, re.S).group(1)
body = re.search(r'<x-dc>(.*?)</x-dc>', s, re.S).group(1).replace('<helmet>' + helmet + '</helmet>', '')
script = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', s, re.S).group(1)

def assets(t):
    for oid, _sha, ext in MAP:
        t = t.replace('/_blob/' + oid, 'assets/' + oid + '.' + ext)
        t = t.replace('"' + oid + '"', '"' + oid + '.' + ext + '"')
    return t.replace('/_blob/tour/', 'assets/tour/').replace("'/_blob/'", "'assets/'")

body, script, helmet = assets(body), assets(script), assets(helmet)
assert '/_blob/' not in body + script + helmet, 'an asset was left unmapped'

# A real site can open the mail app directly.
body = re.sub(r'href="https://mail\.google\.com/mail/\?view=cm&(?:amp;)?fs=1&(?:amp;)?to=bbiana27@gmail\.com" target="_blank" rel="noopener"',
              'href="mailto:bbiana27@gmail.com"', body)

title = 'Biana Levy · Product Manager'
desc = "Biana Levy, Product Manager. Three products I defined, designed and shipped: Billio, Link Bear and TripPro."
logo = 'assets/f3b373e2f2f2f90dba3d10cf927f95a0.png'

html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#6D3FD9">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
{helmet}
</head>
<body>
<div id="app"></div>
<template id="tpl">{body}</template>
<script>
{RUNTIME}
</script>
<script>
{script}
mountDC(Component, document.getElementById('app'), document.getElementById('tpl'));
</script>
</body>
</html>
'''
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'index.html').write_text(html)
(OUT / 'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#6D3FD9"/>'
  '<text x="32" y="44" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-size="34" fill="#fff">BL</text></svg>')
print('wrote', OUT / 'index.html', len(html))
