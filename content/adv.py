"""1.6 advanced deceptive code (from Sairam's 'Deceptive loops' and 'Hidden costs' notes). 3 languages, run and checked."""
import subprocess, tempfile, pathlib, heapq, random, math
ADV_CODE = {
"subsets": {
"py": """def subsets(nums):
    result = [[]]
    for num in nums:
        new = []
        for cur in result:           # result doubles every round
            new.append(cur + [num])
        result += new
    return result""",
"java": """static List<List<Integer>> subsets(int[] nums) {
    List<List<Integer>> result = new ArrayList<>();
    result.add(new ArrayList<>());
    for (int num : nums) {
        List<List<Integer>> add = new ArrayList<>();
        for (List<Integer> cur : result) {   // result doubles every round
            List<Integer> s = new ArrayList<>(cur);
            s.add(num);
            add.add(s);
        }
        result.addAll(add);
    }
    return result;
}""",
"cpp": """vector<vector<int>> subsets(const vector<int>& nums) {
    vector<vector<int>> result = {{}};
    for (int num : nums) {
        vector<vector<int>> add;
        for (auto& cur : result) {           // result doubles every round
            vector<int> s = cur;
            s.push_back(num);
            add.push_back(s);
        }
        result.insert(result.end(), add.begin(), add.end());
    }
    return result;
}"""},
"radix": {
"py": """def radix_sort(a):
    m, exp = max(a), 1
    while m // exp > 0:              # one round per digit of max
        count = [0] * 10
        for x in a:                  # n steps
            count[x // exp % 10] += 1
        for d in range(1, 10):
            count[d] += count[d - 1]
        out = [0] * len(a)
        for x in reversed(a):        # n steps
            d = x // exp % 10
            count[d] -= 1
            out[count[d]] = x
        a[:] = out
        exp *= 10""",
"java": """static void radixSort(int[] a) {
    int m = Arrays.stream(a).max().getAsInt();
    for (long exp = 1; m / exp > 0; exp *= 10) {  // one round per digit
        int[] count = new int[10];
        for (int x : a)                              // n steps
            count[(int) (x / exp % 10)]++;
        for (int d = 1; d < 10; d++)
            count[d] += count[d - 1];
        int[] out = new int[a.length];
        for (int i = a.length - 1; i >= 0; i--) {    // n steps
            int d = (int) (a[i] / exp % 10);
            out[--count[d]] = a[i];
        }
        System.arraycopy(out, 0, a, 0, a.length);
    }
}""",
"cpp": """void radixSort(vector<int>& a) {
    int m = *max_element(a.begin(), a.end());
    for (long long exp = 1; m / exp > 0; exp *= 10) {  // one round per digit
        int count[10] = {0};
        for (int x : a)                                 // n steps
            count[x / exp % 10]++;
        for (int d = 1; d < 10; d++)
            count[d] += count[d - 1];
        vector<int> out(a.size());
        for (int i = (int)a.size() - 1; i >= 0; i--) {  // n steps
            int d = a[i] / exp % 10;
            out[--count[d]] = a[i];
        }
        a = out;
    }
}"""},
"nge": {
"py": """def next_greater(nums):          # circular: [1, 10, 5] -> [10, -1, 10]
    n = len(nums)
    res = [-1] * n
    stack = []
    for i in range(2 * n):           # 2n rounds
        x = nums[i % n]
        while stack and nums[stack[-1]] < x:   # each index popped once
            res[stack.pop()] = x
        if i < n:
            stack.append(i)          # each index pushed once
    return res""",
"java": """static int[] nextGreater(int[] nums) {    // [1, 10, 5] -> [10, -1, 10]
    int n = nums.length;
    int[] res = new int[n];
    Arrays.fill(res, -1);
    Deque<Integer> stack = new ArrayDeque<>();
    for (int i = 0; i < 2 * n; i++) {          // 2n rounds
        int x = nums[i % n];
        while (!stack.isEmpty() && nums[stack.peek()] < x)  // each index popped once
            res[stack.pop()] = x;
        if (i < n)
            stack.push(i);                     // each index pushed once
    }
    return res;
}""",
"cpp": """vector<int> nextGreater(const vector<int>& nums) {   // [1, 10, 5] -> [10, -1, 10]
    int n = nums.size();
    vector<int> res(n, -1);
    stack<int> st;
    for (int i = 0; i < 2 * n; i++) {                   // 2n rounds
        int x = nums[i % n];
        while (!st.empty() && nums[st.top()] < x) {     // each index popped once
            res[st.top()] = x;
            st.pop();
        }
        if (i < n)
            st.push(i);                                 // each index pushed once
    }
    return res;
}"""},
"heap": {
"py": """import heapq
heapq.heapify(nums)              # O(n)
while nums:                      # n pops
    heapq.heappop(nums)          # each O(log n), not O(1)""",
"java": """PriorityQueue<Integer> pq = new PriorityQueue<>();
for (int x : nums)               // n adds, each O(log n)
    pq.add(x);
while (!pq.isEmpty())            // n pops
    pq.poll();                   // each O(log n), not O(1)""",
"cpp": """priority_queue<int, vector<int>, greater<int>> pq(nums.begin(), nums.end());  // O(n)
while (!pq.empty())              // n pops
    pq.pop();                    // each O(log n), not O(1)"""}}

# ---- measured counts
def _sub_steps(n):
    r = [[]]; st = 0
    for num in range(n):
        new = []
        for cur in r: new.append(cur + [num]); st += 1
        r += new
    return st, len(r)
def _sub_count(n): return 2 ** n - 1  # inner steps, checked below for small n
for n in range(1, 13): assert _sub_steps(n) == (2 ** n - 1, 2 ** n)
def _radix(n, mx, seed=1):
    random.seed(seed); a = [random.randint(0, mx) for _ in range(n - 1)] + [mx]
    m, exp, rounds, st = max(a), 1, 0, 0
    while m // exp > 0:
        rounds += 1; st += 2 * len(a); exp *= 10
    return rounds, st
def _nge(n, seed=2):
    random.seed(seed); nums = [random.randint(1, 10**6) for _ in range(n)]
    res = [-1] * n; stack = []; pushes = pops = 0
    for i in range(2 * n):
        x = nums[i % n]
        while stack and nums[stack[-1]] < x: res[stack.pop()] = x; pops += 1
        if i < n: stack.append(i); pushes += 1
    return 2 * n, pushes, pops
r1 = _radix(1000, 999); r2 = _radix(1000, 10**9 - 1)
assert r1 == (3, 6000) and r2 == (9, 18000)
g1 = _nge(1000); g2 = _nge(10**5)
assert g1[1] == 1000 and g1[2] <= 1000 and g2[2] <= 10**5
def _lv(n): return int(math.log2(n))
def _P(label, parts, total=True): return {"label": label, "parts": parts, "total": sum(v for _, v in parts) if total else None}
ADV = [
 {"name": "Subsets", "code": ADV_CODE["subsets"], "presets": [_P("10 items", [["Inner steps", _sub_count(10)]]), _P("20 items", [["Inner steps", _sub_count(20)]]), _P("30 items", [["Inner steps", _sub_count(30)]])],
  "note": "Two plain loops, but the inner one walks a list that doubles every round: 1 + 2 + 4 + … = 2ⁿ − 1 steps. Adding 10 items multiplies the work by about 1,000. <b>O(2ⁿ)</b>, and each subset is also copied, so really O(n × 2ⁿ)."},
 {"name": "Radix sort", "code": ADV_CODE["radix"], "presets": [_P("n = 1,000, max 999", [["Rounds (digits)", r1[0]], ["Element steps", r1[1]]], False), _P("n = 1,000, max about 10⁹", [["Rounds (digits)", r2[0]], ["Element steps", r2[1]]], False)],
  "note": "A loop inside a loop, but the outer one runs once per <b>digit</b> of the largest value, not n times. <b>O(n × d)</b>, where d ≈ log₁₀(max). Same n, a bigger max: just more rounds."},
 {"name": "Next greater (circular)", "code": ADV_CODE["nge"], "presets": [_P("n = 1,000", [["Outer rounds", g1[0]], ["Pushes", g1[1]], ["Pops", g1[2]]]), _P("n = 10⁵", [["Outer rounds", g2[0]], ["Pushes", g2[1]], ["Pops", g2[2]]])],
  "note": "A loop to 2n with a while loop inside looks like O(n²). But each index is pushed once and popped at most once, so the while loop runs at most n times <b>in total</b>. About 4n steps: <b>O(n)</b>."},
 {"name": "Heap pops", "code": ADV_CODE["heap"], "presets": [_P("n = 1,000", [["Pops", 1000], ["Levels per pop, at most", _lv(1000)], ["Pops × levels", 1000 * _lv(1000)]], False), _P("n = 10⁶", [["Pops", 10**6], ["Levels per pop, at most", _lv(10**6)], ["Pops × levels", 10**6 * _lv(10**6)]], False)],
  "note": "A pop looks like taking one item off, O(1). But a heap must fix itself afterwards, walking down up to log₂ n levels. n pops: <b>O(n log n)</b>. (Levels are the heap's height, not a measured count.)"}]

def verify_adv():
    d = pathlib.Path(tempfile.mkdtemp())
    ns = {}
    exec(ADV_CODE["subsets"]["py"] + "\n" + ADV_CODE["radix"]["py"] + "\n" + ADV_CODE["nge"]["py"], ns)
    assert len(ns["subsets"]([1, 2, 3])) == 8
    a = [170, 45, 75, 90, 802, 24, 2, 66]; ns["radix_sort"](a); assert a == sorted(a)
    assert ns["next_greater"]([1, 10, 5]) == [10, -1, 10]
    h = [5, 1, 9, 3, 7]; out = []
    exec("import heapq\nnums = h\n" + "heapq.heapify(nums)\nwhile nums:\n    out.append(heapq.heappop(nums))", {"h": h, "out": out}); assert out == [1, 3, 5, 7, 9]
    j = "import java.util.*;\npublic class A {\n" + "\n".join(ADV_CODE[k]["java"] for k in ("subsets", "radix", "nge")) + """
    static void heap(int[] nums) {\n""" + ADV_CODE["heap"]["java"] + """\n    }
    public static void main(String[] x) {
        System.out.println(subsets(new int[]{1, 2, 3}).size());
        int[] a = {170, 45, 75, 90, 802, 24, 2, 66}; radixSort(a); System.out.println(Arrays.toString(a));
        System.out.println(Arrays.toString(nextGreater(new int[]{1, 10, 5})));
        heap(new int[]{5, 1, 9});
    }\n}"""
    (d / "A.java").write_text(j)
    r = subprocess.run(["javac", "A.java"], cwd=d, capture_output=True, text=True); assert r.returncode == 0, r.stderr
    r = subprocess.run(["java", "A"], cwd=d, capture_output=True, text=True)
    assert r.stdout.split("\n")[:3] == ["8", "[2, 24, 45, 66, 75, 90, 170, 802]", "[10, -1, 10]"], r.stdout
    c = "#include <bits/stdc++.h>\nusing namespace std;\n" + "\n".join(ADV_CODE[k]["cpp"] for k in ("subsets", "radix", "nge")) + """
void heap(const vector<int>& nums) {\n""" + ADV_CODE["heap"]["cpp"] + """\n}
int main() { cout << subsets({1, 2, 3}).size() << "\\n"; vector<int> a{170, 45, 75, 90, 802, 24, 2, 66}; radixSort(a);
  for (int v : a) cout << v << " "; cout << "\\n"; for (int v : nextGreater({1, 10, 5})) cout << v << " "; cout << "\\n"; heap({5, 1, 9}); }"""
    (d / "a.cpp").write_text(c)
    r = subprocess.run(["g++", "-std=c++17", "a.cpp", "-o", "a"], cwd=d, capture_output=True, text=True); assert r.returncode == 0, r.stderr
    r = subprocess.run(["./a"], cwd=d, capture_output=True, text=True)
    assert r.stdout.split("\n")[:3] == ["8", "2 24 45 66 75 90 170 802 ", "10 -1 10 "], r.stdout
    return True
if __name__ == "__main__": print(verify_adv())
