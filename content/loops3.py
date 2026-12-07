"""Loop programs described once, printed in Python, Java and C++, and checked by running all three."""
import subprocess, tempfile, pathlib
def F(v, b, *kids): return ("for", v, b, kids)
def W(v, *kids): return ("whalf", v, kids)
def S(v, val): return ("set", v, val)
def H(v): return ("half", v)
STEP = ("step",)
def emit(nodes):
    """Returns py lines and c-style lines, each as [text, logical index into py lines or None]."""
    py, cs = [], []
    def go(ns, d):
        for nd in ns:
            ind = "    " * d; li = len(py)
            if nd[0] == "for":
                py.append([f"{ind}for {nd[1]} in range({nd[2]}):", li]); cs.append([f"{ind}for (int {nd[1]} = 0; {nd[1]} < {nd[2]}; {nd[1]}++) {{", li])
                go(nd[3], d + 1); cs.append([f"{ind}}}", None])
            elif nd[0] == "whalf":
                py.append([f"{ind}while {nd[1]} > 1:", li]); cs.append([f"{ind}while ({nd[1]} > 1) {{", li])
                go(nd[2], d + 1); cs.append([f"{ind}}}", None])
            elif nd[0] == "set": py.append([f"{ind}{nd[1]} = {nd[2]}", li]); cs.append([f"{ind}int {nd[1]} = {nd[2]};", li])
            elif nd[0] == "half": py.append([f"{ind}{nd[1]} //= 2", li]); cs.append([f"{ind}{nd[1]} /= 2;", li])
            else: py.append([f"{ind}step()", li]); cs.append([f"{ind}step();", li])
    go(nodes, 0)
    return py, cs
def src(nodes):
    py, cs = emit(nodes)
    return {"py": [x for x in py], "java": [list(x) for x in cs], "cpp": [list(x) for x in cs]}
def text(nodes, lang):
    return "\n".join(t for t, _ in src(nodes)[lang])

def check_counts(progs, ns):
    """progs: list of node lists. Runs Java and C++ versions and returns their step counts per n."""
    d = pathlib.Path(tempfile.mkdtemp())
    jm = "\n".join(f"    static long p{i}(int n) {{ c = 0;\n" + "\n".join("        " + t for t, _ in src(p)["java"]) + "\n        return c; }" for i, p in enumerate(progs))
    (d / "L.java").write_text("public class L {\n    static long c;\n    static void step() { c++; }\n" + jm + "\n    public static void main(String[] x) {\n" +
        "\n".join(f"        System.out.println(p{i}({n}));" for i in range(len(progs)) for n in ns) + "\n    }\n}")
    r = subprocess.run(["javac", "L.java"], cwd=d, capture_output=True, text=True); assert r.returncode == 0, r.stderr
    jo = subprocess.run(["java", "L"], cwd=d, capture_output=True, text=True).stdout.split()
    cm = "\n".join(f"long p{i}(int n) {{ c = 0;\n" + "\n".join("    " + t for t, _ in src(p)["cpp"]) + "\n    return c; }" for i, p in enumerate(progs))
    (d / "l.cpp").write_text("#include <cstdio>\nlong c;\nvoid step() { c++; }\n" + cm + "\nint main() {\n" + "\n".join(f"    printf(\"%ld\\n\", p{i}({n}));" for i in range(len(progs)) for n in ns) + "\n}")
    r = subprocess.run(["g++", "-O0", "l.cpp", "-o", "l"], cwd=d, capture_output=True, text=True); assert r.returncode == 0, r.stderr
    co = subprocess.run(["./l"], cwd=d, capture_output=True, text=True).stdout.split()
    k = 0; out = []
    for i in range(len(progs)):
        row = {}
        for n in ns: row[n] = (int(jo[k]), int(co[k])); k += 1
        out.append(row)
    return out
