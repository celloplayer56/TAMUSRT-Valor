import os
from urllib.parse import quote
import html, subprocess
import xml.etree.ElementTree as ET

def git(*a):
    return subprocess.check_output(["git", "-c", "core.quotepath=off", *a], encoding="utf-8", errors="replace")

rows = []
log = git("log", "--format=%x01%h %cs", "--name-status", "--no-renames", "--", "*.CDX1")
for block in log.split(chr(1))[1:]:
    head, *lines = block.strip().splitlines()
    sha, date = head.split()
    for line in filter(None, lines):
        status, path = line.split(chr(9), 1)
        if status == "D":
            continue
        try:
            root = ET.fromstring(git("show", sha + ":" + path).lstrip(chr(0xfeff)))
        except ET.ParseError:
            continue
        for s in root.iter("Simulation"):
            cells = [date, sha, path.removeprefix("aero_modeling/"), s.findtext("SustainerEngine", "")]
            cells += [s.findtext(k, "") for k in ("MaxAltitude", "MaxVelocity", "TimetoApogee")]
            tds = [html.escape(c) for c in cells]
            url = "/".join([os.environ.get("GITHUB_SERVER_URL", "https://github.com"),
                            os.environ.get("GITHUB_REPOSITORY", ""), "blob", sha, quote(path)])
            tds[1] = '<a href="' + url + '">' + sha + '</a>'
            rows.append("<tr>" + "".join("<td>" + t for t in tds))

head = "".join("<th>" + h for h in ["Date", "Commit", "File", "Motor", "Apogee (ft)", "Max speed (ft/s)", "Time to apogee (s)"])
with open("site/rasaero.html", "w", encoding="utf-8") as f:
    f.write('<meta charset="utf-8"><meta name="color-scheme" content="light dark"><title>RASAero history</title>'
            '<style>body{font-family:system-ui}td,th{padding:.4rem .8rem;text-align:left}</style>'
            '<h1>RASAero history</h1><p><a href="./">OpenRocket history</a></p><table><tr>' + head + "".join(rows) + "</table>")
