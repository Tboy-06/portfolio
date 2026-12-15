"""Build standalone.html: index.html with every screenshot embedded as a data: URI.

Some viewers (such as Claude artifacts) only allow images given as data: URIs,
so the page's separate shots/*.webp files show up as broken images there.
The standalone copy needs no other files.  Run:  python build.py
"""
import base64, json, re
from pathlib import Path

here = Path(__file__).parent
html = (here / 'index.html').read_text(encoding='utf-8')
uri = {}
for f in sorted((here / 'shots').glob('*.webp')):
    uri['shots/' + f.name] = 'data:image/webp;base64,' + base64.b64encode(f.read_bytes()).decode()

# The preload hint points at a file that will not exist next to the standalone copy.
html = re.sub(r'<link rel="preload" as="image" href="shots/[^"]+"[^>]*>\n?', '', html)
# Images on the page at load get their picture inline, so they show even without script.
html = re.sub(r'(<img\b[^>]*?\ssrc=")(shots/[^"]+)(")', lambda m: m[1] + uri[m[2]] + m[3], html)
# Everything the switcher and the pagers swap in comes from one map the page script reads.
missing = sorted(set(re.findall(r'"(shots/[^"]+)"', html)) - set(uri))
assert not missing, f'missing screenshots: {missing}'
html = html.replace('<script src="https://cdn.jsdelivr.net/npm/animejs',
                    '<script>window.SHOTS = ' + json.dumps(uri) + ';</script>\n<script src="https://cdn.jsdelivr.net/npm/animejs', 1)
(here / 'standalone.html').write_text(html, encoding='utf-8')
print(f'standalone.html: {len(html) / 1024:.0f} KB, {len(uri)} screenshots embedded')
