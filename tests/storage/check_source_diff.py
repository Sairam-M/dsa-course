"""Test 4 of the storage change: in content/m1s1.py, the only content lines that may change are ones that gained
an id. Removes every inserted id="<part>-<n>" and every flashcard id "rNN", then diffs against the old file
(default: the commit before the storage change). Prints whatever else differs; it must be only the helper
functions, the finalize block and the flashcard list comprehension.
Usage: python3 tests/storage/check_source_diff.py [old git revision]"""
import re, sys, subprocess, difflib, pathlib
root = pathlib.Path(__file__).resolve().parent.parent.parent
rev = sys.argv[1] if len(sys.argv) > 1 else "c63b3a0"
old = subprocess.run(["git", "show", f"{rev}:content/m1s1.py"], cwd=root, capture_output=True, text=True, check=True).stdout
new = (root / "content/m1s1.py").read_text()
n_ids = len(re.findall(r' id="[\w.]+-\d+"', new)); n_cards = len(re.findall(r'^ \("r\d\d", ', new, flags=re.M))
s = re.sub(r', id="[\w.]+-\d+"\)', ")", new)
s = re.sub(r' id="[\w.]+-\d+"', "", s)
s = re.sub(r'^ \("r\d\d", "', ' ("', s, flags=re.M)
d = [l for l in difflib.unified_diff(old.split("\n"), s.split("\n"), lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---")]
print(f"ids inserted: {n_ids} quiz, {n_cards} flashcards; other changed lines: {len(d)}")
print("\n".join(l[:150] for l in d))
