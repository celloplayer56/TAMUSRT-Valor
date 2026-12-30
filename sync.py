import subprocess, time
from pathlib import Path
root = Path(__file__).resolve().parent
git = lambda *a: subprocess.run(["git", *a], cwd=root).returncode
stamps = lambda: {p: p.stat().st_mtime for p in (root / "aero_modeling").rglob("*") if p.suffix.lower() in (".ork", ".cdx1", ".eng", ".rse")}
seen = {}
while True:
    now = stamps()
    if now != seen:
        time.sleep(3)
        if stamps() == now:
            git("add", "-A", "aero_modeling")
            if git("diff", "--cached", "--quiet"):
                git("commit", "-m", time.strftime("Rocket update %Y-%m-%d %H:%M"))
            if git("pull", "--rebase", "--autostash") or git("push"):
                print("Sync failed; see the message above.")
            seen = now
    time.sleep(2)
