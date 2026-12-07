"""1.3 growth-variable scenarios (from Sairam's 'Growth variable' notes). Code in 3 languages, compiled; step counts from running Python."""
import subprocess, tempfile, pathlib
GV_CODE = {
"count": {
"py": """def counting_sort(a):
    m = max(a)
    count = [0] * (m + 1)
    for x in a:                  # N steps
        count[x] += 1
    out = []
    for v in range(m + 1):       # M + 1 steps
        out += [v] * count[v]
    return out""",
"java": """static int[] countingSort(int[] a) {
    int m = Arrays.stream(a).max().getAsInt();
    int[] count = new int[m + 1];
    for (int x : a)                  // N steps
        count[x]++;
    int[] out = new int[a.length];
    int k = 0;
    for (int v = 0; v <= m; v++)     // M + 1 steps
        for (int c = 0; c < count[v]; c++)
            out[k++] = v;
    return out;
}""",
"cpp": """vector<int> countingSort(const vector<int>& a) {
    int m = *max_element(a.begin(), a.end());
    vector<int> count(m + 1, 0);
    for (int x : a)                  // N steps
        count[x]++;
    vector<int> out;
    for (int v = 0; v <= m; v++)     // M + 1 steps
        for (int c = 0; c < count[v]; c++)
            out.push_back(v);
    return out;
}"""},
"unique": {
"py": """seen = set(a)          # N steps to build
for x in seen:         # U steps
    print(x)""",
"java": """Set<Integer> seen = new HashSet<>();
for (int x : a)        // N steps to build
    seen.add(x);
for (int x : seen)     // U steps
    System.out.println(x);""",
"cpp": """unordered_set<int> seen(a.begin(), a.end());  // N steps
for (int x : seen)                             // U steps
    cout << x << "\\n";"""},
"coins": {
"py": """def ways(coins, amount):
    dp = [0] * (amount + 1)
    dp[0] = 1
    for c in coins:                      # C coins
        for s in range(c, amount + 1):   # up to A steps
            dp[s] += dp[s - c]
    return dp[amount]""",
"java": """static long ways(int[] coins, int amount) {
    long[] dp = new long[amount + 1];
    dp[0] = 1;
    for (int c : coins)                      // C coins
        for (int s = c; s <= amount; s++)    // up to A steps
            dp[s] += dp[s - c];
    return dp[amount];
}""",
"cpp": """long long ways(const vector<int>& coins, int amount) {
    vector<long long> dp(amount + 1, 0);
    dp[0] = 1;
    for (int c : coins)                      // C coins
        for (int s = c; s <= amount; s++)    // up to A steps
            dp[s] += dp[s - c];
    return dp[amount];
}"""},
"even": {
"py": """for x in a:
    if x % 2 == 0:
        for _ in range(len(a)):   # N extra steps per even
            step()
    else:
        step()""",
"java": """for (int x : a) {
    if (x % 2 == 0) {
        for (int i = 0; i < a.length; i++)   // N extra steps per even
            step();
    } else {
        step();
    }
}""",
"cpp": """for (int x : a) {
    if (x % 2 == 0) {
        for (int i = 0; i < (int)a.size(); i++)   // N extra steps per even
            step();
    } else {
        step();
    }
}"""},
"alpha": {
"py": """freq = [0] * 26
for ch in s:                       # N steps
    freq[ord(ch) - ord('a')] += 1
for f in freq:                     # always 26 steps
    print(f)""",
"java": """int[] freq = new int[26];
for (char ch : s.toCharArray())    // N steps
    freq[ch - 'a']++;
for (int f : freq)                 // always 26 steps
    System.out.println(f);""",
"cpp": """vector<int> freq(26, 0);
for (char ch : s)                  // N steps
    freq[ch - 'a']++;
for (int f : freq)                 // always 26 steps
    cout << f << "\\n";"""}}

# step counts by running Python versions with counters
def _count_sort(a):
    m = max(a); count = [0] * (m + 1); st = 0
    for x in a: count[x] += 1; st += 1
    walk = 0
    for v in range(m + 1): walk += 1
    return st, walk
def _unique(a): return len(a), len(set(a))
def _coins(coins, amount):
    st = 0
    for c in coins:
        for s in range(c, amount + 1): st += 1
    return st
def _even(a):
    st = 0
    for x in a:
        if x % 2 == 0: st += len(a)
        else: st += 1
    return st
def _alpha(n): return n, 26

def _p(label, parts):
    return {"label": label, "parts": parts, "total": sum(v for _, v in parts)}
_c1 = _count_sort([i % 11 for i in range(1000)]); _c2 = _count_sort([i % 11 for i in range(999)] + [10**6])
_u1 = (10**6, 3); _u2 = (10**6, 10**6)
assert _unique([1, 2, 2, 3, 3, 3]) == (6, 3)
_k1 = _coins([1, 2, 5], 100); _k2 = _coins([1, 2, 5], 10**6); _k3 = _coins(list(range(1, 31)), 100)
_e0 = _even([1] * 1000); _e10 = _even([2] * 10 + [1] * 990); _eall = _even([2] * 1000)
GV = [
 {"name": "Largest value", "code": GV_CODE["count"], "var": "M, the largest value", "big": "O(N + M)",
  "presets": [_p("N = 1,000, values up to 10", [["Count each value", _c1[0]], ["Walk 0 to M", _c1[1]]]),
              _p("N = 1,000, one value is 10⁶", [["Count each value", _c2[0]], ["Walk 0 to M", _c2[1]]])],
  "note": "Same N, but one big value makes the second loop 1,000 times longer. The size that grows is <b>M, the largest value</b>, not just the length. Counting sort is <b>O(N + M)</b>."},
 {"name": "Unique values", "code": GV_CODE["unique"], "var": "U, the number of distinct values", "big": "O(N) to build, O(U) to print",
  "presets": [_p("N = 10⁶, only 3 distinct", [["Build the set", _u1[0]], ["Print loop", _u1[1]]]),
              _p("N = 10⁶, all distinct", [["Build the set", _u2[0]], ["Print loop", _u2[1]]])],
  "note": "The print loop runs once per <b>distinct</b> value, U, however many copies there are. Building the set still costs N."},
 {"name": "Target amount", "code": GV_CODE["coins"], "var": "A, the amount (and C, the number of coins)", "big": "O(C × A)",
  "presets": [_p("3 coins, amount 100", [["Inner steps", _k1]]), _p("3 coins, amount 10⁶", [["Inner steps", _k2]]), _p("30 coins, amount 100", [["Inner steps", _k3]])],
  "note": "The coin list barely changes, but the amount drives the work. This counts the ways to make an amount from coins; you do not need to know how it works yet, only how to count its loops: <b>O(C × A)</b>."},
 {"name": "A condition", "code": GV_CODE["even"], "var": "E, the number of even values", "big": "O(E × N + N)",
  "presets": [_p("N = 1,000, no evens", [["Steps", _e0]]), _p("N = 1,000, 10 evens", [["Steps", _e10]]), _p("N = 1,000, all even", [["Steps", _eall]])],
  "note": "The same N gives very different work. Each even value costs N extra steps, so the cost is <b>O(E × N)</b>. In the worst case every value is even: O(N²)."},
 {"name": "Fixed alphabet", "code": GV_CODE["alpha"], "var": "N for the first loop; the second is fixed at 26", "big": "O(N)",
  "presets": [_p("string of 10 letters", [["Count letters", 10], ["Walk 26 slots", 26]]), _p("string of 10⁶ letters", [["Count letters", 10**6], ["Walk 26 slots", 26]])],
  "note": "The second loop always runs 26 times, however long the string is. 26 is a constant, so that loop is O(1) and the whole thing is <b>O(N)</b>."}]
assert _c1 == (1000, 11) and _c2 == (1000, 10**6 + 1)
assert _k1 == 100 + 99 + 96 and _k2 == 3 * 10**6 - 5 and _e10 == 10 * 1000 + 990 and _eall == 10**6

def verify_gv():
    d = pathlib.Path(tempfile.mkdtemp())
    j = "import java.util.*;\npublic class G {\n    static void step() {}\n" + GV_CODE["count"]["java"] + "\n" + GV_CODE["coins"]["java"] + """
    static void unique(int[] a) {\n""" + GV_CODE["unique"]["java"] + """\n    }
    static void even(int[] a) {\n""" + GV_CODE["even"]["java"] + """\n    }
    static void alpha(String s) {\n""" + GV_CODE["alpha"]["java"] + """\n    }
    public static void main(String[] x) {
        System.out.println(Arrays.toString(countingSort(new int[]{3, 1, 2, 1})));
        System.out.println(ways(new int[]{1, 2, 5}, 5));
    }\n}"""
    (d / "G.java").write_text(j.replace("static int[] countingSort", "static int[] countingSort").replace("\nstatic", "\nstatic"))
    r = subprocess.run(["javac", "G.java"], cwd=d, capture_output=True, text=True); assert r.returncode == 0, r.stderr
    r = subprocess.run(["java", "G"], cwd=d, capture_output=True, text=True); assert r.stdout.split("\n")[:2] == ["[1, 1, 2, 3]", "4"], r.stdout
    c = "#include <bits/stdc++.h>\nusing namespace std;\nvoid step() {}\n" + GV_CODE["count"]["cpp"] + "\n" + GV_CODE["coins"]["cpp"] + """
void unique_(const vector<int>& a) {\n""" + GV_CODE["unique"]["cpp"] + """\n}
void even(const vector<int>& a) {\n""" + GV_CODE["even"]["cpp"] + """\n}
void alpha(const string& s) {\n""" + GV_CODE["alpha"]["cpp"] + """\n}
int main() { for (int v : countingSort({3, 1, 2, 1})) cout << v << " "; cout << "\\n" << ways({1, 2, 5}, 5) << "\\n"; }"""
    (d / "g.cpp").write_text(c)
    r = subprocess.run(["g++", "-std=c++17", "g.cpp", "-o", "g"], cwd=d, capture_output=True, text=True); assert r.returncode == 0, r.stderr
    r = subprocess.run(["./g"], cwd=d, capture_output=True, text=True); assert r.stdout.split("\n")[:2] == ["1 1 2 3 ", "4"], r.stdout
    ns = {}; exec(GV_CODE["count"]["py"] + "\n" + GV_CODE["coins"]["py"], ns)
    assert ns["counting_sort"]([3, 1, 2, 1]) == [1, 1, 2, 3] and ns["ways"]([1, 2, 5], 5) == 4
    return True
if __name__ == "__main__": print(verify_gv())
