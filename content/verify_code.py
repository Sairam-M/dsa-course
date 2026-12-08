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
CODE["three_sum"] = {
"py": """def three_sum(a, target):
    a.sort()
    out = []
    n = len(a)
    for i in range(n - 2):
        if i > 0 and a[i] == a[i - 1]:
            continue                   # same fixed value: same triplets
        need = target - a[i]           # two sum on the rest
        l, r = i + 1, n - 1
        while l < r:
            s = a[l] + a[r]
            if s == need:
                out.append([a[i], a[l], a[r]])
                l += 1
                r -= 1
                while l < r and a[l] == a[l - 1]:
                    l += 1             # skip a repeat of a[l]
            elif s < need:
                l += 1
            else:
                r -= 1
    return out""",
"java": """static List<List<Integer>> threeSum(int[] a, int target) {
    Arrays.sort(a);
    List<List<Integer>> out = new ArrayList<>();
    int n = a.length;
    for (int i = 0; i < n - 2; i++) {
        if (i > 0 && a[i] == a[i - 1])
            continue;                  // same fixed value: same triplets
        int need = target - a[i];      // two sum on the rest
        int l = i + 1, r = n - 1;
        while (l < r) {
            int s = a[l] + a[r];
            if (s == need) {
                out.add(List.of(a[i], a[l], a[r]));
                l++;
                r--;
                while (l < r && a[l] == a[l - 1])
                    l++;               // skip a repeat of a[l]
            } else if (s < need) {
                l++;
            } else {
                r--;
            }
        }
    }
    return out;
}""",
"cpp": """vector<vector<int>> threeSum(vector<int> a, int target) {
    sort(a.begin(), a.end());
    vector<vector<int>> out;
    int n = a.size();
    for (int i = 0; i + 2 < n; i++) {
        if (i > 0 && a[i] == a[i - 1])
            continue;                  // same fixed value: same triplets
        int need = target - a[i];      // two sum on the rest
        int l = i + 1, r = n - 1;
        while (l < r) {
            int s = a[l] + a[r];
            if (s == need) {
                out.push_back({a[i], a[l], a[r]});
                l++;
                r--;
                while (l < r && a[l] == a[l - 1])
                    l++;               // skip a repeat of a[l]
            } else if (s < need) {
                l++;
            } else {
                r--;
            }
        }
    }
    return out;
}"""}
CODE["merge"] = {
"py": """def merge(intervals):
    intervals.sort()                       # by start
    merged = []
    for iv in intervals:
        if not merged or merged[-1][1] < iv[0]:
            merged.append(iv)              # gap: start a new one
        else:                              # overlap or touch: extend
            merged[-1][1] = max(merged[-1][1], iv[1])
    return merged""",
"java": """static List<int[]> merge(int[][] intervals) {
    Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
    List<int[]> merged = new ArrayList<>();
    for (int[] iv : intervals) {
        int n = merged.size();
        if (n == 0 || merged.get(n - 1)[1] < iv[0])
            merged.add(iv);                // gap: start a new one
        else                               // overlap or touch: extend
            merged.get(n - 1)[1] = Math.max(merged.get(n - 1)[1], iv[1]);
    }
    return merged;
}""",
"cpp": """vector<vector<int>> merge(vector<vector<int>>& intervals) {
    sort(intervals.begin(), intervals.end());   // by start
    vector<vector<int>> merged;
    for (auto& iv : intervals) {
        if (merged.empty() || merged.back()[1] < iv[0])
            merged.push_back(iv);          // gap: start a new one
        else                               // overlap or touch: extend
            merged.back()[1] = max(merged.back()[1], iv[1]);
    }
    return merged;
}"""}
CODE["maxover"] = {
"py": """def max_overlap(starts, ends):      # [s, e): gone at e
    events = []
    for s, e in zip(starts, ends):
        events.append((s, +1))
        events.append((e, -1))
    events.sort()                      # time, then -1 before +1
    count = best = 0
    best_t = None
    for t, d in events:
        count += d
        if count > best:
            best, best_t = count, t
    return best, best_t""",
"java": """static int[] maxOverlap(int[] starts, int[] ends) {   // [s, e)
    List<int[]> ev = new ArrayList<>();
    for (int i = 0; i < starts.length; i++) {
        ev.add(new int[]{starts[i], +1});
        ev.add(new int[]{ends[i], -1});
    }
    ev.sort((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0])
                                   : Integer.compare(a[1], b[1]));
    int count = 0, best = 0, bestT = -1;
    for (int[] e : ev) {
        count += e[1];
        if (count > best) { best = count; bestT = e[0]; }
    }
    return new int[]{best, bestT};
}""",
"cpp": """pair<int, int> maxOverlap(const vector<int>& starts,
                          const vector<int>& ends) {   // [s, e)
    vector<pair<int, int>> ev;
    for (int i = 0; i < (int)starts.size(); i++) {
        ev.push_back({starts[i], +1});
        ev.push_back({ends[i], -1});
    }
    sort(ev.begin(), ev.end());        // time, then -1 before +1
    int count = 0, best = 0, bestT = -1;
    for (auto [t, d] : ev) {
        count += d;
        if (count > best) { best = count; bestT = t; }
    }
    return {best, bestT};
}"""}
CODE["sort012"] = {
"py": """def sort012(a):
    count = [0, 0, 0]
    for x in a:                 # pass 1: count
        count[x] += 1
    i = 0
    for v in range(3):          # pass 2: write back
        for _ in range(count[v]):
            a[i] = v
            i += 1""",
"java": """static void sort012(int[] a) {
    int[] count = new int[3];
    for (int x : a)             // pass 1: count
        count[x]++;
    int i = 0;
    for (int v = 0; v < 3; v++) // pass 2: write back
        for (int c = 0; c < count[v]; c++)
            a[i++] = v;
}""",
"cpp": """void sort012(vector<int>& a) {
    int count[3] = {0, 0, 0};
    for (int x : a)             // pass 1: count
        count[x]++;
    int i = 0;
    for (int v = 0; v < 3; v++) // pass 2: write back
        for (int c = 0; c < count[v]; c++)
            a[i++] = v;
}"""}
CODE["place_home"] = {
"py": """def sort_1_to_n(a):
    i = 0
    while i < len(a):
        if a[i] == i + 1:        # a[i] is home: move on
            i += 1
        else:
            home = a[i] - 1      # value v lives at index v - 1
            a[i], a[home] = a[home], a[i]
            # stay at i: the value that came back needs a home""",
"java": """static void sort1toN(int[] a) {
    int i = 0;
    while (i < a.length) {
        if (a[i] == i + 1) {     // a[i] is home: move on
            i++;
        } else {
            int home = a[i] - 1; // value v lives at index v - 1
            int t = a[i];
            a[i] = a[home];
            a[home] = t;
            // stay at i: the value that came back needs a home
        }
    }
}""",
"cpp": """void sort1toN(vector<int>& a) {
    int i = 0;
    while (i < (int)a.size()) {
        if (a[i] == i + 1) {     // a[i] is home: move on
            i++;
        } else {
            int home = a[i] - 1; // value v lives at index v - 1
            swap(a[i], a[home]);
            // stay at i: the value that came back needs a home
        }
    }
}"""}
CODE["move_zeros"] = {
"py": """def move_zeros(a):
    w = 0                        # where the next non-zero goes
    for r in range(len(a)):      # r reads every number once
        if a[r] != 0:
            a[w], a[r] = a[r], a[w]
            w += 1""",
"java": """static void moveZeros(int[] a) {
    int w = 0;                   // where the next non-zero goes
    for (int r = 0; r < a.length; r++) {
        if (a[r] != 0) {
            int t = a[w];
            a[w] = a[r];
            a[r] = t;
            w++;
        }
    }
}""",
"cpp": """void moveZeros(vector<int>& a) {
    int w = 0;                   // where the next non-zero goes
    for (int r = 0; r < (int)a.size(); r++) {
        if (a[r] != 0) {
            swap(a[w], a[r]);
            w++;
        }
    }
}"""}
CODE["three_way"] = {
"py": """def sort012_one_pass(a):
    lo, mid, hi = 0, 0, len(a) - 1
    while mid <= hi:
        if a[mid] == 0:
            a[lo], a[mid] = a[mid], a[lo]
            lo += 1
            mid += 1
        elif a[mid] == 1:
            mid += 1
        else:                    # a 2: send it to hi
            a[mid], a[hi] = a[hi], a[mid]
            hi -= 1              # mid stays: read the new a[mid]""",
"java": """static void sort012OnePass(int[] a) {
    int lo = 0, mid = 0, hi = a.length - 1;
    while (mid <= hi) {
        if (a[mid] == 0) {
            int t = a[lo]; a[lo] = a[mid]; a[mid] = t;
            lo++;
            mid++;
        } else if (a[mid] == 1) {
            mid++;
        } else {                 // a 2: send it to hi
            int t = a[hi]; a[hi] = a[mid]; a[mid] = t;
            hi--;                // mid stays: read the new a[mid]
        }
    }
}""",
"cpp": """void sort012OnePass(vector<int>& a) {
    int lo = 0, mid = 0, hi = (int)a.size() - 1;
    while (mid <= hi) {
        if (a[mid] == 0) {
            swap(a[lo], a[mid]);
            lo++;
            mid++;
        } else if (a[mid] == 1) {
            mid++;
        } else {                 // a 2: send it to hi
            swap(a[mid], a[hi]);
            hi--;                // mid stays: read the new a[mid]
        }
    }
}"""}
CODE["container"] = {
"py": """def max_area(h):
    l, r = 0, len(h) - 1
    best = 0
    while l < r:
        area = (r - l) * min(h[l], h[r])
        best = max(best, area)
        if h[l] < h[r]:          # drop the shorter wall
            l += 1
        else:
            r -= 1
    return best""",
"java": """static int maxArea(int[] h) {
    int l = 0, r = h.length - 1;
    int best = 0;
    while (l < r) {
        int area = (r - l) * Math.min(h[l], h[r]);
        best = Math.max(best, area);
        if (h[l] < h[r])         // drop the shorter wall
            l++;
        else
            r--;
    }
    return best;
}""",
"cpp": """int maxArea(vector<int>& h) {
    int l = 0, r = (int)h.size() - 1;
    int best = 0;
    while (l < r) {
        int area = (r - l) * min(h[l], h[r]);
        best = max(best, area);
        if (h[l] < h[r])         // drop the shorter wall
            l++;
        else
            r--;
    }
    return best;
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
    # ----- Topic 4: merge and max overlap -----
    ns = {}; exec(CODE["merge"]["py"] + "\n" + CODE["maxover"]["py"], ns)
    rnd3 = random.Random(5)
    for _ in range(400):
        n = rnd3.randint(0, 8); iv = []
        for _ in range(n):
            a_ = rnd3.randint(0, 15); iv.append([a_, a_ + rnd3.randint(1, 5)])
        got = ns["merge"]([x[:] for x in iv])
        # brute: two intervals belong together iff connected through overlaps/touches
        comp = []
        for x in sorted(iv):
            if comp and comp[-1][1] >= x[0]: comp[-1][1] = max(comp[-1][1], x[1])
            else: comp.append(x[:])
        assert got == comp
        for g in got:
            assert all(not (g[0] <= x[0] <= g[1]) or x[1] <= g[1] for x in iv)
        if iv:
            st = [x for x, _ in iv]; en = [y for _, y in iv]
            best = max(sum(1 for x, y in iv if x <= t < y) for t in range(0, 25))
            b, bt = ns["max_overlap"](st, en)
            assert b == best and sum(1 for x, y in iv if x <= bt < y) == best
    assert ns["merge"]([[1, 3], [8, 10], [2, 6], [15, 18], [17, 20]]) == [[1, 6], [8, 10], [15, 20]]
    assert ns["max_overlap"]([1, 2, 4, 7], [5, 6, 8, 9]) == (3, 4)
    (d/"I.java").write_text("import java.util.*;\npublic class I {\n" + textwrap.indent(CODE["merge"]["java"] + "\n" + CODE["maxover"]["java"], "    ") + """
    public static void main(String[] args) {
        List<int[]> m = merge(new int[][]{{1, 3}, {8, 10}, {2, 6}, {15, 18}, {17, 20}});
        StringBuilder sb = new StringBuilder(); for (int[] x : m) sb.append(Arrays.toString(x)); System.out.println(sb);
        System.out.println(Arrays.toString(maxOverlap(new int[]{1, 2, 4, 7}, new int[]{5, 6, 8, 9})) + Arrays.toString(maxOverlap(new int[]{3, 1, 4}, new int[]{5, 3, 8})));
    }
}""")
    r = run(["javac", "I.java"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["java", "I"], cwd=d); assert r.stdout.split("\n")[:2] == ["[1, 6][8, 10][15, 20]", "[3, 4][2, 4]"], r.stdout
    (d/"i.cpp").write_text("#include <bits/stdc++.h>\nusing namespace std;\n" + CODE["merge"]["cpp"] + "\n" + CODE["maxover"]["cpp"] + """
int main(){ vector<vector<int>> iv{{1, 3}, {8, 10}, {2, 6}, {15, 18}, {17, 20}}; for (auto& x : merge(iv)) cout << x[0] << "-" << x[1] << " "; cout << "\\n";
  auto p = maxOverlap({1, 2, 4, 7}, {5, 6, 8, 9}); auto q = maxOverlap({3, 1, 4}, {5, 3, 8}); cout << p.first << " " << p.second << " " << q.first << " " << q.second << "\\n"; }""")
    r = run(["g++", "-std=c++17", "i.cpp", "-o", "i"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["./i"], cwd=d); assert r.stdout.split("\n")[:2] == ["1-6 8-10 15-20 ", "3 4 2 4"], repr(r.stdout)
    assert ns["max_overlap"]([3, 1, 4], [5, 3, 8]) == (2, 4)
    # ----- 5.2: three sum with duplicates skipped -----
    ns = {}; exec(CODE["three_sum"]["py"], ns)
    rnd4 = random.Random(7)
    for _ in range(600):
        a_ = [rnd4.randint(-5, 5) for _ in range(rnd4.randint(0, 9))]; t_ = rnd4.randint(-4, 4)
        want = sorted({tuple(sorted(c)) for c in itertools.combinations(a_, 3) if sum(c) == t_})
        got = ns["three_sum"](a_[:], t_)
        assert sorted(map(tuple, got)) == want and len(got) == len(want), (a_, t_, got)
    assert ns["three_sum"]([-1, 0, 1, 2, -1, -4], 0) == [[-1, -1, 2], [-1, 0, 1]]
    (d/"T.java").write_text("import java.util.*;\npublic class T {\n" + textwrap.indent(CODE["three_sum"]["java"], "    ") + """
    public static void main(String[] args) {
        System.out.println(threeSum(new int[]{-1, 0, 1, 2, -1, -4}, 0));
        System.out.println(threeSum(new int[]{-2, 0, 0, 2, 2}, 0));
        System.out.println(threeSum(new int[]{12, 3, 4, 1, 6, 9}, 24));
    }
}""")
    r = run(["javac", "T.java"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["java", "T"], cwd=d); assert r.stdout.split("\n")[:3] == ["[[-1, -1, 2], [-1, 0, 1]]", "[[-2, 0, 2]]", "[[3, 9, 12]]"], r.stdout
    (d/"t.cpp").write_text("#include <bits/stdc++.h>\nusing namespace std;\n" + CODE["three_sum"]["cpp"] + """
int main(){ for (auto [a, t] : vector<pair<vector<int>, int>>{{{-1, 0, 1, 2, -1, -4}, 0}, {{-2, 0, 0, 2, 2}, 0}, {{12, 3, 4, 1, 6, 9}, 24}}) {
  for (auto& x : threeSum(a, t)) cout << x[0] << "," << x[1] << "," << x[2] << " "; cout << "\\n"; } }""")
    r = run(["g++", "-std=c++17", "t.cpp", "-o", "t"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["./t"], cwd=d); assert r.stdout.split("\n")[:3] == ["-1,-1,2 -1,0,1 ", "-2,0,2 ", "3,9,12 "], repr(r.stdout)
    # ---- Topics 6 to 8 ----
    ns = {}
    for k in ("sort012", "place_home", "move_zeros", "three_way", "container"): exec(CODE[k]["py"], ns)
    rnd6 = random.Random(11)
    for _ in range(400):
        n_ = rnd6.randint(0, 12)
        a_ = [rnd6.randint(0, 2) for _ in range(n_)]; b_ = a_[:]; ns["sort012"](b_); assert b_ == sorted(a_)
        b_ = a_[:]; ns["sort012_one_pass"](b_); assert b_ == sorted(a_), (a_, b_)
        p_ = list(range(1, n_ + 1)); rnd6.shuffle(p_); q_ = p_[:]; ns["sort_1_to_n"](q_); assert q_ == sorted(p_)
        z_ = [rnd6.choice([0, 0, 1, 2, 3, 5]) for _ in range(n_)]; y_ = z_[:]; ns["move_zeros"](y_)
        assert y_ == [x for x in z_ if x] + [0] * z_.count(0)
        h_ = [rnd6.randint(0, 9) for _ in range(rnd6.randint(2, 10))]
        assert ns["max_area"](h_) == max((j - i) * min(h_[i], h_[j]) for i, j in itertools.combinations(range(len(h_)), 2))
    assert ns["max_area"]([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    J = "import java.util.*;\npublic class T {\n" + "".join(textwrap.indent(CODE[k]["java"], "    ") + "\n" for k in ("sort012", "place_home", "move_zeros", "three_way", "container")) + """
    public static void main(String[] args) {
        int[] a = {2, 0, 1, 2, 0, 1, 1}; sort012(a); System.out.println(Arrays.toString(a));
        int[] b = {2, 0, 2, 1, 1, 0, 2}; sort012OnePass(b); System.out.println(Arrays.toString(b));
        int[] c = {4, 7, 1, 6, 2, 5, 3}; sort1toN(c); System.out.println(Arrays.toString(c));
        int[] d = {0, 3, 0, 5, 8, 0, 2}; moveZeros(d); System.out.println(Arrays.toString(d));
        System.out.println(maxArea(new int[]{1, 8, 6, 2, 5, 4, 8, 3, 7}));
    }
}"""
    (d/"T.java").write_text(J)
    r = run(["javac", "T.java"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["java", "T"], cwd=d)
    assert r.stdout.split("\n")[:5] == ["[0, 0, 1, 1, 1, 2, 2]", "[0, 0, 1, 1, 2, 2, 2]", "[1, 2, 3, 4, 5, 6, 7]", "[3, 5, 8, 2, 0, 0, 0]", "49"], r.stdout
    (d/"t.cpp").write_text("#include <bits/stdc++.h>\nusing namespace std;\n" + "\n".join(CODE[k]["cpp"] for k in ("sort012", "place_home", "move_zeros", "three_way", "container")) + """
void pr(const vector<int>& v){ for (int x : v) cout << x << " "; cout << "\\n"; }
int main(){ vector<int> a{2, 0, 1, 2, 0, 1, 1}; sort012(a); pr(a);
  vector<int> b{2, 0, 2, 1, 1, 0, 2}; sort012OnePass(b); pr(b);
  vector<int> c{4, 7, 1, 6, 2, 5, 3}; sort1toN(c); pr(c);
  vector<int> e{0, 3, 0, 5, 8, 0, 2}; moveZeros(e); pr(e);
  vector<int> h{1, 8, 6, 2, 5, 4, 8, 3, 7}; cout << maxArea(h) << "\\n"; }""")
    r = run(["g++", "-std=c++17", "t.cpp", "-o", "t"], cwd=d); assert r.returncode == 0, r.stderr
    r = run(["./t"], cwd=d)
    assert r.stdout.split("\n")[:5] == ["0 0 1 1 1 2 2 ", "0 0 1 1 2 2 2 ", "1 2 3 4 5 6 7 ", "3 5 8 2 0 0 0 ", "49"], repr(r.stdout)
    return True
if __name__ == "__main__": print(verify())
