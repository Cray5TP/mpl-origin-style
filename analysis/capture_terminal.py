"""Runs the install/demo commands for real and bakes their output into assets/src/terminal.html.
Run from the repo root: python analysis/capture_terminal.py"""
import html
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CMDS = [
    ("pip install . | tail -n 1", 1),
    ("python -c \"import originstyle,matplotlib as m;originstyle.use();print(m.rcParams['xtick.direction'])\"", 0),
    ("python examples/xrd.py", 0),
    ("python -m pytest -q | tail -n 1", 0),
]
subprocess.run([sys.executable, "-m", "pip", "uninstall", "-y", "-q", "originstyle"], cwd=ROOT)
lines = []
for cmd, _ in CMDS:
    out = subprocess.run(cmd, shell=True, cwd=ROOT, capture_output=True, text=True).stdout.strip()
    lines += [["cmd", cmd], ["out", html.escape(out).replace("\n", "\n")]]
tpl = ROOT / "assets" / "src" / "terminal.html"
s = tpl.read_text(encoding="utf-8")
s = re.sub(r"const L=\[.*?\]; /\*LINES\*/|const L=\[.*?\n\];", lambda m: "const L=" + json.dumps(lines, ensure_ascii=False) + "; /*LINES*/", s, count=1, flags=re.S)
tpl.write_text(s, encoding="utf-8")
print(json.dumps(lines, indent=1))
