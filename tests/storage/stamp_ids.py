"""One-off: write each quiz item's current position id into content/m1s1.py as id="...".
Records where each mcq/multi/order call sits (via frame positions), runs the content, then inserts
only `id="<id>"` before each call's closing parenthesis. Fails if one call site makes several items."""
import sys, ast, json, inspect, pathlib, builtins
root = pathlib.Path(__file__).resolve().parent.parent.parent
src_path = root / "content/m1s1.py"
src = src_path.read_text()
tree = ast.parse(src)
calls = {}
for n in ast.walk(tree):
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("mcq", "multi", "order"):
        if any(k.arg == "id" for k in n.keywords): sys.exit("already has an id: line %d" % n.lineno)
        calls[(n.lineno, n.col_offset)] = n
sys.path.insert(0, str(root / "content"))
import importlib.util
spec = importlib.util.spec_from_file_location("m1s1", src_path)
mod = importlib.util.module_from_spec(spec)
# wrap the constructors as they are defined: patch after exec of defs is hard, so trace via a profile hook
seen = {}
def tracer(frame, event, arg):
    if event == "return" and frame.f_code.co_name in ("mcq", "multi", "order") and frame.f_code.co_filename == str(src_path):
        caller = frame.f_back
        pos = inspect.getframeinfo(caller).positions
        key = (pos.lineno, pos.col_offset)
        if key in seen: sys.exit("call site %s made more than one item" % (key,))
        seen[key] = arg
sys.setprofile(tracer)
spec.loader.exec_module(mod)
sys.setprofile(None)
assert set(seen) == set(calls), (set(seen) ^ set(calls))
b = src.encode()  # ast columns are UTF-8 byte offsets
lines = b.split(b"\n")
offs = [0]
for l in lines: offs.append(offs[-1] + len(l) + 1)
edits = []
for key, item in seen.items():
    n = calls[key]
    end = offs[n.end_lineno - 1] + n.end_col_offset - 1  # index of the closing ")"
    assert b[end:end+1] == b")"
    j = end - 1
    while b[j:j+1] in (b" ", b"\n"): j -= 1
    ins = ' id="%s"' % item["id"] if b[j:j+1] == b"," else ', id="%s"' % item["id"]
    edits.append((j + 1, ins))
for at, ins in sorted(edits, reverse=True): b = b[:at] + ins.encode() + b[at:]
src_path.write_bytes(b)
print("stamped", len(edits))
