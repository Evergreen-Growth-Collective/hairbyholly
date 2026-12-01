"""Build index.html (the live site) from src/concept-v10.html.
Live = the concept minus review-only bits: the dashed "note" labels and the before/after
slider (stand-in photos; it comes back when Holly sends real before/after pairs).
Run: python3 build.py
"""
import re
from pathlib import Path
here = Path(__file__).parent
s = (here / "src" / "concept-v10.html").read_text()
s = re.sub(r'\s*<p[^>]*><span class="note">.*?</span></p>', "", s)
ba = re.search(r'\n<section style="padding-top:0"><div class="wrap ba">.*?</div></section>\n', s, re.S)
assert ba, "before/after section not found"
s = s.replace(ba.group(0), "\n")
assert 'class="note"' not in s and 'class="slider' not in s
(here / "index.html").write_text(s)
print("built index.html", len(s))
