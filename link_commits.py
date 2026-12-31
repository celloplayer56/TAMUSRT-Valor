#!/usr/bin/env python3
"""Run once inside my-rocket: makes RASAero commit IDs link to that version of the file."""
from pathlib import Path

p = Path("tools/ras_history.py")
if not p.exists():
    raise SystemExit("Run this from inside the my-rocket folder.")
text = p.read_text(encoding="utf-8")
old = 'rows.append("<tr>" + "".join("<td>" + html.escape(c) for c in cells))'
new = '''tds = [html.escape(c) for c in cells]
            url = "/".join([os.environ.get("GITHUB_SERVER_URL", "https://github.com"),
                            os.environ.get("GITHUB_REPOSITORY", ""), "blob", sha, quote(path)])
            tds[1] = '<a href="' + url + '">' + sha + '</a>'
            rows.append("<tr>" + "".join("<td>" + t for t in tds))'''
if "from urllib.parse import quote" in text:
    print("Already added.")
elif old not in text:
    raise SystemExit("ras_history.py looks different than expected; nothing changed.")
else:
    p.write_text("import os\nfrom urllib.parse import quote\n" + text.replace(old, new), encoding="utf-8")
    print("Done. Now commit and push.")
