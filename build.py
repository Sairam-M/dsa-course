"""Run content (which verifies every key), then inline everything into dist/."""
import json, sys, pathlib
root = pathlib.Path(__file__).parent
sys.path.insert(0, str(root / "content"))
import m1s1, practice
m1s1.COURSE["module"] = practice.MODULE
m1s1.COURSE["modules"] = practice.MODULES
# structural checks on keys
n = 0
for p in m1s1.PARTS:
    for b in (p["blocks"] if not p.get("steps") else [x for s in p["steps"] for x in s["blocks"]]):
        if b["k"] == "quiz":
            for it in b["items"]:
                n += 1
                if it["k"] == "mcq": assert it["a"] in it["o"], it["q"]
                if it["k"] == "multi": assert all(a in it["o"] for a in it["a"]) and 0 < len(it["a"]) < len(it["o"]), it["q"]
                if it["k"] == "order": assert sorted(it["a"]) == sorted(it["items"])
data = json.dumps(m1s1.COURSE, ensure_ascii=False).replace("</", "<\\/")
css = (root / "src/style.css").read_text()
js = "const COURSE=" + data + ";\n" + (root / "src/boards.js").read_text() + "\n" + (root / "src/wins.js").read_text() + "\n" + (root / "src/app.js").read_text()
frag = f"""<title>DSA Foundations Lab</title>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500&display=swap">
<style>{css}</style>
<div id="app"></div>
<script>{js}</script>
"""
(root / "dist").mkdir(exist_ok=True)
(root / "dist/artifact.html").write_text(frag)
(root / "dist/index.html").write_text("<!doctype html><html lang=en><head><meta charset=utf-8>" + frag + "</head></html>")
(root / "docs").mkdir(exist_ok=True)
(root / "docs/index.html").write_text("<!doctype html><html lang=en><head><meta charset=utf-8>" + frag + "</head></html>")  # GitHub Pages
(root / "docs/.nojekyll").write_text("")
# Preview of the one-card-at-a-time design: docs/preview/ only, the live page above is unchanged
import preview
pc = preview.apply(m1s1.COURSE)
pdata = json.dumps(pc, ensure_ascii=False).replace("</", "<\\/")
pjs = "window.PREVIEW_KEY='dsa-m1s1-preview';\nconst COURSE=" + pdata + ";\n" + (root / "src/boards.js").read_text() + "\n" + (root / "src/wins.js").read_text() + "\n" + (root / "src/preview/flow.js").read_text() + "\n" + (root / "src/app.js").read_text()
pfrag = frag.replace("<title>DSA Foundations Lab</title>", "<title>Preview: DSA Foundations Lab</title>").replace(css, css + (root / "src/preview/flow.css").read_text()).replace(js, pjs)
(root / "docs/preview").mkdir(exist_ok=True)
(root / "docs/preview/index.html").write_text("<!doctype html><html lang=en><head><meta charset=utf-8><meta name=robots content=noindex>" + pfrag + "</head></html>")
(root / "dist/preview.html").write_text("<!doctype html><html lang=en><head><meta charset=utf-8>" + pfrag + "</head></html>")
print("parts", len(m1s1.PARTS), "quiz items", n, "bytes", len(frag))
