"""Compile and run the Java / C++ / Python snippets shown to learners."""
import subprocess, tempfile, pathlib, textwrap
CODE = {}
CODE["two_sum"] = {
"py": """def two_sum_sorted(a, target):
    l, r = 0, len(a) - 1
    while l < r:
        s = a[l] + a[r]
        if s == target:
            return a[l], a[r]
        if s < target:
            l += 1          # left number is too small for anyone
        else:
            r -= 1          # right number is too big for anyone
    return None""",
"java": """static int[] twoSumSorted(int[] a, int target) {
    int l = 0, r = a.length - 1;
    while (l < r) {
        int s = a[l] + a[r];
        if (s == target) return new int[]{a[l], a[r]};
        if (s < target) l++;     // left number is too small for anyone
        else r--;                // right number is too big for anyone
    }
    return null;
}""",
"cpp": """pair<int, int> twoSumSorted(const vector<int>& a, int target) {
    int l = 0, r = (int)a.size() - 1;
    while (l < r) {
        int s = a[l] + a[r];
        if (s == target) return {a[l], a[r]};
        if (s < target) l++;     // left number is too small for anyone
        else r--;                // right number is too big for anyone
    }
    return {-1, -1};             // not found
}"""}
CODE["shift"] = {
"py": """def insert_at(a, i, x):
    a.append(None)                # make room: one empty box at the end
    for k in range(len(a) - 1, i, -1):
        a[k] = a[k - 1]           # shift right, starting from the last element
    a[i] = x

def delete_at(a, i):
    for k in range(i, len(a) - 1):
        a[k] = a[k + 1]           # shift left, starting from the first element after the gap
    a.pop()                       # the last box is now free""",
"java": """// a has spare room; n is how many elements are in use
static int insertAt(int[] a, int n, int i, int x) {
    for (int k = n; k > i; k--) {
        a[k] = a[k - 1];          // shift right, starting from the last element
    }
    a[i] = x;
    return n + 1;                 // new number of elements
}

static int deleteAt(int[] a, int n, int i) {
    for (int k = i; k < n - 1; k++) {
        a[k] = a[k + 1];          // shift left, starting from the first element after the gap
    }
    return n - 1;
}""",
"cpp": """void insertAt(vector<int>& a, int i, int x) {
    a.push_back(0);               // make room: one empty box at the end
    for (int k = (int)a.size() - 1; k > i; k--) {
        a[k] = a[k - 1];          // shift right, starting from the last element
    }
    a[i] = x;
}

void deleteAt(vector<int>& a, int i) {
    for (int k = i; k + 1 < (int)a.size(); k++) {
        a[k] = a[k + 1];          // shift left, starting from the first element after the gap
    }
    a.pop_back();                 // the last box is now free
}"""}
CODE["reverse"] = {
"py": """def reverse(a, l, r):
    while l < r:                  # stop when the ends meet or cross
        a[l], a[r] = a[r], a[l]   # swap the two ends
        l += 1
        r -= 1

# whole array: reverse(a, 0, len(a) - 1)""",
"java": """static void reverse(int[] a, int l, int r) {
    while (l < r) {               // stop when the ends meet or cross
        int temp = a[l];          // save the left value
        a[l] = a[r];
        a[r] = temp;
        l++;
        r--;
    }
}

// whole array: reverse(a, 0, a.length - 1);""",
"cpp": """void reverse(vector<int>& a, int l, int r) {
    while (l < r) {               // stop when the ends meet or cross
        int temp = a[l];          // save the left value
        a[l] = a[r];
        a[r] = temp;
        l++;
        r--;
    }
}

// whole array: reverse(a, 0, (int)a.size() - 1);"""}
CODE["rotate"] = {
"py": """def reverse(a, l, r):
    while l < r:
        a[l], a[r] = a[r], a[l]
        l += 1
        r -= 1

def rotate_left(a, k):
    n = len(a)
    if n == 0:
        return
    k %= n                        # left by n is no change
    reverse(a, 0, k - 1)          # first k
    reverse(a, k, n - 1)          # the rest
    reverse(a, 0, n - 1)          # whole array

def rotate_right(a, k):
    n = len(a)
    if n == 0:
        return
    k %= n
    reverse(a, 0, n - 1)          # whole array first
    reverse(a, 0, k - 1)
    reverse(a, k, n - 1)""",
"java": """static void reverse(int[] a, int l, int r) {
    while (l < r) {
        int temp = a[l];
        a[l] = a[r];
        a[r] = temp;
        l++;
        r--;
    }
}

static void rotateLeft(int[] a, int k) {
    int n = a.length;
    if (n == 0) return;
    k %= n;                       // left by n is no change
    reverse(a, 0, k - 1);         // first k
    reverse(a, k, n - 1);         // the rest
    reverse(a, 0, n - 1);         // whole array
}

static void rotateRight(int[] a, int k) {
    int n = a.length;
    if (n == 0) return;
    k %= n;
    reverse(a, 0, n - 1);         // whole array first
    reverse(a, 0, k - 1);
    reverse(a, k, n - 1);
}""",
"cpp": """void reverse(vector<int>& a, int l, int r) {
    while (l < r) {
        int temp = a[l];
        a[l] = a[r];
        a[r] = temp;
        l++;
        r--;
    }
}

void rotateLeft(vector<int>& a, int k) {
    int n = a.size();
    if (n == 0) return;
    k %= n;                       // left by n is no change
    reverse(a, 0, k - 1);         // first k
    reverse(a, k, n - 1);         // the rest
    reverse(a, 0, n - 1);         // whole array
}

void rotateRight(vector<int>& a, int k) {
    int n = a.size();
    if (n == 0) return;
    k %= n;
    reverse(a, 0, n - 1);         // whole array first
    reverse(a, 0, k - 1);
    reverse(a, k, n - 1);
}"""}
CODE["choc"] = {
"py": """def min_gap(a, m):
    a.sort()                         # similar sizes become neighbours
    best = float("inf")
    for i in range(len(a) - m + 1):  # n - m + 1 windows
        gap = a[i + m - 1] - a[i]    # last minus first of the window
        best = min(best, gap)
    return best""",
"java": """static int minGap(int[] a, int m) {
    Arrays.sort(a);                      // similar sizes become neighbours
    int best = Integer.MAX_VALUE;
    for (int i = 0; i <= a.length - m; i++) {   // n - m + 1 windows
        int gap = a[i + m - 1] - a[i];   // last minus first of the window
        best = Math.min(best, gap);
    }
    return best;
}""",
"cpp": """int minGap(vector<int>& a, int m) {
    sort(a.begin(), a.end());            // similar sizes become neighbours
    int best = INT_MAX;
    for (int i = 0; i + m <= (int)a.size(); i++) {   // n - m + 1 windows
        int gap = a[i + m - 1] - a[i];   // last minus first of the window
        best = min(best, gap);
    }
    return best;
}"""}
CODE["kth"] = {
"py": """def kth_left(removed, k):
    removed.sort()
    ans = k                # the answer if nothing were removed
    for x in removed:
        if x > ans:
            break          # every later x is bigger still
        ans += 1           # x was at or below ans: move past it
    return ans""",
"java": """static int kthLeft(int[] removed, int k) {
    Arrays.sort(removed);
    int ans = k;           // the answer if nothing were removed
    for (int x : removed) {
        if (x > ans) break;    // every later x is bigger still
        ans++;             // x was at or below ans: move past it
    }
    return ans;
}""",
"cpp": """int kthLeft(vector<int>& removed, int k) {
    sort(removed.begin(), removed.end());
    int ans = k;           // the answer if nothing were removed
    for (int x : removed) {
        if (x > ans) break;    // every later x is bigger still
        ans++;             // x was at or below ans: move past it
    }
    return ans;
}"""}
CODE["kth_bug"] = {
"py": """def kth_left(removed, k):
    removed.sort()
    ans = k
    for x in removed:
        if x >= ans:
            break
        ans += 1
    return ans""",
"java": """static int kthLeft(int[] removed, int k) {
    Arrays.sort(removed);
    int ans = k;
    for (int x : removed) {
        if (x >= ans) break;
        ans++;
    }
    return ans;
}""",
"cpp": """int kthLeft(vector<int>& removed, int k) {
    sort(removed.begin(), removed.end());
    int ans = k;
    for (int x : removed) {
        if (x >= ans) break;
        ans++;
    }
    return ans;
}"""}
CODE["sortcalls"] = {
"py": "a = [5, 2, 9, 1]\nb = sorted(a)\na.sort()",
"java": "int[] a = {5, 2, 9, 1};\nint[] b = a.clone(); Arrays.sort(b);\nArrays.sort(a);",
"cpp": "vector<int> a{5, 2, 9, 1};\nvector<int> b = a; sort(b.begin(), b.end());\nsort(a.begin(), a.end());"}
CODE["words"] = {
"py": """words.sort(key=lambda w: (len(w), w))
# key: the pair (length, word). Pairs compare
# by length first, then by the word on a tie.""",
"java": """Arrays.sort(words, (x, y) -> {
    if (x.length() != y.length())
        return Integer.compare(x.length(), y.length());
    return x.compareTo(y);   // same length: A to Z
});
// negative: x first; positive: y first; 0: tie""",
"cpp": """sort(words.begin(), words.end(),
     [](const string& x, const string& y) {
    if (x.size() != y.size())
        return x.size() < y.size();
    return x < y;            // same length: A to Z
});
// true only when x must go before y"""}
CODE["relsort"] = {
"py": """def sort_by_order(a, order):
    pos = {v: i for i, v in enumerate(order)}   # value -> place in order
    last = len(order)                           # unlisted go after all
    a.sort(key=lambda x: (pos.get(x, last), x))""",
"java": """static void sortByOrder(Integer[] a, int[] order) {
    Map<Integer, Integer> pos = new HashMap<>();   // value -> place in order
    for (int i = 0; i < order.length; i++) pos.put(order[i], i);
    int last = order.length;                       // unlisted go after all
    Arrays.sort(a, (x, y) -> {
        int px = pos.getOrDefault(x, last), py = pos.getOrDefault(y, last);
        if (px != py) return Integer.compare(px, py);
        return Integer.compare(x, y);              // both unlisted: small first
    });
}""",
"cpp": """void sortByOrder(vector<int>& a, const vector<int>& order) {
    unordered_map<int, int> pos;                   // value -> place in order
    for (int i = 0; i < (int)order.size(); i++) pos[order[i]] = i;
    int last = order.size();                       // unlisted go after all
    auto p = [&](int x) { return pos.count(x) ? pos[x] : last; };
    sort(a.begin(), a.end(), [&](int x, int y) {
        if (p(x) != p(y)) return p(x) < p(y);
        return x < y;                              // both unlisted: small first
    });
}"""}
def run(cmd, **k): return subprocess.run(cmd, capture_output=True, text=True, **k)
def verify():
    d = pathlib.Path(tempfile.mkdtemp(prefix="codechk_"))
    c = CODE["two_sum"]
    ns = {}; exec("from typing import *\n" + c["py"], ns)
    assert ns["two_sum_sorted"]([1,2,4,5,7,9], 12) == (5, 7) and ns["two_sum_sorted"]([1,2,4,9,5,7], 12) is None
    (d/"Main.java").write_text("import java.util.*;\npublic class Main {\n" + textwrap.indent(c["java"], "    ") + """
    public static void main(String[] x) {
        System.out.println(Arrays.toString(twoSumSorted(new int[]{1,2,4,5,7,9}, 12)));
        System.out.println(twoSumSorted(new int[]{1,2,4,9,5,7}, 12));
    }
}""")
    r = run(["javac", "Main.java"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["java", "Main"], cwd=d); assert r.stdout.split("\n")[:2] == ["[5, 7]", "null"], r.stdout
    (d/"m.cpp").write_text("#include <bits/stdc++.h>\nusing namespace std;\n" + c["cpp"] + """
int main(){ auto p = twoSumSorted({1,2,4,5,7,9}, 12); auto q = twoSumSorted({1,2,4,9,5,7}, 12);
  cout << p.first << " " << p.second << "\\n" << q.first << " " << q.second << "\\n"; }""")
    r = run(["g++", "-std=c++17", "m.cpp", "-o", "m"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["./m"], cwd=d); assert r.stdout.split("\n")[:2] == ["5 7", "-1 -1"], r.stdout
    c = CODE["shift"]
    ns = {}; exec(c["py"], ns); a = [10,20,30,40,50,60]; ns["insert_at"](a, 3, 35); assert a == [10,20,30,35,40,50,60]; ns["delete_at"](a, 1); assert a == [10,30,35,40,50,60]
    (d/"S.java").write_text("import java.util.*;\npublic class S {\n" + textwrap.indent(c["java"], "    ") + """
    public static void main(String[] x) {
        int[] a = new int[8]; int n = 6; for (int i = 0; i < 6; i++) a[i] = 10 * (i + 1);
        n = insertAt(a, n, 3, 35); System.out.println(Arrays.toString(Arrays.copyOf(a, n)));
        n = deleteAt(a, n, 1); System.out.println(Arrays.toString(Arrays.copyOf(a, n)));
    }
}""")
    r = run(["javac", "S.java"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["java", "S"], cwd=d); assert r.stdout.split("\n")[:2] == ["[10, 20, 30, 35, 40, 50, 60]", "[10, 30, 35, 40, 50, 60]"], r.stdout
    (d/"s.cpp").write_text("#include <bits/stdc++.h>\nusing namespace std;\n" + c["cpp"] + """
int main(){ vector<int> a{10,20,30,40,50,60}; insertAt(a,3,35); for(int v: a) cout<<v<<" "; cout<<"\\n"; deleteAt(a,1); for(int v: a) cout<<v<<" "; cout<<"\\n"; }""")
    r = run(["g++", "-std=c++17", "s.cpp", "-o", "s"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["./s"], cwd=d); assert r.stdout.split("\n")[:2] == ["10 20 30 35 40 50 60 ", "10 30 35 40 50 60 "], r.stdout
    c = CODE["reverse"]
    ns = {}; exec(c["py"], ns); a = [1,2,3,4,5,6,7]; ns["reverse"](a, 0, 6); assert a == [7,6,5,4,3,2,1]
    a = [1,2,3,4,5,6,7]; ns["reverse"](a, 1, 4); assert a == [1,5,4,3,2,6,7]
    a = [1]; ns["reverse"](a, 0, 0); assert a == [1]
    c = CODE["rotate"]
    ns = {}; exec(c["py"], ns)
    for n in range(0, 9):
        for k in range(0, 20):
            a = list(range(n)); ns["rotate_left"](a, k); assert a == ([] if n == 0 else [(i + k) % n for i in range(n)])
            a = list(range(n)); ns["rotate_right"](a, k); assert a == ([] if n == 0 else [(i - k) % n for i in range(n)])
    (d/"R.java").write_text("import java.util.*;\npublic class R {\n" + textwrap.indent(CODE["rotate"]["java"], "    ") + """
    static void rev2(int[] a, int l, int r) { reverse(a, l, r); }
    public static void main(String[] x) {
        int[] a = {1,2,3,4,5,6,7}; reverse(a, 0, 6); System.out.println(Arrays.toString(a));
        int[] b = {1,2,3,4,5,6}; rotateLeft(b, 8); System.out.println(Arrays.toString(b));
        int[] c = {1,2,3,4,5,6}; rotateRight(c, 2); System.out.println(Arrays.toString(c));
        int[] e = {}; rotateLeft(e, 3); System.out.println(Arrays.toString(e));
    }
}""")
    r = run(["javac", "R.java"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["java", "R"], cwd=d); assert r.stdout.split("\n")[:4] == ["[7, 6, 5, 4, 3, 2, 1]", "[3, 4, 5, 6, 1, 2]", "[5, 6, 1, 2, 3, 4]", "[]"], r.stdout
    (d/"RJ.java").write_text("import java.util.*;\npublic class RJ {\n" + textwrap.indent(CODE["reverse"]["java"], "    ") + """
    public static void main(String[] x) { int[] a = {1,2,3,4,5,6,7}; reverse(a, 1, 4); System.out.println(Arrays.toString(a)); }
}""")
    r = run(["javac", "RJ.java"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["java", "RJ"], cwd=d); assert r.stdout.strip() == "[1, 5, 4, 3, 2, 6, 7]", r.stdout
    (d/"r.cpp").write_text("#include <bits/stdc++.h>\nusing namespace std;\n" + CODE["rotate"]["cpp"] + """
void pr(const vector<int>& a){ for(int v: a) cout<<v<<" "; cout<<"\\n"; }
int main(){ vector<int> a{1,2,3,4,5,6,7}; reverse(a,0,6); pr(a); vector<int> b{1,2,3,4,5,6}; rotateLeft(b,8); pr(b);
  vector<int> c{1,2,3,4,5,6}; rotateRight(c,2); pr(c); vector<int> e; rotateLeft(e,3); pr(e); }""")
    r = run(["g++", "-std=c++17", "r.cpp", "-o", "r"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["./r"], cwd=d); assert r.stdout.split("\n")[:4] == ["7 6 5 4 3 2 1 ", "3 4 5 6 1 2 ", "5 6 1 2 3 4 ", ""], repr(r.stdout)
    (d/"rr.cpp").write_text("#include <bits/stdc++.h>\nusing namespace std;\n" + CODE["reverse"]["cpp"] + """
int main(){ vector<int> a{1,2,3,4,5,6,7}; reverse(a,1,4); for(int v: a) cout<<v<<" "; cout<<"\\n"; }""")
    r = run(["g++", "-std=c++17", "rr.cpp", "-o", "rr"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["./rr"], cwd=d); assert r.stdout.strip() == "1 5 4 3 2 6 7", repr(r.stdout)
    # ----- 3.1: chocolate windows and k-th number left -----
    import random, itertools
    ns = {}; exec(CODE["choc"]["py"] + "\n" + CODE["kth"]["py"] + "\n" + CODE["kth_bug"]["py"].replace("kth_left", "kth_bug"), ns)
    rnd = random.Random(7)
    for _ in range(300):
        n = rnd.randint(1, 7); m = rnd.randint(1, n); a = [rnd.randint(1, 60) for _ in range(n)]
        brute = min(max(g) - min(g) for g in itertools.combinations(a, m))
        assert ns["min_gap"](a[:], m) == brute
        rem = rnd.sample(range(1, 30), rnd.randint(0, 10)); k = rnd.randint(1, 15)
        left = [x for x in range(1, 100) if x not in rem]
        assert ns["kth_left"](rem[:], k) == left[k - 1]
    assert ns["kth_bug"]([1, 9, 5, 15, 2], 6) == 9 and ns["kth_left"]([1, 9, 5, 15, 2], 6) == 10
    (d/"K.java").write_text("import java.util.*;\npublic class K {\n" + textwrap.indent(CODE["choc"]["java"] + "\n" + CODE["kth"]["java"] + "\n" + CODE["kth_bug"]["java"].replace("kthLeft", "kthBug"), "    ") + """
    public static void main(String[] x) {
        System.out.println(minGap(new int[]{7, 3, 2, 4, 9, 12, 56}, 3) + " " + minGap(new int[]{7, 3, 2, 4, 9, 12, 56}, 5));
        System.out.println(kthLeft(new int[]{1, 9, 5, 15, 2}, 6) + " " + kthBug(new int[]{1, 9, 5, 15, 2}, 6) + " " + kthLeft(new int[]{1, 2, 3, 4}, 1));
""" + textwrap.indent(CODE["sortcalls"]["java"], "        ") + """
        System.out.println(Arrays.toString(a) + Arrays.toString(b));
    }
}""")
    r = run(["javac", "K.java"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["java", "K"], cwd=d); assert r.stdout.split("\n")[:3] == ["2 7", "10 9 5", "[1, 2, 5, 9][1, 2, 5, 9]"], r.stdout
    (d/"k.cpp").write_text("#include <bits/stdc++.h>\nusing namespace std;\n" + CODE["choc"]["cpp"] + "\n" + CODE["kth"]["cpp"] + "\n" + CODE["kth_bug"]["cpp"].replace("kthLeft", "kthBug") + """
int main(){ vector<int> p{7, 3, 2, 4, 9, 12, 56}, q = p; cout << minGap(p, 3) << " " << minGap(q, 5) << "\\n";
  vector<int> r1{1, 9, 5, 15, 2}, r2 = r1, r3{1, 2, 3, 4}; cout << kthLeft(r1, 6) << " " << kthBug(r2, 6) << " " << kthLeft(r3, 1) << "\\n";
""" + textwrap.indent(CODE["sortcalls"]["cpp"], "  ") + """
  for (int v : a) cout << v << " "; for (int v : b) cout << v << " "; cout << "\\n"; }""")
    r = run(["g++", "-std=c++17", "k.cpp", "-o", "k"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["./k"], cwd=d); assert r.stdout.split("\n")[:3] == ["2 7", "10 9 5", "1 2 5 9 1 2 5 9 "], repr(r.stdout)
    ns = {}; exec(CODE["sortcalls"]["py"], ns); assert ns["a"] == ns["b"] == [1, 2, 5, 9]
    # ----- 3.2: comparators -----
    ns = {}; exec(CODE["relsort"]["py"], ns)
    rnd2 = random.Random(11)
    for _ in range(300):
        order = rnd2.sample(range(1, 15), rnd2.randint(0, 6)); a = [rnd2.randint(1, 14) for _ in range(rnd2.randint(0, 12))]
        exp = [x for v in order for x in a if x == v] + sorted(x for x in a if x not in order)
        b = a[:]; ns["sort_by_order"](b, order); assert b == exp, (a, order, b)
    G1, G2 = [2, 1, 2, 5, 7, 1, 9, 3, 6, 8, 8], [2, 1, 8, 3]
    b = G1[:]; ns["sort_by_order"](b, G2); assert b == [2, 2, 1, 1, 8, 8, 3, 5, 6, 7, 9]
    W = ["date", "fig", "apple", "kiwi", "pear"]
    ns = {"words": W[:]}; exec(CODE["words"]["py"], ns); assert ns["words"] == ["fig", "date", "kiwi", "pear", "apple"]
    (d/"C.java").write_text("import java.util.*;\npublic class C {\n" + textwrap.indent(CODE["relsort"]["java"], "    ") + """
    public static void main(String[] args) {
        Integer[] a = {2, 1, 2, 5, 7, 1, 9, 3, 6, 8, 8}; sortByOrder(a, new int[]{2, 1, 8, 3}); System.out.println(Arrays.toString(a));
        String[] words = {"date", "fig", "apple", "kiwi", "pear"};
""" + textwrap.indent(CODE["words"]["java"], "        ") + """
        System.out.println(Arrays.toString(words));
        int p = -2000000000, q = 2000000000; System.out.println((p - q) + " " + Integer.compare(p, q));
    }
}""")
    r = run(["javac", "C.java"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["java", "C"], cwd=d); assert r.stdout.split("\n")[:3] == ["[2, 2, 1, 1, 8, 8, 3, 5, 6, 7, 9]", "[fig, date, kiwi, pear, apple]", "294967296 -1"], r.stdout
    (d/"c.cpp").write_text("#include <bits/stdc++.h>\nusing namespace std;\n" + CODE["relsort"]["cpp"] + """
int main(){ vector<int> a{2, 1, 2, 5, 7, 1, 9, 3, 6, 8, 8}; sortByOrder(a, {2, 1, 8, 3}); for (int v : a) cout << v << " "; cout << "\\n";
  vector<string> words{"date", "fig", "apple", "kiwi", "pear"};
""" + textwrap.indent(CODE["words"]["cpp"], "  ") + """
  for (auto& w : words) cout << w << " "; cout << "\\n"; }""")
    r = run(["g++", "-std=c++17", "c.cpp", "-o", "c"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["./c"], cwd=d); assert r.stdout.split("\n")[:2] == ["2 2 1 1 8 8 3 5 6 7 9 ", "fig date kiwi pear apple "], repr(r.stdout)
    return True
if __name__ == "__main__": print(verify())
