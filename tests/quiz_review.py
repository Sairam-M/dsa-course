"""Quiz correctness review helper (see 'Quiz review' in guide/AUTHORING_GUIDE.md).

Writes two files for a blind review of the quiz items:
  quiz_blind.txt  every question with its code (Python) and options in A to Z order, no key
  quiz_keys.txt   the marked answer and the explanation for each question

Solve every item in quiz_blind.txt first, without opening quiz_keys.txt, then compare.

Usage: python3 tests/quiz_review.py [part ids...] [--out DIR]
  python3 tests/quiz_review.py 6.1 6.q      only these parts
  python3 tests/quiz_review.py              every part
"""
import sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "content"))
import m1s1

args = sys.argv[1:]
out = pathlib.Path("/tmp/quiz_review")
if "--out" in args:
    i = args.index("--out"); out = pathlib.Path(args[i + 1]); del args[i:i + 2]
want = set(args)
out.mkdir(parents=True, exist_ok=True)
qs, keys, n = [], [], 0
for p in m1s1.PARTS:
    blocks = p["blocks"] if not p.get("steps") else [b for s in p["steps"] for b in s["blocks"]]
    for b in blocks:
        if b["k"] != "quiz":
            continue
        for it in b["items"]:
            n += 1
            if want and p["id"] not in want:
                continue
            lines = [f"#{n} [{p['id']}] {it['k']}: {it['q']}"]
            if it.get("code"):
                for lang in ("py", "java", "cpp"):
                    lines.append(f"  code ({lang}):\n" + "\n".join("    " + l for l in it["code"][lang].split("\n")))
            if it["k"] == "order":
                lines.append("  items (A to Z, put in order): " + " | ".join(sorted(it["items"])))
            else:
                lines.append("  options: " + " || ".join(sorted(it["o"])))
            qs.append("\n".join(lines))
            keys.append(f"#{n} [{p['id']}]: {it['a']}\n  why: {it.get('why')}")
(out / "quiz_blind.txt").write_text("\n\n".join(qs) + "\n")
(out / "quiz_keys.txt").write_text("\n".join(keys) + "\n")
print(f"{len(qs)} items written to {out}/quiz_blind.txt (keys in quiz_keys.txt)")
