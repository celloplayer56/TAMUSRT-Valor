#!/usr/bin/env python3
"""Run once inside my-rocket: adds a team picker and hides the JARVIS, VISION and EDITH tabs."""
from pathlib import Path

wf = Path(".github/workflows/site.yml")
if not wf.exists():
    raise SystemExit("Run this from inside the my-rocket folder.")

Path("tools/customize_site.py").write_text(r'''from pathlib import Path

INDEX = """<style>#tab-predictions,#tab-vision,#tab-edith{display:none!important}</style>
<script>
(() => {
  const log = DATA.changelog || {};
  const teamOf = f => (f.match(/Valor_[0-9]+/) || [''])[0];
  const pick = document.createElement('select');
  pick.setAttribute('aria-label', 'Team');
  pick.add(new Option('All teams', ''));
  for (let n = 1; n <= 9; n++) pick.add(new Option('Valor ' + n, 'Valor_' + n));
  const ras = document.createElement('a');
  ras.textContent = 'RASAero';
  document.querySelector('header').append(pick, ' ', ras);
  function show(team, reset) {
    const mine = f => !team || teamOf(f) === team;
    for (const d of nav.querySelectorAll('.design')) d.style.display = mine(d.querySelector('.name').title) ? '' : 'none';
    const ids = ALL.filter(a => mine(a.file)).map(a => a.id);
    const kept = [...state.sel].filter(id => ids.includes(id));
    state.sel = new Set(reset || !kept.length ? ids : kept);
    DATA.changelog = Object.fromEntries(Object.entries(log).filter(e => mine(e[0])));
    if (['predictions', 'vision', 'edith'].includes(state.tab)) state.tab = 'history';
    const url = new URL(location.href);
    team ? url.searchParams.set('team', team) : url.searchParams.delete('team');
    window.history.replaceState(null, '', url);
    ras.href = 'rasaero.html' + url.search;
    pick.value = team;
    update();
  }
  pick.onchange = () => show(pick.value, true);
  show(new URLSearchParams(location.search).get('team') || '', false);
})();
</script>
"""

RAS = """<script>
const team = new URLSearchParams(location.search).get('team');
if (team) for (const r of document.querySelectorAll('tr'))
  if (r.cells[2].tagName === 'TD' && !r.textContent.includes(team + '/')) r.hidden = true;
document.querySelector('a').href = './' + location.search;
</script>
"""

page = Path("site/index.html")
text = page.read_text(encoding="utf-8")
end = text.rfind("</body>")
end = len(text) if end < 0 else end
page.write_text(text[:end] + INDEX + text[end:], encoding="utf-8")
with open("site/rasaero.html", "a", encoding="utf-8") as f:
    f.write(RAS)
''', encoding="utf-8")

text = wf.read_text(encoding="utf-8")
step = "      - run: python tools/customize_site.py\n"
if step not in text:
    marker = "      - uses: actions/upload-pages-artifact"
    if marker not in text:
        raise SystemExit("Could not find the upload step in site.yml.")
    wf.write_text(text.replace(marker, step + marker), encoding="utf-8")
print("Done. Now commit and push.")
