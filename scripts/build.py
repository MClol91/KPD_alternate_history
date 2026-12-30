"""Baut das Spiel für Deutsch und Englisch neu (Aufruf im Projektordner: python scripts/build.py).

`dendrynexus make-html` überschreibt `out/html/core.js` mit der Standardfassung.
Damit die Anpassungen des Projekts in dieser Datei (deutsche Beschriftungen,
Laden von Spielständen, Musikplayer) erhalten bleiben, wird danach nur das darin
eingebettete Spiel ausgetauscht.
"""

import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE = os.path.join(ROOT, "out", "html", "core.js")
COMPILED = os.path.join(ROOT, "out", "game.json")
GAME = os.path.join(ROOT, "out", "html", "game.json")
EMBEDDED = re.compile(r"(window\.game\s*=\s*\{\s*compiled:\s*)'(?:[^'\\]|\\.)*'", re.S)


def js_string(text):
    text = text.replace("\\", "\\\\").replace("'", "\\'")
    text = text.replace("\r", "\\r").replace("\n", "\\n")
    text = text.replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    return "'" + text + "'"


def main():
    with open(CORE, encoding="utf-8", newline="") as f:
        core = f.read()
    if len(EMBEDDED.findall(core)) != 1:
        sys.exit("Eingebettetes Spiel in out/html/core.js nicht gefunden.")

    if os.path.exists(COMPILED):
        os.remove(COMPILED)
    try:
        subprocess.run("npx dendrynexus make-html", shell=True, cwd=ROOT, check=True)
        with open(COMPILED, encoding="utf-8", newline="") as f:
            game = f.read()
        core = EMBEDDED.sub(lambda m: m.group(1) + js_string(game), core)
    finally:
        with open(CORE, "w", encoding="utf-8", newline="") as f:
            f.write(core)

    shutil.copyfile(COMPILED, GAME)
    subprocess.run([sys.executable, os.path.join("scripts", "build_en.py")], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
