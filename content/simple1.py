"""Simple Topic 1 examples: growth variables (1.3) and a two-loops-but-O(n) walk (1.4). 3 languages, compiled and run."""
import subprocess, tempfile, pathlib
from growvar import GV_CODE
SC = {
"grid": {
"py": """for s in range(n):          # n students
    for t in range(m):      # m subjects
        total += marks[s][t]""",
"java": """for (int s = 0; s < n; s++)          // n students
    for (int t = 0; t < m; t++)      // m subjects
        total += marks[s][t];""",
"cpp": """for (int s = 0; s < n; s++)          // n students
    for (int t = 0; t < m; t++)      // m subjects
        total += marks[s][t];"""},
"stars": {
"py": """for x in a:
    for _ in range(x):      # x stars for value x
        print("*", end="")
    print()""",
"java": """for (int x : a) {
    for (int k = 0; k < x; k++)   // x stars for value x
        System.out.print("*");
    System.out.println();
}""",
"cpp": """for (int x : a) {
    for (int k = 0; k < x; k++)   // x stars for value x
        cout << "*";
    cout << "\\n";
}"""},
"runs": {
"py": """i = 0
while i < n:
    j = i
    while j < n and a[j] == a[i]:   # walk over one run
        j += 1
    i = j                           # jump past the run""",
"java": """int i = 0;
while (i < n) {
    int j = i;
    while (j < n && a[j] == a[i])   // walk over one run
        j++;
    i = j;                          // jump past the run
}""",
"cpp": """int i = 0;
while (i < n) {
    int j = i;
    while (j < n && a[j] == a[i])   // walk over one run
        j++;
    i = j;                          // jump past the run
}"""}}
def _P(label, parts, total=True): return {"label": label, "parts": parts, "total": sum(v for _, v in parts) if total else None}
def _stars(a): return sum(a), len(a)
def _even(a): return sum(len(a) if x % 2 == 0 else 1 for x in a)
s1 = _stars([3, 1, 4]); s2 = _stars([10**6, 5, 2]); s3 = _stars([2] * 1000)
GV_SIMPLE = [
 {"name": "Two inputs", "code": SC["grid"],
  "presets": [_P("n = 100 students, m = 5 subjects", [["Inner steps", 100 * 5]]), _P("n = 100, m = 1,000", [["Inner steps", 100 * 1000]]), _P("n = 10⁴, m = 5", [["Inner steps", 10**4 * 5]])],
  "note": "Two things can grow: students and subjects. The cost is <b>n × m</b>, and neither number alone tells you the answer. Write <b>O(n × m)</b>, not O(n²)."},
 {"name": "Values, not length", "code": SC["stars"],
  "presets": [_P("a = [3, 1, 4]", [["Stars", s1[0]], ["Line breaks", s1[1]]]), _P("a = [10⁶, 5, 2]", [["Stars", s2[0]], ["Line breaks", s2[1]]]), _P("1,000 numbers, each 2", [["Stars", s3[0]], ["Line breaks", s3[1]]])],
  "note": "Three numbers can cost a million steps. The inner loop runs <b>x</b> times, so the work depends on the <b>values</b>, not just how many there are: about N × M, where M is the largest value."},
 {"name": "A condition", "code": GV_CODE["even"],
  "presets": [_P("N = 1,000, no evens", [["Steps", _even([1] * 1000)]]), _P("N = 1,000, 10 evens", [["Steps", _even([2] * 10 + [1] * 990)]]), _P("N = 1,000, all even", [["Steps", _even([2] * 1000)]])],
  "note": "The same N gives very different work. Each even value costs N extra steps, so the cost is <b>O(E × N)</b>, where E is the number of evens. In the worst case every value is even: O(N²)."},
 {"name": "Fixed size", "code": GV_CODE["alpha"],
  "presets": [_P("string of 10 letters", [["Count letters", 10], ["Walk 26 slots", 26]]), _P("string of 10⁶ letters", [["Count letters", 10**6], ["Walk 26 slots", 26]])],
  "note": "The second loop always runs 26 times, however long the string is. 26 does not grow, so that loop is O(1) and the whole thing is <b>O(N)</b>."}]
assert s2 == (10**6 + 7, 3) and _even([2] * 10 + [1] * 990) == 10990

def _runs_steps(a):
    n = len(a); i = 0; moves = 0; jumps = 0
    out = [{"t": "Count the runs of equal neighbours. j walks over one run; then i jumps to where j stopped. Neither goes back.", "a": a[:], "p": {0: "i j"}, "cls": {}}]
    while i < n:
        j = i
        while j < n and a[j] == a[i]: j += 1; moves += 1
        jumps += 1
        t = f"Run of {a[i]}: j walks {j - i} place{'s' if j - i != 1 else ''}, then i jumps to {'the end' if j == n else 'index ' + str(j)}."
        t += f" <b>{jumps} runs, and j moved {moves} times in total</b>, once per element. A loop inside a loop, but O(n)." if j == n else f" j moves so far: <b>{moves}</b>."
        p = {} if j == n else {j: "i j"}
        out.append({"t": t, "a": a[:], "p": p, "cls": {x: "hi" for x in range(i, j)}})
        i = j
    assert moves == n
    return out
RUNS = [{"name": "Skip runs", "steps": _runs_steps([3, 3, 1, 1, 1, 2, 2])}]

def verify_simple():
    d = pathlib.Path(tempfile.mkdtemp())
    j = """import java.util.*;
public class S {
    static int grid(int n, int m, int[][] marks) { int total = 0;
""" + SC["grid"]["java"] + """
        return total; }
    static void stars(int[] a) {
""" + SC["stars"]["java"] + """
    }
    static int runs(int[] a, int n) { int c = 0;
""" + SC["runs"]["java"].replace("i = j;", "i = j; c++;") + """
        return c; }
    public static void main(String[] x) {
        System.out.println(grid(2, 3, new int[][]{{1, 2, 3}, {4, 5, 6}}));
        stars(new int[]{3, 1});
        System.out.println(runs(new int[]{3, 3, 3, 1, 1, 2, 2, 2, 2}, 9));
    }
}"""
    (d / "S.java").write_text(j)
    r = subprocess.run(["javac", "S.java"], cwd=d, capture_output=True, text=True); assert r.returncode == 0, r.stderr
    r = subprocess.run(["java", "S"], cwd=d, capture_output=True, text=True); assert r.stdout.split("\n")[:4] == ["21", "***", "*", "3"], r.stdout
    c = """#include <bits/stdc++.h>
using namespace std;
int grid(int n, int m, vector<vector<int>> marks) { int total = 0;
""" + SC["grid"]["cpp"] + """
    return total; }
void stars(vector<int> a) {
""" + SC["stars"]["cpp"] + """
}
int runs(vector<int> a, int n) { int c = 0;
""" + SC["runs"]["cpp"].replace("i = j;", "i = j; c++;") + """
    return c; }
int main() { cout << grid(2, 3, {{1, 2, 3}, {4, 5, 6}}) << "\\n"; stars({3, 1}); cout << runs({3, 3, 3, 1, 1, 2, 2, 2, 2}, 9) << "\\n"; }"""
    (d / "s.cpp").write_text(c)
    r = subprocess.run(["g++", "-std=c++17", "s.cpp", "-o", "s"], cwd=d, capture_output=True, text=True); assert r.returncode == 0, r.stderr
    r = subprocess.run(["./s"], cwd=d, capture_output=True, text=True); assert r.stdout.split("\n")[:4] == ["21", "***", "*", "3"], r.stdout
    ns = {"n": 2, "m": 3, "marks": [[1, 2, 3], [4, 5, 6]], "total": 0}; exec(SC["grid"]["py"], ns); assert ns["total"] == 21
    a = [3, 3, 3, 1, 1, 2, 2, 2, 2]; ns = {"a": a, "n": len(a)}; exec(SC["runs"]["py"], ns); assert ns["i"] == 9
    return True
if __name__ == "__main__": print(verify_simple())
