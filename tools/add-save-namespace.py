"""Put the shared save script first in every game's <head>, so each game's saves stay separate.

Run from the repo root after adding or updating a game:  python3 tools/add-save-namespace.py
Safe to run again: games that already have the tag are left alone.
"""
import pathlib, re

TAG = '<script src="../../save-namespace.js"></script>'
root = pathlib.Path(__file__).resolve().parent.parent

for page in sorted((root / "games").glob("*/index.html")):
    html = page.read_text(encoding="utf-8")
    if TAG in html:
        print("ok      ", page.parent.name)
        continue
    m = re.search(r"<head(\s[^>]*)?>", html, re.I) or re.search(r"<html(\s[^>]*)?>", html, re.I)
    if m:
        html = html[:m.end()] + "\n" + TAG + html[m.end():]
    else:
        html = TAG + "\n" + html
    page.write_text(html, encoding="utf-8")
    print("added   ", page.parent.name)
