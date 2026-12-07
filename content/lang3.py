"""Java and C++ versions of every Python quiz snippet. The build compiles each one."""
import subprocess, tempfile, pathlib, textwrap
# python snippet -> (kind, java, cpp). kind: "body" (statements) or "fn" (a whole function)
TR = {
"for i in range(n):\n    for j in range(n):\n        total += 1": ("body",
 "for (int i = 0; i < n; i++)\n    for (int j = 0; j < n; j++)\n        total++;",
 "for (int i = 0; i < n; i++)\n    for (int j = 0; j < n; j++)\n        total++;"),
"for i in range(n):\n    total += i\nfor j in range(n):\n    total += j": ("body",
 "for (int i = 0; i < n; i++)\n    total += i;\nfor (int j = 0; j < n; j++)\n    total += j;",
 "for (int i = 0; i < n; i++)\n    total += i;\nfor (int j = 0; j < n; j++)\n    total += j;"),
"while n > 1:\n    n //= 2": ("body", "while (n > 1)\n    n /= 2;", "while (n > 1)\n    n /= 2;"),
"for i in range(n):\n    for j in range(i):\n        total += 1": ("body",
 "for (int i = 0; i < n; i++)\n    for (int j = 0; j < i; j++)\n        total++;",
 "for (int i = 0; i < n; i++)\n    for (int j = 0; j < i; j++)\n        total++;"),
"for w in words:\n    for ch in w:\n        print(ch)": ("body",
 "for (String w : words)\n    for (char ch : w.toCharArray())\n        System.out.println(ch);",
 "for (const string& w : words)\n    for (char ch : w)\n        cout << ch << \"\\n\";"),
"j = 0\nfor i in range(n):\n    while j < n and a[j] < a[i] + k:\n        j += 1": ("body",
 "int j = 0;\nfor (int i = 0; i < n; i++)\n    while (j < n && a[j] < a[i] + k)\n        j++;",
 "int j = 0;\nfor (int i = 0; i < n; i++)\n    while (j < n && a[j] < a[i] + k)\n        j++;"),
"for x in data:\n    out.insert(0, x)": ("body",
 "for (int x : data)\n    out.add(0, x);   // out is an ArrayList",
 "for (int x : data)\n    out.insert(out.begin(), x);   // out is a vector"),
"def foo(n):\n    i = j = 0\n    while i < n:\n        print(i, j)\n        if j < i:\n            j += 1\n        else:\n            i += 1\n            j = 0": ("fn",
 "static void foo(int n) {\n    int i = 0, j = 0;\n    while (i < n) {\n        System.out.println(i + \" \" + j);\n        if (j < i) {\n            j++;\n        } else {\n            i++;\n            j = 0;\n        }\n    }\n}",
 "void foo(int n) {\n    int i = 0, j = 0;\n    while (i < n) {\n        cout << i << \" \" << j << \"\\n\";\n        if (j < i) {\n            j++;\n        } else {\n            i++;\n            j = 0;\n        }\n    }\n}"),
"for row in grid:\n    for cell in row:\n        total += cell": ("body",
 "for (int[] row : grid)\n    for (int cell : row)\n        total += cell;",
 "for (auto& row : grid)\n    for (int cell : row)\n        total += cell;"),
"for x in a:\n    if x < 0:\n        for y in a:\n            total += 1": ("body",
 "for (int x : a)\n    if (x < 0)\n        for (int y : a)\n            total++;",
 "for (int x : a)\n    if (x < 0)\n        for (int y : a)\n            total++;"),
"for d in range(10):\n    for x in a:\n        total += x": ("body",
 "for (int d = 0; d < 10; d++)\n    for (int x : a)\n        total += x;",
 "for (int d = 0; d < 10; d++)\n    for (int x : a)\n        total += x;"),
"while nums:\n    nums.remove(nums[0])": ("body",
 "while (!nums.isEmpty())\n    nums.remove(0);   // nums is an ArrayList",
 "while (!nums.empty())\n    nums.erase(nums.begin());"),
"for x in a:\n    if x in b:\n        print(x)": ("body",
 "for (int x : a)\n    if (b.contains(x))   // b is an ArrayList\n        System.out.println(x);",
 "for (int x : a)\n    if (find(b.begin(), b.end(), x) != b.end())\n        cout << x << \"\\n\";"),
"def rev(a):\n    i, j = 0, len(a) - 1\n    while i < j:\n        a[i], a[j] = a[j], a[i]\n        i += 1; j -= 1": ("fn",
 "static void rev(int[] a) {\n    int i = 0, j = a.length - 1;\n    while (i < j) {\n        int t = a[i]; a[i] = a[j]; a[j] = t;\n        i++; j--;\n    }\n}",
 "void rev(vector<int>& a) {\n    int i = 0, j = (int)a.size() - 1;\n    while (i < j) {\n        swap(a[i], a[j]);\n        i++; j--;\n    }\n}"),
"def rev(a):\n    return a[::-1]": ("fn",
 "static int[] rev(int[] a) {\n    int n = a.length;\n    int[] b = new int[n];\n    for (int i = 0; i < n; i++)\n        b[i] = a[n - 1 - i];\n    return b;\n}",
 "vector<int> rev(const vector<int>& a) {\n    return vector<int>(a.rbegin(), a.rend());\n}"),
"pairs = [(x, y) for x in a for y in a]": ("body",
 "List<int[]> pairs = new ArrayList<>();\nfor (int x : a)\n    for (int y : a)\n        pairs.add(new int[]{x, y});",
 "vector<pair<int, int>> pairs;\nfor (int x : a)\n    for (int y : a)\n        pairs.push_back({x, y});"),
"def count_down(n):\n    if n == 0:\n        return\n    count_down(n - 1)": ("fn",
 "static void countDown(int n) {\n    if (n == 0)\n        return;\n    countDown(n - 1);\n}",
 "void countDown(int n) {\n    if (n == 0)\n        return;\n    countDown(n - 1);\n}"),
"def rest(a):\n    return sum(a[1:])": ("fn",
 "static int rest(int[] a) {\n    int[] b = Arrays.copyOfRange(a, 1, a.length);\n    int s = 0;\n    for (int x : b) s += x;\n    return s;\n}",
 "int rest(const vector<int>& a) {\n    vector<int> b(a.begin() + 1, a.end());\n    return accumulate(b.begin(), b.end(), 0);\n}"),
"for i in range(n):\n    k = n\n    while k > 1:\n        k //= 2": ("body",
 "for (int i = 0; i < n; i++) {\n    int k = n;\n    while (k > 1)\n        k /= 2;\n}",
 "for (int i = 0; i < n; i++) {\n    int k = n;\n    while (k > 1)\n        k /= 2;\n}"),
"i = j = 0\nwhile i < n:\n    print(i, j)\n    if j < i: j += 1\n    else: i += 1; j = 0": ("body",
 "int i = 0, j = 0;\nwhile (i < n) {\n    System.out.println(i + \" \" + j);\n    if (j < i) j++;\n    else { i++; j = 0; }\n}",
 "int i = 0, j = 0;\nwhile (i < n) {\n    cout << i << \" \" << j << \"\\n\";\n    if (j < i) j++;\n    else { i++; j = 0; }\n}"),
"for i in range(2):\n    j = len(a) - 1 - i\n    a[i], a[j] = a[j], a[i]": ("body",
 "for (int i = 0; i < 2; i++) {\n    int j = a.length - 1 - i;\n    int t = a[i]; a[i] = a[j]; a[j] = t;\n}",
 "for (int i = 0; i < 2; i++) {\n    int j = a.size() - 1 - i;\n    swap(a[i], a[j]);\n}"),
"for i in range(len(a)):\n    j = len(a) - 1 - i\n    a[i], a[j] = a[j], a[i]": ("body",
 "for (int i = 0; i < a.length; i++) {\n    int j = a.length - 1 - i;\n    int t = a[i]; a[i] = a[j]; a[j] = t;\n}",
 "for (int i = 0; i < (int)a.size(); i++) {\n    int j = a.size() - 1 - i;\n    swap(a[i], a[j]);\n}"),
"a[l] = a[r]\na[r] = a[l]": ("body", "a[l] = a[r];\na[r] = a[l];", "a[l] = a[r];\na[r] = a[l];"),
"reverse(a, 0, 1)\nreverse(a, 2, 5)\nreverse(a, 0, 5)": ("body",
 "reverse(a, 0, 1);\nreverse(a, 2, 5);\nreverse(a, 0, 5);", "reverse(a, 0, 1);\nreverse(a, 2, 5);\nreverse(a, 0, 5);"),
"sorted(a, key=lambda x: -x)": ("body",
 "Integer[] b = {4, 1, 3, 2};\nArrays.sort(b, Comparator.comparingInt(x -> -x));",
 "vector<int> b = {4, 1, 3, 2};\nsort(b.begin(), b.end(), [](int x, int y) { return -x < -y; });"),
"j = 0\nfor i in range(n):\n    while j < n and a[j] < a[i]:\n        j += 1": ("body",
 "int j = 0;\nfor (int i = 0; i < n; i++)\n    while (j < n && a[j] < a[i])\n        j++;",
 "int j = 0;\nfor (int i = 0; i < n; i++)\n    while (j < n && a[j] < a[i])\n        j++;"),
}
def code3(py):
    if isinstance(py, dict): return py
    assert py in TR, "No Java/C++ version for snippet:\n" + py
    _, j, c = TR[py]
    return {"py": py, "java": j, "cpp": c}

JPRE = """import java.util.*;
public class Q%d {
    static void reverse(int[] a, int l, int r) {}
    %s
    static void body(%s) {
        int total = 0;
        %s
    }
    public static void main(String[] x) {}
}"""
CPRE = """#include <bits/stdc++.h>
using namespace std;
void reverse(vector<int>& a, int l, int r) {}
%s
void body(%s) {
    int total = 0;
    %s
}
int main() {}
"""
import re as _re
JP = [("int", "n"), ("int", "k"), ("int", "l"), ("int", "r"), ("int[]", "a"), ("int[]", "data"), ("List<Integer>", "out"), ("List<Integer>", "b"), ("String[]", "words"), ("List<Integer>", "nums"), ("int[][]", "grid")]
CP = [("int", "n"), ("int", "k"), ("int", "l"), ("int", "r"), ("vector<int>", "a"), ("vector<int>", "data"), ("vector<int>", "out"), ("vector<int>", "b"), ("vector<string>", "words"), ("vector<int>", "nums"), ("vector<vector<int>>", "grid")]
def _params(P, code):
    return ", ".join(f"{t} {v}" for t, v in P if not _re.search(r"\b(int|Integer\[\]|vector<int>|List<int\[\]>|string) " + v + r"\b", code) and not _re.search(r"[,(]\s*" + v + r"\s*=", code))
def verify_lang3():
    d = pathlib.Path(tempfile.mkdtemp())
    for i, (py, (kind, j, c)) in enumerate(TR.items()):
        jf = j if kind == "fn" else ""; jb = j if kind == "body" else ""
        cf = c if kind == "fn" else ""; cb = c if kind == "body" else ""
        (d / f"Q{i}.java").write_text(JPRE % (i, textwrap.indent(jf, "    "), _params(JP, jb), textwrap.indent(jb, "        ")))
        r = subprocess.run(["javac", f"Q{i}.java"], cwd=d, capture_output=True, text=True)
        assert r.returncode == 0, f"Java snippet {i} does not compile:\n{j}\n{r.stderr}"
        (d / f"q{i}.cpp").write_text(CPRE % (cf, _params(CP, cb), cb))
        r = subprocess.run(["g++", "-std=c++17", "-fsyntax-only", f"q{i}.cpp"], cwd=d, capture_output=True, text=True)
        assert r.returncode == 0, f"C++ snippet {i} does not compile:\n{c}\n{r.stderr}"
    return True
if __name__ == "__main__": print(verify_lang3())
