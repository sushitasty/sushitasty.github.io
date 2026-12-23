"""Run from the repo root after adding or updating a game:  python3 tools/add-save-namespace.py

1. Puts the shared save script first in every game's <head>, so each game's saves stay separate.
2. Writes legacy-saves.js: the save names each game used before that script existed, so the home page
   can move old saves into the right game's space (and the Reset button can find them).
Safe to run again.
"""
import json, pathlib, re

TAG = '<script src="../../save-namespace.js"></script>'
root = pathlib.Path(__file__).resolve().parent.parent
legacy = {}

for page in sorted((root / "games").glob("*/index.html")):
    folder = page.parent.name
    html = page.read_text(encoding="utf-8")
    if TAG not in html:
        m = re.search(r"<head(\s[^>]*)?>", html, re.I) or re.search(r"<html(\s[^>]*)?>", html, re.I)
        html = html[:m.end()] + "\n" + TAG + html[m.end():] if m else TAG + "\n" + html
        page.write_text(html, encoding="utf-8")
        print("added tag", folder)
    # Save names: string literals passed to localStorage, or constants passed in by name.
    names = set()
    for m in re.finditer(r"localStorage\.(?:getItem|setItem|removeItem)\(\s*(['\"`])([^'\"`$]{1,60})", html):
        names.add(m.group(2))
    for m in re.finditer(r"localStorage\.(?:getItem|setItem|removeItem)\(\s*([A-Za-z_$][\w$]*)\s*[,)]", html):
        d = re.search(r"(?:const|let|var)\s+" + re.escape(m.group(1)) + r"\s*=\s*(['\"`])([^'\"`$]{1,60})\1", html)
        if d:
            names.add(d.group(2))
    if names:
        legacy[folder] = sorted(names)

out = "// Made by tools/add-save-namespace.py. Save names each game used before save-namespace.js;\n" \
      "// a stored key that starts with one of these belongs to that game.\n" \
      "window.LEGACY_SAVES = " + json.dumps(legacy, indent=1) + ";\n"
(root / "legacy-saves.js").write_text(out, encoding="utf-8")
print("legacy-saves.js:", sum(len(v) for v in legacy.values()), "names for", len(legacy), "games")
