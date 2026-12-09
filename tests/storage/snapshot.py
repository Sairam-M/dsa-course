"""Content snapshot for the storage change (guide/STORAGE_CHANGE_LOG.md, tests 1 and 2).

Usage: python3 tests/storage/snapshot.py OUTDIR
Writes OUTDIR/course.json   the built course (live and preview) with quiz item ids and flashcard ids removed
       OUTDIR/ids.json      for each quiz item: its id and its position id (part-n); for each flashcard: its id
Run it before and after a storage change; course.json must be identical, and in ids.json every id must
equal the position id it had before."""
import sys, json, copy, pathlib
root = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(root / "content"))
import m1s1, practice, preview
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
C = copy.deepcopy(m1s1.COURSE)
C["module"] = practice.MODULE; C["modules"] = practice.MODULES
def blocks(p): return p["blocks"] if not p.get("steps") else [b for s in p["steps"] for b in s["blocks"]]
ids = {"quiz": [], "cards": []}
def strip(course, record):
    for p in course["parts"]:
        pos = 0
        for b in blocks(p):
            if b["k"] == "quiz":
                for it in b["items"]:
                    if record: ids["quiz"].append({"part": p["id"], "pos": f'{p["id"]}-{pos}', "id": it.get("id")})
                    it.pop("id", None); pos += 1
            if b["k"] == "board" and b["name"] == "flash":
                for i, c in enumerate(b["cfg"]["cards"]):
                    if record: ids["cards"].append({"pos": i, "id": c.get("id")})
                    c.pop("id", None)
    return course
P = preview.apply(C)
(out / "course.json").write_text(json.dumps({"live": strip(C, True), "preview": strip(P, False)}, ensure_ascii=False, indent=1, sort_keys=True))
(out / "ids.json").write_text(json.dumps(ids, ensure_ascii=False, indent=1))
print("quiz items", len(ids["quiz"]), "cards", len(ids["cards"]))
