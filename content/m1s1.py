"""M1 S1 content. Answer keys are computed by running the code, not typed by hand."""
import math, itertools, collections
from verify_code import CODE, verify
from prompts import P_VIZ, P_QUIZ, P_WALK
verify()

GFG = "https://www.geeksforgeeks.org/"
def g(slug): return GFG + slug + "/"

# ---------- helpers ----------
from lang3 import code3, verify_lang3
from growvar import GV, verify_gv
assert verify_gv()
from adv import ADV, verify_adv
assert verify_adv()
from simple1 import GV_SIMPLE, RUNS, SC as SIMPLE_CODE, verify_simple
assert verify_simple()
GV_ADV = [g for g in GV if g['name'] in ('Largest value', 'Unique values', 'Target amount')]
assert len(GV_ADV) == 3
from loops3 import F as LF, W as LW, S as LS, H as LH, STEP as LSTEP, src as lsrc, text as ltext, check_counts
assert verify_lang3()
def mcq(q, a, wrong, why, code=None):
    if code: code = code3(code)
    o = [a] + list(wrong)
    assert len(set(map(str, o))) == len(o), q
    return {"k": "mcq", "q": q, "code": code, "o": [str(x) for x in o], "a": str(a), "why": why}
def multi(q, right, wrong, why, code=None):
    if code: code = code3(code)
    return {"k": "multi", "q": q, "code": code, "o": [str(x) for x in right + wrong], "a": [str(x) for x in right], "why": why}
def order(q, items, why):  # items given in the correct order
    return {"k": "order", "q": q, "items": [str(x) for x in items], "a": [str(x) for x in items], "why": why}
def card(h, *p): return {"k": "card", "h": h, "p": list(p)}
def read(*links): return {"k": "read", "links": [{"t": t, "u": u} for t, u in links]}
def prac(*links): return {"k": "prac", "links": [{"t": t, "u": u, "tier": tier} for t, u, tier in links]}
def board(name, **cfg): return {"k": "board", "name": name, "cfg": cfg}
def prose(h, *p): return {"k": "prose", "h": h, "p": list(p)}
def think(q, a): return {"k": "think", "q": q, "a": a}
def code(c, cap=None): return {"k": "code", "c": c, "cap": cap}
def table(head, rows, note=None): return {"k": "table", "head": head, "rows": rows, "note": note}
def quiz(*items): return {"k": "quiz", "items": list(items)}

# ---------- computed facts ----------
def steps_single(n): return n
def steps_tri(n): return sum(i for i in range(n))
def steps_half(n):
    c = 0
    while n > 1: n //= 2; c += 1
    return c
def foo(n):
    i = j = 0; out = []
    while i < n:
        out.append((i, j))
        if j < i: j += 1
        else: i += 1; j = 0
    return out
assert len(foo(3)) == 6 and len(foo(5)) == 15
def two_ptr(a, t):
    l, r, checks = 0, len(a) - 1, 0
    while l < r:
        checks += 1; s = a[l] + a[r]
        if s == t: return (a[l], a[r]), checks
        if s < t: l += 1
        else: r -= 1
    return None, checks
sortedA = [1, 2, 4, 5, 7, 9]; shuf = [1, 2, 4, 9, 5, 7]
assert two_ptr(sortedA, 12) == ((5, 7), 5)
assert two_ptr(shuf, 12)[0] is None and any(shuf[i]+shuf[j] == 12 for i in range(6) for j in range(i+1, 6))
def reverse_k(a, k):
    a = a[:]
    for i in range(k): a[i], a[len(a)-1-i] = a[len(a)-1-i], a[i]
    return a
assert reverse_k([1,2,3,4,5,6,7], 2) == [7,6,3,4,5,2,1]
def rev(a, l, r): a[l:r+1] = a[l:r+1][::-1]
def rot_left(a, k):
    a = a[:]; n = len(a); rev(a, 0, k-1); rev(a, k, n-1); rev(a, 0, n-1); return a
def rot_right(a, k):
    a = a[:]; n = len(a); rev(a, 0, n-1); rev(a, 0, k-1); rev(a, k, n-1); return a
A6 = [1,2,3,4,5,6]
assert rot_left(A6, 2) == [3,4,5,6,1,2] and rot_right(A6, 2) == [5,6,1,2,3,4] and rot_left(A6, 4) == rot_right(A6, 2)
def bfs_min(start, target):  # fewest range reversals, brute force
    start, target = tuple(start), tuple(target); seen = {start}; q = collections.deque([(start, 0)])
    while q:
        s, d = q.popleft()
        if s == target: return d
        for l in range(len(s)):
            for r in range(l+1, len(s)):
                t = s[:l] + s[l:r+1][::-1] + s[r+1:]
                if t not in seen: seen.add(t); q.append((t, d+1))
MIN_L = bfs_min(A6, [3,4,5,6,1,2]); MIN_R = bfs_min(A6, [5,6,1,2,3,4])
assert MIN_L == 2 and MIN_R == 2  # overlapping ranges beat the 3-step recipe
swaps_total = lambda n, k: k//2 + (n-k)//2 + n//2
assert swaps_total(6, 2) == 1 + 2 + 3
def cover(iv, t): return sum(1 for s, e in iv if s <= t < e)
VIS = [(1,5),(2,4),(6,9),(3,8)]
assert cover(VIS, 4) == 2 and cover(VIS, 7) == 2
OV = [(1,5),(2,6),(4,8),(7,9)]
best_t = max(range(10), key=lambda t: (cover(OV, t), -t)); assert best_t == 4 and cover(OV, 4) == 3
def merge(iv):
    iv = sorted(iv); out = [list(iv[0])]
    for s, e in iv[1:]:
        if s <= out[-1][1]: out[-1][1] = max(out[-1][1], e)
        else: out.append([s, e])
    return out
assert merge([(1,3),(2,6),(8,10),(15,18),(18,20)]) == [[1,6],[8,10],[15,20]]
assert merge([(1,4),(4,5)]) == [[1,5]]
def max_nonoverlap(iv, key):
    iv = sorted(iv, key=key); c = 0; last = -1e9
    for s, e in iv:
        if s >= last: c += 1; last = e
    return c
NO = [(1,4),(2,3),(3,5),(5,7)]
assert max_nonoverlap(NO, lambda x: x[1]) == 3 and max_nonoverlap(NO, lambda x: x[0]) == 2
def choc(a, m): a = sorted(a); return min(a[i+m-1] - a[i] for i in range(len(a)-m+1))
assert choc([7,3,2,4,9,12,56], 3) == 2
def kth_missing(removed, k):
    c = 0; x = 0
    while c < k:
        x += 1
        if x not in removed: c += 1
    return x
assert kth_missing({2,5,6}, 3) == 4
assert sorted(["pear","fig","apple","kiwi","date"], key=lambda w: (len(w), w)) == ["fig","date","kiwi","pear","apple"]
assert sorted([4,1,3,2], key=lambda x: -x) == [4,3,2,1]
def triplets(a, t, skip):
    a = sorted(a); res = []
    for i in range(len(a)-2):
        if skip and i and a[i] == a[i-1]: continue
        l, r = i+1, len(a)-1
        while l < r:
            s = a[i]+a[l]+a[r]
            if s == t:
                res.append((a[i],a[l],a[r])); l += 1; r -= 1
                if skip:
                    while l < r and a[l] == a[l-1]: l += 1
            elif s < t: l += 1
            else: r -= 1
    return res
Z = [-1,0,1,2,-1,-4]
assert len(triplets(Z, 0, False)) == 3 and len(triplets(Z, 0, True)) == 2
assert sorted(triplets([1,2,4,5,7,9], 16, True)) == [(2,5,9),(4,5,7)]
def area(h):
    l, r, b = 0, len(h)-1, 0
    while l < r:
        b = max(b, (r-l)*min(h[l],h[r]))
        if h[l] <= h[r]: l += 1
        else: r -= 1
    return b
H = [3,9,4,7,2,8]
assert area(H) == 32 == max((j-i)*min(H[i],H[j]) for i in range(6) for j in range(i+1,6))
def zeros_steps(a, k):
    a = a[:]; w = 0
    for r in range(k):
        if a[r] != 0: a[w], a[r] = a[r], a[w]; w += 1
    return a
Zr = [0,3,0,5,8,0,2]
assert zeros_steps(Zr, 7) == [3,5,8,2,0,0,0]
S3 = zeros_steps(Zr, 3); S4 = zeros_steps(Zr, 4)
def count_sort(a):
    c = collections.Counter(a); return [v for v in (0,1,2) for _ in range(c[v])]
assert count_sort([2,0,1,2,0,1,1]) == [0,0,1,1,1,2,2]
def desc_two(a, t):
    l, r = 0, len(a)-1
    while l < r:
        s = a[l]+a[r]
        if s == t: return (a[l], a[r])
        if s < t: r -= 1
        else: l += 1
asert = desc_two([9,7,5,4,2,1], 12); assert asert == (7,5)
S2 = [2,3,5,8,11,14,18]
assert two_ptr(S2, 22) == ((8, 14), 3 + 0) or two_ptr(S2, 22)[1] <= 6
assert sum(1 for i in range(7) for j in range(i+1,7) if S2[i]+S2[j]==22) == 1
_cost = lambda n: {'A': 1000*n, 'B': n*n, 'C': 50*n*math.log2(n)}
assert [min(_cost(n), key=_cost(n).get) for n in (100, 10000, 10**7)] == ['B', 'C', 'A']
assert 5000+7*16 == 5112 and (5064-5000)//16 == 4 and 5000+7*8 == 5056
import math as _m
_M=[lambda n:5*_m.log2(n)+20,lambda n:40*n+500,lambda n:3*n*_m.log2(n),lambda n:n*n/2+10*n]
_r=[f(2048)/f(1024) for f in _M]
assert _r[0]<1.1 and 1.9<_r[1]<2.1 and 2.1<_r[2]<2.3 and 3.8<_r[3]<4.1, _r
assert 1000+3*4==1012
SHIFT_DEL = 8 - 1 - 2
SH_INS_FRONT = 6

def bigo_ratio(n): return (2*n*n+10*n+100)/(n*n)
assert round(bigo_ratio(10**6), 2) == 2.0 and bigo_ratio(1) == 112

LOOK_S = [3,8,12,17,21,25,29,33,37,41,46,52,58,63,70]
LOOK_U = [41,12,63,29,3,70,37,25,58,8,46,17,52,21,33]
assert LOOK_S == sorted(LOOK_S) and sorted(LOOK_U) == LOOK_S and 37 in LOOK_S
def _bs_looks(a, t):
    lo, hi, c = 0, len(a)-1, 0
    while lo <= hi:
        m = (lo+hi)//2; c += 1
        if a[m] == t: return c
        if a[m] < t: lo = m+1
        else: hi = m-1
assert _bs_looks(LOOK_S, 37) == 4 and math.ceil(math.log2(len(LOOK_S)+1)) == 4
import math as _mm
_n = 100000
_U = lambda s_, i_, d_: s_*_n + i_ + d_*_n
_S = lambda s_, i_, d_: s_*_mm.log2(_n) + i_*_n + d_*_n
def _right(s_, i_, d_):
    u, v = _U(s_, i_, d_), _S(s_, i_, d_)
    return 'neither' if u > 1e8 and v > 1e8 else ('unsorted' if u <= v else 'sorted')
assert [_right(10**6,10,0), _right(10,10**6,0), _right(10**5,500,0), _right(10**6,10**6,0)] == ['sorted','unsorted','sorted','neither']
# ---------- course ----------
PARTS = []
def step(id, label, *blocks): return {"id": id, "label": label, "blocks": list(blocks)}
def soft(h, *p): return {"k": "soft", "h": h, "p": list(p)}
def sig(h, *p): return {"k": "sig", "h": h, "p": list(p)}   # signals card: its own look
def nxt(label, goto): return {"k": "next", "label": label, "goto": goto}
def part(id, topic, title, obj, *blocks, tag=None, steps=None, kind=None):
    PARTS.append({"id": id, "topic": topic, "title": title, "obj": obj, "blocks": list(blocks), "steps": steps, "tag": tag, "kind": kind})

TOPICS = {1:"Analysis of time complexity", 2:"Array: features and basic operations", 3:"Array and sorting, custom comparators",
 4:"Array and intervals", 5:"Two pointers: pairs and triplets", 6:"Special sort", 7:"Rearrange", 8:"Container with most water"}

# ===== Topic 1 =====
part("1.1", 1, "Order of growth", "Say which of two functions is bigger at a given N, and where the order flips.",
 steps=[
  step("learn", "Learn",
   {"k": "card", "h": "Why we need to analyse programs", "p": ["Two programs can both give the right answer. One finishes in a second. The other, on a bigger input, takes minutes, or never finishes. You cannot try every input size before you choose, and you cannot wait to find out in production.", "So we need a way to judge a program by how its work <b>grows</b> as the input grows, without running it. That is what analysing a program means."]},
   {"k": "card", "h": "Two programs", "p": ["Program A does about 1000 steps of work for every item in the input, so <b>1000 × N</b> in total. Program B does about N steps for every item, so <b>N × N = N²</b>.", "Which one is faster? Slide N and see."]},
   board("slider", goal="Drag N until the two programs do the same amount of work.", fns=[{"k": "1000N", "name": "Program A", "f": "1000 × N"}, {"k": "N2", "name": "Program B", "f": "N²"}]),
   {"k": "card", "h": "Count steps, not seconds", "p": ["A stopwatch measures your laptop, your language and whatever else was running. Counting steps measures the algorithm. So the question is always: <b>when the input gets bigger, how fast does the number of steps grow?</b> That is the order of growth.", "The 1000 in front of A only moved the flip point to N = 1000. After that, N² wins for good. At large N the shape of the growth decides who is faster."]},
   {"k": "card", "h": "What the steps mean in real time", "p": ["A computer does very roughly 10⁸ simple steps per second. Pick a size and see how long each growth family would take."]},
   board("growth", mode="budget", noask=True),
   {"k": "card", "h": "Each family is a growth pattern", "p": ["Ignore the exact numbers. What matters is what happens to the steps when the input doubles.", "From slowest-growing to fastest-growing: <b>1</b>, <b>log N</b>, <b>N</b>, <b>N log N</b>, <b>N²</b>, <b>N³</b>, <b>2^N</b>."]},
   {"k": "table", "plain": True, "head": ["Family", "When N doubles, the steps…", "Where you meet it"], "note": None, "rows": [
    ["1", "stay the same", "reading a[i]"],
    ["log N", "go up by one step", "halving the range: binary search"],
    ["N", "double", "one loop over the input"],
    ["N log N", "a bit more than double", "good sorting"],
    ["N²", "become 4 times bigger", "a loop inside a loop"],
    ["2^N", "are squared (explode)", "trying every subset"]]},
   soft("Say it in an interview", "“The input can be up to 10⁵, so I need roughly N log N or better. An N² solution is 10¹⁰ steps, which is over a minute, so I will not start with the nested loop.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("mystery", title="Name the growth family", intro=["Four mystery programs. You cannot see their code, only how many steps they take. Make N bigger and watch what the steps do, then name each one's family."],
     predict={"q": "A program takes <code>5N + 100</code> steps. What happens to the steps when N doubles?", "o": ["They barely change", "They roughly double", "They roughly quadruple"], "a": "They roughly double", "why": "At large N the 100 is nothing and the 5 is only a constant, so the steps follow N. Double N, double the steps. Now find the families of the mystery programs."}),
   {"k": "prompt", "h": "Want more mystery programs?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer with new mystery programs.", "text": P_VIZ("identifying the growth family of a hidden step-count formula", ["Several hidden formulas such as 5*log2(N)+20, 40*N+500, 3*N*log2(N), N^2/2+10*N. Add one that mixes two terms.", "Buttons to double N and to multiply N by ten, with a table showing steps and the ratio to the previous row.", "The learner names the family for each, and the page explains using the ratio they saw."], "nothing, the formulas are hidden")},
   nxt("Reference", "practice")),
  step("practice", "Reference",
   {"k": "card", "h": "The same families at real sizes", "p": ["Look at how far apart the families are at N = 10⁶. Reading a constraint on N is the first step of every problem."]},
   board("growth", mode="families", noask=True),
   {"k": "card", "h": "Turn it into a habit", "p": ["Before you code, read the constraint on N. About 10⁸ simple steps run in a second. N = 10⁵ allows N log N but not N². N = 20 allows even 2^N."]},
   read(("Analysis of algorithms (GeeksforGeeks), for a second explanation", g("analysis-of-algorithms"))),
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    order("Put these in order of growth, slowest first.", ["1", "log N", "N", "N log N", "N²"], "Constant, log, linear, N log N, quadratic. At N = 10⁶ they are 1, about 20, 10⁶, about 2×10⁷ and 10¹²."),
    mcq("A problem says N is up to 10⁵. Roughly how long does an N² solution take at 10⁸ steps per second?", "about 100 seconds", ["0.1 seconds", "10 seconds", "about 3 hours"], f"N² = 10¹⁰ steps, and 10¹⁰ / 10⁸ = {10**10//10**8} seconds."),
    mcq("When the input doubles, a program's steps become about 4 times bigger. Which family is it?", "N²", ["N", "N log N", "log N"], "Doubling N and getting ×4 is the signature of N²."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("order of growth of functions", "Say which of two functions is bigger at a given N, and where the order flips.", "Focus on the growth family of a formula or a loop at large N, not on arithmetic with small constants.")}
  )])
# ----- Topic 1 (1.2 to 1.5) data, generated by running code -----
import sys as _sys
def _linecounts(src, n):
    """Run src with n set and count how many times each line runs."""
    cnt = {}
    code = compile(src, "<p>", "exec")
    def tr(fr, ev, arg):
        if fr.f_code is code and ev == "line": cnt[fr.f_lineno] = cnt.get(fr.f_lineno, 0) + 1
        return tr
    g = {"n": n, "step": lambda: None}
    _sys.settrace(tr)
    try: exec(code, g)
    finally: _sys.settrace(None)
    return [cnt.get(i + 1, 0) for i in range(len(src.split("\n")))]
def _stepcount(src, n):
    c = [0]; g = {"n": n}
    def step(): c[0] += 1
    g["step"] = step; exec(src, g); return c[0]

# 1.2
SH_T = ["3N²", "100N", "7"]
def _sh(N): return [3*N*N, 100*N, 7]
SH_NOTES = {1: "At N = 1 the 100N term does almost all the work. Dropping it here would be badly wrong.",
            10: "At N = 10 the 100N term is still the biggest.",
            34: "Around N = 34, 3N² catches up with 100N.",
            1000: "At N = 1,000, 3N² is almost everything.",
            10**6: "At a million, the 100N term and the 7 are invisible. This is why 3N² + 100N + 7 is written <b>O(N²)</b>."}
SHARE = {"expr": "3N² + 100N + 7", "terms": SH_T, "rows": [{"n": N, "vals": _sh(N), "note": SH_NOTES[N]} for N in [1, 10, 34, 1000, 10**6]]}
assert _sh(1)[1] > _sh(1)[0] and _sh(10)[1] > _sh(10)[0] and abs(_sh(34)[0] - _sh(34)[1]) < 0.03 * _sh(34)[0] and _sh(1000)[0] / sum(_sh(1000)) > 0.96
CST = {"rows": [{"n": N, "a": 3*N*N, "b": N*N} for N in [10, 20, 40, 80, 160]]}
assert all(CST["rows"][i+1]["a"] == 4 * CST["rows"][i]["a"] for i in range(4))
assert 5*21*21 > 100*21 and 5*20*20 == 100*20  # 5N² passes 100N after N = 20
assert 2**30 > 1000*30**2 > 30**3
SIMP = [
 {"name": "100N + 5N² + 40", "terms": [{"c": "100", "v": "N"}, {"c": "5", "v": "N²", "top": True}, {"c": "", "v": "40"}], "ans": "N²", "why": "5N² passes 100N once N is over 20, and the 40 never grows."},
 {"name": "20N log N + 3N + 500", "terms": [{"c": "20", "v": "N log N", "top": True}, {"c": "3", "v": "N"}, {"c": "", "v": "500"}], "ans": "N log N", "why": "N log N grows faster than N, so it wins at large N. The 20 does not change its shape."},
 {"name": "1000N² + 2^N + N³", "terms": [{"c": "1000", "v": "N²"}, {"c": "", "v": "2^N", "top": True}, {"c": "", "v": "N³"}], "ans": "2^N", "why": "2^N beats every fixed power. At N = 30 it is already about 10⁹, more than 1000N² (9×10⁵) and N³ (2.7×10⁴). It had no constant to drop."},
 {"name": "½N² + ½N", "terms": [{"c": "½", "v": "N²", "top": True}, {"c": "½", "v": "N"}], "ans": "N²", "why": "This is N(N + 1)/2, the count of a loop inside a loop where the inner one runs up to i. You will meet it in 1.3."}]
assert sum(1 for e in SIMP for t in e["terms"] if t.get("top")) == len(SIMP)

# 1.3 line counter
LC_SPEC = [
 ("One loop", [LF("i", "n", LSTEP)], ""),
 ("Loop in a loop", [LF("i", "n", LF("j", "n", LSTEP))], ""),
 ("Triangle", [LF("i", "n", LF("j", "i", LSTEP))], "The inner loop runs 0, 1, 2, … n − 1 times: about n²/2 in total."),
 ("One after another", [LF("i", "n", LSTEP), LF("j", "n", LSTEP)], "Each loop runs n times, so both together run 2n times: still O(n)."),
 ("Halving", [LS("k", "n"), LW("k", LH("k"), LSTEP)], ""),
 ("Loop × halving", [LF("i", "n", LS("k", "n"), LW("k", LH("k"), LSTEP))], "")]
LC_NS = [8, 16, 1024, 2048]
def _lc(name, nodes, note):
    L = lsrc(nodes); pyl = [t for t, _ in L["py"]]; srcpy = "\n".join(pyl)
    inner = max(i for i, l in enumerate(pyl) if "step()" in l)
    counts = {}
    for n in LC_NS:
        c = _linecounts(srcpy, n)
        counts[n] = [c[i] if not pyl[i].lstrip().startswith(("for ", "while ")) else None for i in range(len(pyl))]
    return {"name": name, "lines": L, "counts": counts, "inner": inner, "note": note}
LC = [_lc(a, b, c) for a, b, c in LC_SPEC]
_L = {p["name"]: p for p in LC}
assert _L["One loop"]["counts"][1024][1] == 1024 and _L["Loop in a loop"]["counts"][2048][2] == 4 * 1024**2
assert _L["Triangle"]["counts"][1024][2] == 1024 * 1023 // 2 and _L["Halving"]["counts"][1024][3] == 10 and _L["Halving"]["counts"][2048][3] == 11
assert _L["Loop × halving"]["counts"][1024][4] == 10240
_chk = check_counts([b for _, b, _ in LC_SPEC], LC_NS)
for p, row in zip(LC, _chk):
    for n in LC_NS:
        tot = sum(p["counts"][n][i] for i, (t, _) in enumerate(p["lines"]["py"]) if "step()" in t)
        assert row[n] == (tot, tot), (p["name"], n, row[n], tot)

# 1.3 challenge: build a program
B_OUT = ["i runs n times", "i halves from n", "i runs 10 times"]
B_IN = ["no inner loop", "j runs n times", "j runs i times", "k halves from n", "j runs 5 times"]
def _outer(o, inner):
    return [[LF("i", "n", *inner)], [LS("i", "n"), LW("i", LH("i"), *inner)], [LF("i", "10", *inner)]][o]
def _inner(i):
    return [[LSTEP], [LF("j", "n", LSTEP)], [LF("j", "i", LSTEP)], [LS("k", "n"), LW("k", LH("k"), LSTEP)], [LF("j", "5", LSTEP)]][i]
_FAM = {(0,0):"n",(0,1):"n²",(0,2):"n²",(0,3):"n log n",(0,4):"n",(1,0):"log n",(1,1):"n log n",(1,2):"n",(1,3):"(log n)²",(1,4):"log n",(2,0):"1",(2,1):"n",(2,2):"1",(2,3):"log n",(2,4):"1"}
BCOMBO = {}; _BN = []
for (o, i), fam in _FAM.items():
    nodes = _outer(o, _inner(i)); _BN.append(nodes)
    s_ = ltext(nodes, "py"); c1, c2, c3 = (_stepcount(s_, n) for n in (1024, 2048, 4096))
    BCOMBO[f"{o},{i}"] = {"code": {l: ltext(nodes, l) for l in ("py", "java", "cpp")}, "c1": c1, "c2": c2, "fam": fam}
    if fam == "1": assert c1 == c2 == c3
    elif fam == "log n": assert c2 - c1 == c3 - c2 > 0 and c1 <= 100
    elif fam == "(log n)²": assert c1 == 100 and c2 == 121
    elif fam == "n": assert c2 - c1 == c3 - c2 or abs(c2 / c1 - 2) < 0.01
    elif fam == "n log n": assert c1 == 10 * 1024 and c2 == 11 * 2048
    elif fam == "n²": assert abs(c2 / c1 - 4) < 0.01
for nodes, row, v in zip(_BN, check_counts(_BN, [1024, 2048]), BCOMBO.values()):
    assert row[1024] == (v["c1"], v["c1"]) and row[2048] == (v["c2"], v["c2"]), (row, v["c1"], v["c2"])
BTARGETS = [
 {"name": "O(n log n)", "fam": "n log n", "goal": "Build a program whose <code>step()</code> runs <b>O(n log n)</b> times.", "tests": [{"k": "fam", "t": "step() runs O(n log n) times"}], "hint": "Put a loop that runs n times together with one that halves.", "why": "One loop runs n times and the other halves about log₂ n times, so n × log n. Doubling n gives a bit more than ×2 (×2.2 here)."},
 {"name": "O(n), nested", "fam": "n", "goal": "Build a program with <b>two nested loops</b> whose <code>step()</code> still runs only <b>O(n)</b> times.", "tests": [{"k": "fam", "t": "step() runs O(n) times"}, {"k": "nested", "t": "It has a loop inside a loop", "miss": "This is O(n), but with a single loop. Make it nested and still O(n)."}], "hint": "A loop that runs a fixed number of times (5 or 10) only multiplies by a constant. There is also a surprising one: an outer loop that halves i, with an inner loop that runs i times.", "why": "Nested loops multiply, but one of yours runs a fixed number of times or shrinks each round (n/2 + n/4 + … adds up to about n). Count the work, not the loops."},
 {"name": "O(log n)", "fam": "log n", "goal": "Build a program whose <code>step()</code> runs only <b>O(log n)</b> times, using <b>one loop</b>.", "tests": [{"k": "fam", "t": "step() runs O(log n) times"}, {"k": "single", "t": "It uses only one loop", "miss": "This is O(log n), but with two loops. It can be done with one."}], "hint": "Which loop reaches the end after about 10 rounds at n = 1,024 and 11 at n = 2,048?", "why": "Halving n reaches 1 after about log₂ n rounds. Doubling n adds just one more round."}]
assert any(v["fam"] == "n" and k.split(",")[1] != "0" for k, v in BCOMBO.items())

# 1.4 pointer that never resets
def _ptr_steps(a, k):
    n = len(a); j = 0; moves = 0
    out = [{"t": f"j starts at 0, outside the for loop. For each i, j moves forward while a[j] < a[i] + {k}.", "a": a[:], "p": {0: "i j"}, "cls": {}}]
    for i in range(n):
        before = j
        while j < n and a[j] < a[i] + k: j += 1; moves += 1
        moved = j - before
        p = {i: "i"}
        if j < n: p[j] = "i j" if j == i else "j"
        t = f"i = {i}, a[i] + {k} = {a[i] + k}. " + (("j is already at the end" if j == n else f"j does not move from index {j}") if not moved else f"j moves {moved} place{'s' if moved != 1 else ''}" + (" and reaches the end" if j == n else f" to index {j}")) + f". j moves so far: <b>{moves}</b>."
        if i == n - 1: t += f" <b>i ran {n} times and j moved {moves} times in total</b>: about 2n steps, so O(n), even with a loop inside a loop."
        out.append({"t": t, "a": a[:], "p": p, "cls": {x: "hi" for x in range(before, j)}})
    assert moves <= n
    return out
def _win_steps(a, t):
    n = len(a); i = 0; cur = 0; im = 0
    out = [{"t": f"Target t = {t}: the window from i to j must have a sum of at most {t}. j adds the next element; while the sum is over {t}, i drops elements from the left.", "a": a[:], "p": {0: "i j"}, "cls": {}}]
    for j in range(n):
        cur += a[j]; before = i
        while cur > t and i <= j: cur -= a[i]; i += 1; im += 1
        p = {j: "j"}
        if i <= j: p[i] = "i j" if i == j else "i"
        drop = i - before
        tx = f"j = {j} adds {a[j]}. " + (f"Sum was {cur + sum(a[before:i])}, over {t}, so i moves {drop} place{'s' if drop != 1 else ''}. " if drop else "") + f"Window sum {cur} (at most {t}). Moves so far: j {j + 1}, i {im}."
        if j == n - 1: tx += f" <b>j moved {n} times and i moved {im} times</b>. Each element is added once and dropped at most once, so two nested loops do about 2n steps: <b>O(n)</b>."
        out.append({"t": tx, "a": a[:], "p": p, "cls": {x: "hi" for x in range(i, j + 1)}})
    assert im <= n
    return out
PTR = [{"name": "Sliding window", "steps": _win_steps([2, 1, 3, 4, 1, 2, 3], 6)}]
FRONT_N = 10**5
assert FRONT_N * (FRONT_N - 1) // 2 > 4.9 * 10**9
SPOT = [
 {"name": "Remove duplicates", "goal": "<code>a</code> has n numbers. This keeps the first copy of each.", "lines": ["out = []", "for x in a:", "    if x not in out:", "        out.append(x)"], "key": 2,
  "notes": {0: "Making an empty list is O(1).", 1: "This loop runs n times. On its own that is O(n).", 3: "Adding at the end is O(1) on average."}, "opts": ["O(n)", "O(n log n)", "O(n²)"], "ans": "O(n²)",
  "cxwhy": "The membership check can scan up to n elements, and it runs n times.", "hint": "One line looks like a single step but walks through a whole list.",
  "why": "The membership check (<code>x not in out</code>, <code>out.contains(x)</code>, <code>find</code>) scans the list, up to n elements, and runs n times: <b>O(n²)</b>. A set makes each check O(1) on average. You will see that with hashing."},
 {"name": "Find in a loop", "goal": "<code>a</code> has n numbers. The loop looks up where 5 is, n times.", "lines": ["for i in range(n):", "    idx = a.index(5)"], "key": 1,
  "notes": {0: "This loop runs n times. On its own that is O(n)."}, "opts": ["O(n)", "O(n log n)", "O(n²)"], "ans": "O(n²)",
  "cxwhy": "Finding the index scans the array from the start, up to n elements, and it happens n times.", "hint": "How does the computer find where 5 is, without looking?",
  "why": "Finding an index (<code>index</code>, <code>indexOf</code>, <code>find</code>) scans the array, up to n elements, every time: n × n, <b>O(n²)</b>. Find it once before the loop."},
 {"name": "Function in a loop", "goal": "<code>show</code> prints an array. The loop calls it once per element.", "lines": ["def show(arr):", "    for x in arr:", "        print(x)", "for x in nums:", "    show(nums)"], "key": 4,
  "notes": {0: "This line only defines the function. Defining it costs nothing.", 1: "This loop is inside show. It runs n times each time show is called. How often is that?", 2: "Printing one value is O(1).", 3: "This loop runs n times."}, "opts": ["O(n)", "O(n log n)", "O(n²)"], "ans": "O(n²)",
  "cxwhy": "Each call to show walks all n elements, and it is called n times.", "hint": "A call to your own function costs whatever that function does.",
  "why": "The call looks like one step, but <code>show</code> walks all n elements. Called n times, that is <b>O(n²)</b>. A function call costs what its body costs."},
 {"name": "Three passes", "goal": "<code>a</code> has n numbers. The code adds them all up, three times.", "lines": ["for p in range(3):", "    for x in a:", "        total += x"], "key": 0,
  "notes": {1: "This loop runs n times, each time the outer loop runs. How many times is that?", 2: "Adding is O(1)."}, "ask": "Tap the line that keeps this O(n), even with a loop inside a loop.", "test": "You found the line that keeps it O(n)", "opts": ["O(n)", "O(n log n)", "O(n²)"], "ans": "O(n)",
  "cxwhy": "The outer loop runs 3 times, not n times: 3n steps.", "hint": "Which loop does not grow when n grows?",
  "why": "The outer loop runs exactly 3 times, whatever n is. 3 × n is <b>O(n)</b>. Nested loops are O(n²) only when both grow with n."},
 {"name": "Two loops, one pass", "goal": "<code>a</code> is sorted. For each i, j moves forward to the first value at least <code>a[i] + k</code>.", "lines": ["j = 0", "for i in range(n):", "    while j < n and a[j] < a[i] + k:", "        j += 1"], "key": 0,
  "notes": {1: "The outer loop runs n times.", 2: "This loop is nested. But how many times can it run in total?", 3: "Moving j forward happens at most n times over the whole program. Why? Look at where j starts."}, "ask": "Tap the line that keeps this O(n), even with a loop inside a loop.", "test": "You found the line that keeps it O(n)", "opts": ["O(n)", "O(n log n)", "O(n²)"], "ans": "O(n)",
  "cxwhy": "j only moves forward and never passes n, so the inner loop runs at most n times in total, not n times per i.", "hint": "Where is j set to 0? If that line were inside the for loop, j would restart every time.",
  "why": "Setting j to 0 happens outside the for loop, so j never goes back. It moves forward at most n times across the whole run: n for i plus n for j, <b>O(n)</b>."}]
_SPL = {'Remove duplicates': {'java': [['List<Integer> out = new ArrayList<>();', 0], ['for (int x : a) {', 1], ['    if (!out.contains(x))', 2], ['        out.add(x);', 3], ['}', None]], 'cpp': [['vector<int> out;', 0], ['for (int x : a) {', 1], ['    if (find(out.begin(), out.end(), x) == out.end())', 2], ['        out.push_back(x);', 3], ['}', None]]}, 'Two loops, one pass': {'java': [['int j = 0;', 0], ['for (int i = 0; i < n; i++) {', 1], ['    while (j < n && a[j] < a[i] + k)', 2], ['        j++;', 3], ['}', None]], 'cpp': [['int j = 0;', 0], ['for (int i = 0; i < n; i++) {', 1], ['    while (j < n && a[j] < a[i] + k)', 2], ['        j++;', 3], ['}', None]]}, 'Find in a loop': {'java': [['for (int i = 0; i < n; i++) {', 0], ['    int idx = list.indexOf(5);', 1], ['}', None]], 'cpp': [['for (int i = 0; i < n; i++) {', 0], ['    auto it = find(a.begin(), a.end(), 5);', 1], ['}', None]]}, 'Function in a loop': {'java': [['static void show(int[] arr) {', 0], ['    for (int x : arr)', 1], ['        System.out.println(x);', 2], ['}', None], ['for (int x : nums)', 3], ['    show(nums);', 4]], 'cpp': [['void show(const vector<int>& arr) {', 0], ['    for (int x : arr)', 1], ['        cout << x << "\\n";', 2], ['}', None], ['for (int x : nums)', 3], ['    show(nums);', 4]]}, 'Three passes': {'java': [['for (int p = 0; p < 3; p++)', 0], ['    for (int x : a)', 1], ['        total += x;', 2]], 'cpp': [['for (int p = 0; p < 3; p++)', 0], ['    for (int x : a)', 1], ['        total += x;', 2]]}}
for _p in SPOT:
    _p["lines"] = {"py": [[t, i] for i, t in enumerate(_p["lines"])], **_SPL[_p["name"]]}
    assert all(len(_p["lines"][l]) >= len(_p["lines"]["py"]) for l in ("java", "cpp"))
def _dup(a):
    out = []
    for x in a:
        if x not in out: out.append(x)
    return out
assert _dup([3, 1, 3, 2, 1]) == [3, 1, 2]

part("1.2", 1, "Big O and simplifying", "Reduce an expression to its class and name the class.",
 steps=[
  step("learn", "Learn",
   {"k": "card", "h": "From step counts to Big O", "p": ["In 1.1 you compared programs by their growth family. Real step counts are messier: a program might do <b>3N² + 100N + 7</b> steps. Big O keeps only the family: <b>O(N²)</b>.", "Throwing the rest away feels risky. Try a few sizes of N and see why it is safe."]},
   board("terms", title="Try it: which term matters?", share=SHARE, cst=CST),
   {"k": "card", "h": "The two rules", "p": ["<b>1. Keep only the fastest-growing term.</b> The others matter at small N, but at the sizes interviews care about they are a sliver.", "<b>2. Drop its constant.</b> 3N² and N² both grow ×4 when N doubles. The 3 changes the height, not the shape.", "Use the family order from 1.1, slowest first: <b>1, log N, N, N log N, N², N³, 2^N</b>."]},
   {"k": "card", "h": "Big O is a ceiling", "p": ["O(N²) means the work grows no faster than N², up to a constant. Quote the tightest ceiling you can show. A search that sometimes stops early is still O(N), because the worst case walks the whole array."]},
   soft("Say it in an interview", "“The loop does about 3n² + 100n steps. The n² term dominates for large n, so it is O(n²). With n up to 10⁵ that is about 10¹⁰ steps, too slow, so I need something better.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("simplify", title="Simplify it yourself", intro=["Strike out what Big O ignores, and leave just the class. Each of the four tabs has two tests."], exprs=SIMP),
   {"k": "prompt", "h": "Want other expressions?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer for your own step-count expressions.", "text": P_VIZ("why Big O keeps only the fastest-growing term of a step count and drops its constant", ["The learner types an expression in N, such as 3*N^2 + 100*N + 7 or 20*N*log2(N) + 500.", "A slider for N on a log scale from 1 to 10^7. One stacked bar shows each term's share of the total, with a table of each term's steps and share.", "Mark the N where the biggest term first passes the others, found by running a search, not by guessing. Name the resulting Big O class."], "the expression")},
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("At N = 10, which term of 3N² + 100N + 7 is biggest?", "100N", ["3N²", "7", "They are equal"], f"100N = {100*10} and 3N² = {3*10*10}. Lower terms can win at small N, which is why Big O is about large N."),
    mcq("Reduce 3N² + 5N + 7.", "O(N²)", ["O(N)", "O(3N²)", "O(N³)"], "Keep N², drop the 3."),
    mcq("Reduce 100N + N log N.", "O(N log N)", ["O(N)", "O(N²)", "O(100N)"], "N log N grows faster than N, so it wins."),
    mcq("Reduce 5000.", "O(1)", ["O(5000)", "O(N)"], "A constant does not depend on N."),
    mcq("Reduce 2^N + N¹⁰.", "O(2^N)", ["O(N¹⁰)", "O(N)"], "Exponentials beat any fixed power eventually (at N = 100 the gap is already astronomical)."),
    multi("Which of these are the same as O(N²)? Select all.", ["5N² + 3", "N² + N", "N(N − 1) / 2"], ["N² log N", "2^N"], "Each of the first three reduces to N². N² log N is bigger."),
    mcq("When N doubles, what happens to 3N²?", "It grows ×4", ["It grows ×6", "It grows ×2", "It grows ×12"], "3(2N)² = 12N² = 4 × 3N². The constant does not change the ×4."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("simplifying step counts to Big O", "Reduce an expression to its class and name the class.", "Include an expression where a lower term wins at small N, and one with an exponential.")}
  )])
part("1.3", 1, "Counting steps in code", "Give the Big O of a simple program and name the variable that grows.",
 steps=[
  step("learn", "Learn",
   {"k": "card", "h": "From code to a count", "p": ["In an interview you get code, not a formula. To find its Big O, count how many times the <b>innermost line</b> runs as n grows, then simplify like in 1.2."]},
   board("linecount", title="Try it: count the lines", progs=LC, ns=LC_NS, pairs=[[8, 16], [1024, 2048]]),
   {"k": "card", "h": "The rules you just saw", "p": ["<b>A loop inside a loop: multiply.</b> n × n = n². If the inner loop runs up to i, it is about n²/2, still O(n²).", "<b>One loop after another: add, then keep the bigger.</b> n + n = 2n, so O(n).", "<b>A loop that halves (or doubles) its variable: about log₂ n.</b> Doubling n adds just one round.", "The doubling test from 1.1 confirms it: ×2 is n, ×4 is n², +1 is log n, a bit over ×2 is n log n."]},
   {"k": "card", "h": "Name the variable that grows", "p": ["Say what n is before you answer. It is not always the length of the input. The work can grow with <b>two separate inputs</b>, with the <b>values</b> themselves, or with how many items meet a <b>condition</b>. And a loop over a fixed size, such as 26 letters, does not grow at all.", "Pick each case below, try the inputs, and see which number drives the steps."]},
   board("growvar", title="Try it: which variable grows?", items=GV_SIMPLE),
   {"k": "card", "h": "Two sizes, two letters", "p": ["If two things can grow, the answer keeps both: <b>O(n × m)</b> for n students and m subjects, about <b>O(N × M)</b> when each value M decides its own loop, <b>O(E × N)</b> when only the evens do extra work. Do not hide a second variable inside N, and do not count a fixed 26 as a variable."]},
   soft("Say it in an interview", "“The outer loop runs n times and the inner loop halves, so about log n each time. That is O(n log n), where n is the length of the array.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("build", title="Build a program for a target", intro=["Pick an outer and an inner loop. The app runs your program at n = 1,024 and n = 2,048. Work out its class from the counts, then press Check."], outer=B_OUT, inner=B_IN, combo=BCOMBO, targets=BTARGETS),
   {"k": "prompt", "h": "Want other loops?", "blurb": "Copy this prompt into your favourite AI chat to get a step counter for your own loops.", "text": P_VIZ("counting how many times each line of a loop runs, to find its Big O", ["The learner pastes a short Python function with loops and a step() call.", "Run it with real code for n = 8, 16, 1024 and 2048, and show how many times each line ran next to the line.", "Show the ratio when n doubles and name the class it points to (×1 constant, +1 log n, ×2 n, a bit over ×2 n log n, ×4 n²)."], "the code")},
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("What is the time complexity?", "O(n²)", ["O(n)", "O(n³)", "O(n log n)"], "Outer n times inner n: n × n.", code="for i in range(n):\n    for j in range(n):\n        total += 1"),
    mcq("What is the time complexity?", "O(n)", ["O(n²)", "O(log n)", "O(1)"], "The loops run one after another: n + n = 2n, which is O(n).", code="for i in range(n):\n    total += i\nfor j in range(n):\n    total += j"),
    mcq("What is the time complexity?", "O(log n)", ["O(n)", "O(n log n)", "O(1)"], f"n halves each time, so it takes about log₂ n steps (n = 1024 gives {steps_half(1024)}).", code="while n > 1:\n    n //= 2"),
    mcq("What is the time complexity?", "O(n²)", ["O(n)", "O(n log n)", "O(2n)"], f"The inner loop runs 0, 1, 2, … n − 1 times: n(n − 1)/2 (n = 1024 gives {1024*1023//2:,}). Half of n², still O(n²).", code="for i in range(n):\n    for j in range(i):\n        total += 1"),
    mcq("A function receives a list of n words, each at most m characters long, and prints every character. Time complexity?", "O(n · m)", ["O(n)", "O(m)", "O(n + m)"], "There are n words and up to m characters in each: n × m. Naming both variables is the point.", code="for w in words:\n    for ch in w:\n        print(ch)"),
    mcq("<code>grid</code> has r rows and c columns. Time complexity?", "O(r × c)", ["O(r)", "O(r²)", "O(r + c)"], "Every row is walked, and every cell in it: r × c. Two sizes, two letters.", code="for row in grid:\n    for cell in row:\n        total += cell"),
    mcq("<code>a</code> has n numbers, and k of them are negative. Time complexity?", "O(k × n)", ["O(n²)", "O(n)", "O(k)"], "Only the k negative numbers start the inner loop of n steps. If every number could be negative, the worst case is O(n²), but k is what drives it.", code="for x in a:\n    if x < 0:\n        for y in a:\n            total += 1"),
    mcq("<code>a</code> has n numbers. Which variable grows?", "Only n: the 10 is fixed", ["n and 10: O(10 × n²)", "Nothing grows: O(1)", "n twice: O(n²)"], "The outer loop runs 10 times whatever the input is. 10 × n is O(n).", code="for d in range(10):\n    for x in a:\n        total += x"),
    mcq("A loop prints x stars for each number x in <code>a</code>. <code>a</code> = [5, 1000000, 3]. Roughly how many stars?", f"{5 + 10**6 + 3:,}", ["3", "9", "3 × 3"], "Each number decides how long its own loop runs. Three numbers, but about a million steps: the values matter, not just the length."),
    mcq("A loop counts the letters of a string of length N into an array of 26, then prints the 26 counts. Time complexity?", "O(N)", ["O(N × 26)", "O(26)", "O(N²)"], "Counting is N steps. Printing is always 26, a constant. N + 26 is O(N)."),
    mcq("Doubling n takes a program from 10,240 steps to 22,528. Which class fits?", "O(n log n)", ["O(n)", "O(n²)", "O(log n)"], f"The ratio is {22528/10240:.1f}: a bit more than ×2. That is n log n (1,024 × 10, then 2,048 × 11)."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("finding the Big O of loops by counting how often the innermost line runs", "Give the Big O of a simple program and name the variable that grows.", "Include a triangle loop, a halving loop, and a function with two input sizes.")}
  )])
part("1.4", 1, "Deceptive code and hidden costs", "Analyse a program by what it does, not by counting loops.",
 steps=[
  step("learn", "Learn",
   {"k": "card", "h": "When counting loops lies", "p": ["Counting loops (1.3) works for plain loops. It goes wrong in three ways: one loop does a triangle of work, two nested loops do only a straight line of work, or a single line hides a whole loop. In each case, ask what the code <b>does</b>: how many times can the innermost work happen in total?", "You have already met one: a loop whose variable halves looks like n steps but is only log n."]},
   board("foo", code=code3("def foo(n):\n    i = j = 0\n    while i < n:\n        print(i, j)\n        if j < i:\n            j += 1\n        else:\n            i += 1\n            j = 0")),
   {"k": "card", "h": "Two loops, but O(n)", "p": ["Now the opposite: a loop inside a loop that is only O(n). This code counts the runs of equal neighbours in [3, 3, 1, 1, 1, 2, 2]. The inner loop walks over one run, and the outer loop jumps past it. Nothing is visited twice.", "Also: nested loops are only O(n²) when <b>both</b> grow with n. An outer loop that runs 3 times around a loop of n is just 3n, O(n)."]},
   {"k": "code", "langs": SIMPLE_CODE["runs"], "cap": None},
   board("steps", title="Try it: two loops, one pass", scen=RUNS),
   {"k": "card", "h": "One line, a hidden loop", "p": ["Library calls look like one step but often walk a whole list. Inside a loop, that turns O(n) into O(n²). Inserting at the front of a list 10⁵ times shifts about 5×10⁹ elements in total. Know these costs:"]},
   {"k": "langtable", "rows": [
    ["Is x in the list? O(n)", "x in a", "list.contains(x)", "find(v.begin(), v.end(), x)"],
    ["Insert at the front: O(n)", "a.insert(0, x)", "list.add(0, x)", "v.insert(v.begin(), x)"],
    ["Remove from the front: O(n)", "a.pop(0)", "list.remove(0)", "v.erase(v.begin())"],
    ["Find the index of x: O(n)", "a.index(x)", "list.indexOf(x)", "find(v.begin(), v.end(), x)"],
    ["Remove x by value: O(n)", "a.remove(x)", "list.remove(Integer.valueOf(x))", "v.erase(find(v.begin(), v.end(), x))"],
    ["Largest value: O(n)", "max(a)", "Collections.max(list)", "*max_element(v.begin(), v.end())"],
    ["Copy a list: O(n)", "a[:] or list(a)", "new ArrayList<>(list)", "vector<int> b = v;"],
    ["Sort: O(n log n)", "a.sort() or sorted(a)", "Collections.sort(list)", "sort(v.begin(), v.end())"],
    ["Read a[i], add at the end: O(1)", "a[i], a.append(x)", "list.get(i), list.add(x)", "v[i], v.push_back(x)"]], "note": "Adding at the end is O(1) on average. A function you write yourself counts too: calling an O(n) function inside a loop of n is O(n²)."},
   {"k": "card", "h": "You will meet these later", "p": ["Some deceptive loops use tools from later topics. For now, just know the pattern exists. Part <b>1.6 (advanced)</b> walks through each one with code, along with the sliding window, building strings, and more growth variables, once you have met the tools they use."]},
   {"k": "table", "plain": True, "head": ["Code that", "Looks like", "Really is"], "note": None, "rows": [
    ["Builds all subsets: for each item, loop over the subsets so far", "O(n²)", "O(2ⁿ): the list doubles each round"],
    ["Radix sort: a loop over digits, inner loops over n", "O(n²)", "O(n × digits), digits ≈ log(max)"],
    ["Next greater element, circular: loop to 2n, inner while pops a stack", "O(n²)", "O(n): each index is pushed and popped once"],
    ["Pops a heap until empty", "O(n)", "O(n log n): each pop is O(log n)"],
    ["Sliding window: a while loop inside a for loop", "O(n²)", "O(n): each element enters and leaves once"],
    ["Builds a string with s = s + w in a loop", "O(n)", "O(n²) in Python and Java: s is copied every time"]]},
   soft("Say it in an interview", "“It looks like one loop, but the membership check scans a list, so it is O(n²). I’ll use a hash set instead (set, HashSet, unordered_set), which makes each check O(1) on average and the whole thing O(n).”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("spot", title="Find the real cost", intro=["For each program, tap the line that decides the cost, pick the real time complexity, and press Check. Each of the five tabs has two tests."], progs=SPOT),
   {"k": "prompt", "h": "Want other programs?", "blurb": "Copy this prompt into your favourite AI chat to get more deceptive programs to analyse.", "text": P_VIZ("finding the hidden cost in code that looks cheaper or more expensive than it is", ["Show one short program at a time: some with a library call that hides a loop (in, insert(0, x), max, string concatenation), some with nested loops that only do O(n) work because an index never resets.", "The learner taps the line that decides the cost and picks the time complexity.", "Then run the program for n = 1,000 and 2,000, count the real operations, and show the ratio to confirm the answer."], "the kind of program")},
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("What is the time complexity of this loop? The inner pointer j is never reset.", "O(n)", ["O(n²)", "O(n log n)", "O(1)"], "j only moves forward and never goes past n, so across the whole run the inner body executes at most n times. Total about 2n.", code="j = 0\nfor i in range(n):\n    while j < n and a[j] < a[i] + k:\n        j += 1"),
    mcq("What is the time complexity?", "O(n²)", ["O(n)", "O(n log n)"], "Each insert at the front shifts every element already there, so the k-th call costs about k. Sum is about n²/2.", code="for x in data:\n    out.insert(0, x)"),
    mcq("A loop runs i from 0 to n − 1. Inside, it finds the maximum of the whole array (<code>max(a)</code>, <code>Arrays.stream(a).max()</code>, <code>*max_element(...)</code>). Time complexity?", "O(n²)", ["O(n)", "O(1)"], "max(a) is a hidden loop of length n, run n times."),
    mcq("This loop counts runs of equal neighbours. Time complexity?", "O(n)", ["O(n²)", "O(n log n)", "O(1)"], "j walks over each element exactly once in total, and i only jumps to where j stopped. A loop inside a loop, but n steps.", code=SIMPLE_CODE["runs"]),
    mcq("Number of lines printed by <code>foo(5)</code>?", str(len(foo(5))), ["5", "10", "25"], "Rows 0 to 4 print 1 to 5 pairs: 1 + 2 + 3 + 4 + 5 = 15. One while loop, O(n²) work.", code="def foo(n):\n    i = j = 0\n    while i < n:\n        print(i, j)\n        if j < i:\n            j += 1\n        else:\n            i += 1\n            j = 0"),
    mcq("What is the time complexity?", "O(n²)", ["O(n)", "O(n log n)", "O(1)"], "Each removal from the front shifts every remaining element: (n − 1) + (n − 2) + … ≈ n²/2.", code="while nums:\n    nums.remove(nums[0])"),
    mcq("<code>a</code> has n items and <code>b</code> has m items (a list). Time complexity?", "O(n · m)", ["O(n)", "O(n + m)", "O(m)"], "<code>x in b</code> scans up to m items, n times. Two sizes, two letters.", code="for x in a:\n    if x in b:\n        print(x)"),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("deceptive loops and library calls that hide a loop", "Analyse a program by what it does, not by counting loops.", "Include one nested loop that is only O(n), and one single loop that is O(n²) because of a library call.")}
  )])
part("1.5", 1, "Space complexity", "Say how much extra memory code uses and which variable drives it.",
 steps=[
  step("learn", "Learn",
   {"k": "card", "h": "Memory, counted the same way", "p": ["Time complexity counts steps. <b>Space complexity</b> counts extra memory the same way: as the input grows, how many extra boxes does the code ask for?", "The input itself does not count. Only what the code adds: new lists, copies, and the call stack."]},
   {"k": "card", "h": "Two ways to reverse an array", "p": ["Reverse an array <b>in place</b> by swapping the first and last elements and moving inward: that needs only two indexes and a temp, whatever the size of the array: <b>O(1)</b> extra. Building a reversed copy (<code>a[::-1]</code> in Python, a new array filled from the back in Java, <code>vector&lt;int&gt;(a.rbegin(), a.rend())</code> in C++) needs a whole new array: <b>O(n)</b> extra. You will write both in Topic 2."]},
   {"k": "table", "plain": True, "head": ["Code", "Extra memory", "Space"], "note": None, "rows": [
    ["Reverse by swapping the ends", "a few variables", "O(1)"],
    ["A reversed copy, a copy, a slice", "a new array of about n", "O(n)"],
    ["All pairs: [(x, y) for x in a for y in a]", "n² pairs", "O(n²)"],
    ["Copy of an n × m grid", "n · m boxes", "O(n · m)"],
    ["A function that calls itself n deep", "one frame per waiting call", "O(n)"]]},
   {"k": "card", "h": "Two traps", "p": ["<b>Slices copy.</b> <code>a[1:]</code> in Python, <code>Arrays.copyOfRange</code> in Java and <code>vector&lt;int&gt; b(a.begin() + 1, a.end())</code> in C++ look free, but each builds a new array of n − 1 elements.", "<b>Recursion uses memory.</b> Each call that is still waiting keeps a frame on the call stack, so recursion n deep is O(n) space even with no lists at all."]},
   {"k": "card", "h": "Give both", "p": ["A faster solution often uses more memory, so interviewers want both numbers. Say them together: “O(n) time and O(1) extra space.”"]},
   soft("Say it in an interview", "“This is O(n) time. For space, I only use two indexes and a temp variable, so it is O(1) extra, not counting the input.”"),
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("Extra space used?", "O(1)", ["O(n)", "O(n²)"], "A few integer variables, however large the array is.", code="def rev(a):\n    i, j = 0, len(a) - 1\n    while i < j:\n        a[i], a[j] = a[j], a[i]\n        i += 1; j -= 1"),
    mcq("Extra space used?", "O(n)", ["O(1)", "O(n²)"], "A whole new list of the same length.", code="def rev(a):\n    return a[::-1]"),
    mcq("Extra space used?", "O(n²)", ["O(n)", "O(1)"], "n × n pairs are stored.", code="pairs = [(x, y) for x in a for y in a]"),
    mcq("Extra space used by this function for a given n?", "O(n)", ["O(1)", "O(log n)", "O(n²)"], "No lists, but the calls wait on each other: n frames on the call stack at the deepest point.", code="def count_down(n):\n    if n == 0:\n        return\n    count_down(n - 1)"),
    mcq("A function copies an n × m grid and returns the copy. Extra space?", "O(n · m)", ["O(n)", "O(m)", "O(n + m)"], "Every one of the n · m cells is copied. Two sizes, two letters."),
    mcq("Extra space used?", "O(n)", ["O(1)", "O(n²)", "O(log n)"], "Copying from index 1 to the end (a[1:] in Python, copyOfRange in Java, a new vector in C++) builds a new array of n − 1 elements, even though it looks like one step.", code="def rest(a):\n    return sum(a[1:])"),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("space complexity: extra memory used by code", "Say how much extra memory code uses and which variable drives it.", "Include a slice, a recursive function, and a function with two input sizes.")}
  )], tag="new objective")

part("1.6", 1, "Deceptive code (advanced)", "Name the growth variable and the real cost of harder code: sets, sliding windows, strings, subsets, digits, stacks and heaps.",
 steps=[
  step("learn", "Learn",
   {"k": "card", "h": "Come back to this part later", "p": ["This part finishes 1.3 and 1.4 with examples that use tools you may not know yet. Do it once you have met them:", "<b>Unique values:</b> a set. <b>Target amount:</b> nothing new; it is a dynamic-programming loop, but you only count it. <b>Sliding window:</b> two pointers (Topic 5). <b>Building strings:</b> strings in your language. <b>Subsets:</b> lists of lists. <b>Radix sort:</b> counting sort (the “Largest value” example below). <b>Next greater element:</b> a stack. <b>Heap pops:</b> a heap or priority queue.", "You do not need to write any of them here. The goal is to name what grows and count the real cost."]},
   {"k": "card", "h": "More growth variables", "p": ["Three more cases where n is not the length of the input: the largest value, the number of distinct values, and a target amount."]},
   board("growvar", title="Try it: which variable grows?", items=GV_ADV),
   {"k": "card", "h": "Sliding window: two loops, one pass", "p": ["Another loop inside a loop that is only O(n). Here is the job: for each position j, find the longest stretch ending at j whose sum is at most a <b>target t</b>. Below, a = [2, 1, 3, 4, 1, 2, 3] and t = 6.", "This is a <b>sliding window</b>: j moves right to add an element, and while the sum is over t, i moves right to drop elements from the left. Neither ever moves back. Watch the totals."]},
   {"k": "code", "langs": {"py": "# a: the numbers, t: the target sum (here 6)\ni = cur = 0\nfor j in range(n):\n    cur += a[j]\n    while cur > t and i <= j:\n        cur -= a[i]\n        i += 1", "java": "// a: the numbers, t: the target sum (here 6)\nint i = 0, cur = 0;\nfor (int j = 0; j < n; j++) {\n    cur += a[j];\n    while (cur > t && i <= j) {\n        cur -= a[i];\n        i++;\n    }\n}", "cpp": "// a: the numbers, t: the target sum (here 6)\nint i = 0, cur = 0;\nfor (int j = 0; j < n; j++) {\n    cur += a[j];\n    while (cur > t && i <= j) {\n        cur -= a[i];\n        i++;\n    }\n}"}, "cap": None},
   board("steps", title="Try it: two loops, one pass", scen=PTR),
   {"k": "card", "h": "Building strings", "p": ["Adding to a string in a loop costs different amounts in different languages:"]},
   {"k": "table", "plain": True, "head": ["Language", "Slow: O(n²) in total", "Fast: O(n) in total"], "note": None, "rows": [
    ["Python", "s = s + w (often optimised, not guaranteed)", "''.join(parts)"],
    ["Java", "s = s + w or s += w", "StringBuilder"],
    ["C++", "s = s + w", "s += w"]]},
   {"k": "card", "h": "Four more deceptive loops", "p": ["Ask how many times the innermost work can happen <b>in total</b>, not how many loops there are."]},
   board("growvar", title="Try it: what does each really cost?", items=ADV),
   {"k": "table", "plain": True, "head": ["Code", "Looks like", "Really is", "Why"], "note": None, "rows": [
    ["Subsets", "O(n²)", "O(2ⁿ)", "the inner list doubles every round"],
    ["Radix sort", "O(n²)", "O(n × d)", "the outer loop runs once per digit"],
    ["Next greater, circular", "O(n²)", "O(n)", "each index is pushed and popped once"],
    ["Heap pops", "O(n)", "O(n log n)", "each pop fixes the heap in log n steps"],
    ["Sliding window", "O(n²)", "O(n)", "each element enters and leaves once"],
    ["s = s + w in a loop", "O(n)", "O(n²)", "s is copied every time (Python, Java)"]]},
   soft("Say it in an interview", "“The while loop is nested, but every index is pushed once and popped at most once, so across the whole run it does at most n pops. Total O(n).”"),
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("In a sliding window, j moves right n times. i only moves right and never passes j. At most how many times can i move in total?", "n", ["n²", "n / 2", "log n"], "i starts at 0 and can never pass the end, so it moves at most n times over the whole run. Together with j that is about 2n steps: O(n)."),
    mcq("In C++, a loop does <code>s += ch</code> for n characters. Time complexity?", "O(n)", ["O(n²)", "O(n log n)", "O(1)"], "In C++, += appends in place; the string grows its buffer by doubling, so each append is O(1) on average. Only <code>s = s + ch</code> copies the whole string each time, which would be O(n²). Java’s String += does copy."),
    mcq("Counting sort on N numbers whose largest value is M. Time complexity?", "O(N + M)", ["O(N)", "O(M)", "O(N × M)"], "One loop over the N numbers to count them, one loop from 0 to M to write them out."),
    mcq("The coin loop runs with 3 coins and amount A = 10⁶. Which number drives the work?", "The amount A", ["The 3 coins", "Neither, it is O(1)"], "The inner loop runs up to A times for each coin: about 3 × 10⁶ steps. O(C × A)."),
    mcq("The subsets code runs on 20 items. About how many inner steps?", f"{2**20 - 1:,}", ["400", "20", "190"], "The list doubles every round: 2²⁰ − 1. Two loops, but not n²."),
    mcq("Radix sort on n = 10⁶ numbers, all below 1,000. How many rounds of the outer loop?", "3", ["10⁶", "1,000", "20"], "One round per digit of the largest value: 999 has 3 digits. Total about 3 × 2n element steps, O(n × d)."),
    mcq("Next greater element on a circular array of n numbers. At most how many pops in total?", "n", ["2n²", "n²", "log n"], "Each index is pushed once, so it can be popped at most once. The outer loop runs 2n times, the pops add at most n: O(n)."),
    mcq("You pop every element from a heap of n items. Time complexity?", "O(n log n)", ["O(n)", "O(log n)", "O(n²)"], "n pops, each walking down up to log₂ n levels to fix the heap."),
    mcq("Which of these loops is O(n) even though it has a loop inside a loop?", "Next greater element with a stack", ["Building all subsets", "Two loops over the whole array", "Radix sort with numbers up to n²"], "Each index enters and leaves the stack once. Radix sort with values up to n² has about 2 log₁₀ n digits, so it is O(n log n)."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("advanced deceptive loops: subsets, radix sort, a monotonic stack, and heap pops", "Spot the real cost of loops that use subsets, digits, a stack or a heap.", "Include one loop that looks O(n²) but is O(n), and one that looks small but grows as 2^n.")}
  )], tag="advanced: come back later")
part("1.q", 1, "Topic 1 quiz", "Mixed check across Topic 1.", quiz(
  mcq("Which grows faster as N gets large: 50·N log N or N²?", "N²", ["50·N log N", "They grow the same"], "N² overtakes any constant multiple of N log N eventually."),
  mcq("Reduce 4N + 3N log N + 20.", "O(N log N)", ["O(N)", "O(N²)", "O(4N)"], "The N log N term dominates."),
  mcq("Time complexity?", "O(n log n)", ["O(n)", "O(n²)", "O(log n)"], "The outer loop runs n times; the inner halves, giving log n.", code="for i in range(n):\n    k = n\n    while k > 1:\n        k //= 2"),
  mcq("Extra space of a function that makes a copy of its input and sorts the copy?", "O(n)", ["O(1)", "O(n log n)"], "The copy is n elements."),
  mcq("Number of lines printed by this code for n = 4?", str(len(foo(4))), [str(len(foo(4))+3), "4", "16"], "The pairs walk a triangle: 1 + 2 + 3 + 4.", code="i = j = 0\nwhile i < n:\n    print(i, j)\n    if j < i: j += 1\n    else: i += 1; j = 0"),
  multi("Which statements are true? Select all.", ["Big O ignores constant factors", "A function can be O(n²) and also O(n³)"], ["O(n) is always faster than O(n²) at every input size", "log n grows faster than n"], "O(n) wins only for large enough n. And O(n²) is an upper bound, so it also satisfies O(n³)."),
))

# ===== Topic 2 =====
part("2.1", 2, "Array basics", "Name array terms and structure, state the advantages, and know the library methods.",
 steps=[
  step("learn", "Learn",
   {"k": "card", "h": "What an array is for", "p": ["Five students' marks, a week of temperatures, the prices on a page: a <b>list of the same kind of thing</b>. Instead of five separate variables you keep one name, <code>marks</code>, with numbered boxes inside.", "An array stores them in a row, side by side in memory, every box the same size."]},
   {"k": "card", "h": "Reading a box by its number", "p": ["Each box has a number called its <b>index</b>. Indexes start at <b>0</b>: the first box is <code>marks[0]</code>. Try reading boxes, including one that does not exist."]},
   board("idx", var="marks", arr=[72,85,90,64,78], goal="Find the index of 90, and the biggest index that works."),
   {"k": "card", "h": "Why it starts at 0", "p": ["The index is how many boxes you skip from the start. The first box needs no skipping, so its index is 0. In an array of n boxes the last index is <b>n − 1</b>."]},
   {"k": "card", "h": "Words you will see everywhere", "p": ["<b>Element</b>: the value in a box. <b>Index</b>: its number. <b>Length</b>: how many boxes. <b>Contiguous</b>: the boxes sit next to each other with no gaps. <b>Same type</b>: every box holds the same kind of item, so every box is the same size."]},
   {"k": "card", "h": "Under the hood: how it finds a box", "p": ["The computer does not search. If it knows where the array starts and how big each box is, it calculates: <b>address = start + index × size</b>. Tap a box, then switch the element size."]},
   board("array", mode="addr", noask=True),
   {"k": "card", "h": "Why this design is useful", "p": ["That one calculation takes the same time for 10 elements or 10 million: <b>O(1)</b>, called random access.", "Neighbours sit next to each other, so when the CPU loads one element it also pulls in its neighbours (the cache), which makes loops fast. There is also no extra memory for links between elements.", "The price: boxes are packed tight, so the size is fixed and making room in the middle means moving things. That is the next part."]},
   soft("Say it in an interview", "“An array stores same-type elements contiguously, so a[i] is one address calculation, O(1). Insert and delete in the middle are O(n) because elements have to shift.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("tasks", title="Find the right box", arr=[72,85,90,64,78], intro=["<code>marks = [72, 85, 90, 64, 78]</code>. Pass all three tests."], hint="Indexes start at 0, so the first box is index 0. The last of n boxes is index n − 1.",
     tasks=[{"type": "choice", "q": "Read the mark of the <b>third</b> student. Which index?", "opts": ["1", "2", "3"], "a": "2", "hl": 2, "ok": "Index 2. The first student is index 0, so the third has two boxes before it.", "wrong": {"3": "That is the fourth box. The first student is index 0, so the third is index 2."}, "generic": "Count from 0: first is index 0."},
            {"type": "choice", "q": "Which index is the <b>last</b> box?", "opts": ["4", "5", "6"], "a": "4", "hl": 4, "ok": "Index 4. Five boxes are numbered 0 to 4, so the last index is length − 1.", "wrong": {"5": "There is no box 5 here. Five boxes are numbered 0 to 4."}, "generic": "Count the boxes, then remember the first one is 0."},
            {"type": "choice", "grow": 88, "q": "Press <b>Add a student</b>. The array now has 6 boxes. Which index is the last box now?", "opts": ["4", "5", "6"], "a": "5", "hl": 5, "ok": "Index 5. The last index follows the length: always length − 1.", "wrong": {"4": "That was the last box before the array grew.", "6": "Six boxes are numbered 0 to 5."}, "generic": "Press Add a student first, then count."}]),
   {"k": "prompt", "h": "Want other arrays?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer where you build your own array.", "text": P_VIZ("how an array stores a list of same-type items and how indexing works", ["The learner types a list of values and sees them as numbered boxes starting from 0.", "A box picker for a[i], including an out-of-range index and the error each language gives.", "A second view with memory addresses for a chosen element size, showing start + index x size."], "the list of values and the element size")},
   nxt("Reference", "practice")),
  step("practice", "Reference",
   {"k": "card", "h": "The methods you will actually use", "p": ["In interviews you mostly use a resizable array: Python's list, Java's ArrayList and C++'s vector. (Java's plain <code>int[]</code> and C++'s plain array have a fixed size.)"]},
   {"k": "langtable", "rows": [
    ["Length", "len(a)", "list.size()", "v.size()"],
    ["Add at end", "a.append(x)", "list.add(x)", "v.push_back(x)"],
    ["Remove last", "a.pop()", "list.remove(list.size() - 1)", "v.pop_back()"],
    ["Insert at index i", "a.insert(i, x)", "list.add(i, x)", "v.insert(v.begin() + i, x)"],
    ["Delete at index i", "del a[i]", "list.remove(i)", "v.erase(v.begin() + i)"],
    ["Find a value", "a.index(x)  # or: x in a", "list.indexOf(x)", "find(v.begin(), v.end(), x)"],
    ["Sort", "a.sort()", "Collections.sort(list)", "sort(v.begin(), v.end())"],
    ["Reverse", "a.reverse()", "Collections.reverse(list)", "reverse(v.begin(), v.end())"]],
    "note": "Careful in Java: on a List of Integer, list.remove(i) removes by index. To remove a value, use list.remove(Integer.valueOf(x))."},
   read(("Array data structure (GeeksforGeeks)", g("array-data-structure")), ("Array Basics (your deck)", "https://docs.google.com/presentation/d/17oiqSzY0xbwet55UWxooBKtIsgyjEy5oqwncFAh-m_w"), ("Library method flash cards", "https://drive.google.com/drive/folders/1djgnuWOSY5N9RLkT-33jVpLyVUiAlvFZ")),
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("Which of these belongs in one array?", "Five students' marks", ["One student's name, age and mark", "Some prices and some city names"], "An array holds the same kind of item in every box, so every box is the same size. Mixed information about one thing belongs in a record or object."),
    mcq("An array has 8 elements. What are the valid indexes?", "0 to 7", ["1 to 8", "0 to 8", "1 to 7"], "Indexes start at 0, so the last is length − 1 = 7."),
    mcq("<code>marks</code> has 5 elements. What happens if you read <code>marks[5]</code>?", "Error: there is no box 5", ["It returns the last mark", "It returns 0"], "Boxes are numbered 0 to 4. Python and Java stop with an error. C++ does not check and reads whatever is in memory, which is worse."),
    mcq("<code>marks</code> starts at address 1000 and each int takes 4 bytes. What is the address of <code>marks[3]</code>?", str(1000+3*4), ["1003", "1016", "1004"], f"1000 + 3 × 4 = {1000+3*4}. Index × size, added to the start."),
    mcq("Why is reading a[i] O(1)?", "The address is computed directly from the index", ["The array is searched from the start", "Arrays are always sorted"], "Start + index × size is one calculation, regardless of array length."),
    mcq("Which of these is NOT an advantage of an array?", "Cheap insertion in the middle", ["Constant-time access by index", "Good cache behaviour when scanning"], "Inserting in the middle shifts everything after it, so it costs O(n)."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("array basics: what an array is for, zero-based indexing, out-of-range access and the advantages of contiguous memory", "Name array terms and structure, state the advantages, and know the library methods.", "Include index questions on small arrays, one out-of-range question, and one question on address calculation.")}
  )])
part("2.2", 2, "Search, insert and delete", "Say how sorted and unsorted arrays differ for each operation, and give the complexity.",
 steps=[
  step("learn", "Learn",
   {"k": "card", "h": "Why the cost of each operation matters", "p": ["An array is packed tight. That makes reading by index instant, but it changes what searching, inserting and deleting cost. If you know those costs, you know when an array is the right tool and when it is not.", "Start with searching: finding a value in an array."]},
   board("looktoy", target=37, unsorted=LOOK_U, sorted=LOOK_S),
   {"k": "card", "h": "Search: sorted order lets one look cross out many boxes", "p": ["In an <b>unsorted</b> array, a look at one box tells you nothing about the others, so in the worst case you look at all n of them: <b>O(n)</b>.", "In a <b>sorted</b> array, one look can rule out half the boxes. Halve again, and again: <b>O(log n)</b>. This is binary search. For a million numbers that is at most 20 looks."]},
   {"k": "card", "h": "Insert and delete: the cost is shifting", "p": ["Boxes have no gaps, so to insert in the middle you first open a gap: the elements after that spot move one place right, one at a time, starting with the last. To delete, you do the reverse: the elements after the removed one move left, starting with the first.", "Inserting at index p in n elements moves <b>n − p</b> of them. Watch it step by step.", "If the order does not matter, delete has a shortcut: move the <b>last</b> element into the gap. No shifting, O(1). You still need O(n) to find the element first if you only know its value."]},
   board("shift"),
   {"k": "card", "h": "Putting it together", "p": ["Sorted order is not free. It makes search fast but forces every insert to land in the right place, which means shifting."]},
   {"k": "table", "plain": True, "head": ["Operation", "Unsorted array", "Sorted array"], "note": None, "rows": [
    ["Search", "O(n)", "O(log n)"],
    ["Insert", "O(1) at the end, order does not matter", "O(n): find the place, then shift"],
    ["Delete", "O(n) to find it, then O(1): move the last element into the gap", "O(n): shift, even though finding it is O(log n)"]]},
   soft("Say it in an interview", "“In an unsorted array, search is O(n) and I can insert at the end in O(1). If I keep it sorted, binary search is O(log n), but every insert and delete shifts elements, which is O(n). So it depends on how many searches I do compared with changes.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("shiftchal", title="Do the shifting yourself", intro=["You are the computer. Move elements one at a time into the empty box. Each of the three tabs has two tests."]),
   {"k": "card", "h": "Now use it: which array for which job?", "p": ["Each job runs on an array of 100,000 numbers. Pick the array that finishes within about a second (10⁸ steps), or say that neither does. Searches cost n steps unsorted and about 17 sorted. Inserts cost 1 step unsorted and n sorted."]},
   board("workloads", title="Choose the right array", n=100000, intro=[], hint="Count the steps for each array. Searches cost n steps on an unsorted array and about 17 on a sorted one. An insert costs 1 step on an unsorted array and n on a sorted one.",
     jobs=[{"name": "Product catalogue", "text": "1,000,000 searches and 10 inserts.", "s": 10**6, "i": 10, "d": 0, "ok": "Sorted. Searches dominate, and binary search makes each one about 17 steps. The 10 inserts are cheap by comparison.", "wrong": {"Unsorted array": "A million searches of 100,000 elements each is 10¹¹ steps. Searching is the heavy part, so sorted wins.", "Neither is fast enough": "The sorted array handles this in about 2×10⁷ steps."}},
           {"name": "Event log buffer", "text": "1,000,000 inserts and 10 searches.", "s": 10, "i": 10**6, "d": 0, "ok": "Unsorted. Appending is one step each. A sorted array would shift on every insert.", "wrong": {"Sorted array": "A million inserts, each shifting up to 100,000 elements, is 10¹¹ steps. Inserting is the heavy part, so unsorted wins.", "Neither is fast enough": "The unsorted array handles this in about 2×10⁶ steps."}},
           {"name": "Leaderboard", "text": "100,000 searches and 500 inserts.", "s": 10**5, "i": 500, "d": 0, "ok": "Sorted. 100,000 searches cost about 1.7 million steps. The 500 inserts shift about 5×10⁷. Unsorted would need 10¹⁰ steps for the searches.", "wrong": {"Unsorted array": "100,000 searches of 100,000 elements is 10¹⁰ steps. That is far over the budget.", "Neither is fast enough": "The sorted array finishes in about 5×10⁷ steps, inside the budget."}},
           {"name": "Live feed", "text": "1,000,000 searches and 1,000,000 inserts.", "s": 10**6, "i": 10**6, "d": 0, "ok": "Neither. Unsorted makes searches slow, sorted makes inserts slow, and both end up near 10¹¹ steps. You need a different structure, which you will meet later (hash tables, trees, heaps).", "wrong": {"Unsorted array": "A million searches of 100,000 elements is 10¹¹ steps.", "Sorted array": "A million inserts, each shifting up to 100,000 elements, is 10¹¹ steps."}}]),
   {"k": "prompt", "h": "Want other arrays?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer where you shift elements in your own array.", "text": P_VIZ("inserting into and deleting from an array by shifting elements", ["The learner types an array, picks insert or delete, a position and a value.", "An empty box opens at the end (insert) or where the element was removed (delete). The learner taps elements to move them one at a time into the empty box.", "Count the moves, compare with the minimum, and explain in one sentence why the order of moves matters (insert shifts from the last element, delete from the first element after the gap)."], "the array, the position and the value")},
   nxt("Code", "practice")),
  step("practice", "Code",
   {"k": "card", "h": "Insert and delete in code", "p": ["This is exactly what you just did by hand. Insert opens a gap by moving elements right, starting from the end. Delete closes it by moving elements left, starting right after the gap."]},
   {"k": "code", "langs": CODE["shift"], "cap": None},
   {"k": "prompt", "h": "Trace the code with an AI tutor", "blurb": "Copy this prompt into your favourite AI chat. It does the first few steps of a trace table for you, then asks you to fill in each next row and checks it by running the code. It uses the language you picked above.", "by": P_WALK("how insert and delete work in an array by shifting elements", CODE["shift"], "the array (with None or the gap shown), the loop variable, and the value being moved")},
   {"k": "card", "h": "Why does the insert loop run backwards?", "p": ["Start from the front and each element overwrites the next one before it has moved: 30 is copied over 40, then the same 30 is copied over 50, and so on. Starting from the last element, every element moves into a box that is already free."]},
   read(("Search, insert, delete in an unsorted array", g("search-insert-and-delete-in-an-unsorted-array")), ("Search, insert, delete in a sorted array", g("search-insert-and-delete-in-a-sorted-array"))),
   {"k": "card", "h": "Facts about your data change what is cheap", "p": ["Look for facts you can use before you pick an approach: the array is sorted, it holds only 0s and 1s, or it holds the numbers 1 to N. Each fact makes some operation cheaper than the general case. You will use these again in Topic 3 (sorting) and Topic 6 (special sort)."]},
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("A sorted array of 8 elements: you delete the element at index 2. How many elements shift?", str(SHIFT_DEL), ["2", "6", "8"], "Everything after index 2 moves left: 8 − 1 − 2 = 5."),
    mcq("Search in an unsorted array of n elements, worst case?", "O(n)", ["O(1)", "O(log n)"], "Without any order you may have to look at everything."),
    mcq("About how many looks does binary search need, at most, on 1,000,000 sorted numbers?", str(math.ceil(math.log2(10**6 + 1))), ["10", "1,000", "500,000"], f"Each look halves the range. 2^20 = {2**20:,}, so 20 looks cover a million."),
    mcq("Insert at the end of an unsorted array that has spare room. Cost?", "O(1)", ["O(n)", "O(log n)"], "Nothing needs to shift."),
    mcq("Insert into a sorted array, keeping it sorted. Worst case?", "O(n)", ["O(1)", "O(log n)"], "Finding the place is O(log n), but shifting can move all n elements."),
    mcq("You delete a given value from a sorted array. Binary search finds it in O(log n). What is the total cost?", "O(n)", ["O(log n)", "O(1)"], "Finding it is fast, but closing the gap shifts up to n elements. The slowest part decides."),
    mcq("A job does one million inserts and then one search. Which array is better?", "Unsorted", ["Sorted", "Both cost the same"], "Appending is O(1) each. Keeping it sorted would shift on every insert, and the single search can afford O(n)."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("search, insert and delete in sorted and unsorted arrays", "Say how sorted and unsorted arrays differ for each operation, and give the complexity.", "Include a shift-count question and a question that compares two workloads.")},
   {"k": "link", "label": "Now try it yourself", "href": "#/p/2.2.1"}
  )])
part("2.2.1", 2, "Try it: Search, insert and delete", "Solve at least one problem on your own, from a blank page.",
   {"k": "card", "h": "Now try it yourself", "p": ["Reading and playing are not the same as solving a problem on your own. Interviews test whether you can write it, from a blank page, without help.", "Pick the first problem below and give it a real try before you look anything up: about 20 minutes. If you get stuck, read a solution, then close it and write it again from memory the next day. Tick each one you try.", "<b>Best on a laptop:</b> you will be writing code."]},
   prac(("27. Remove Element", "https://leetcode.com/problems/remove-element/", "LeetCode"), ("35. Search Insert Position", "https://leetcode.com/problems/search-insert-position/", "LeetCode"), ("704. Binary Search", "https://leetcode.com/problems/binary-search/", "LeetCode")),
   kind="try")

# ----- 2.3 / 2.4 step data, generated by running the algorithms -----
def _rev_steps(a0, L=None, R=None):
    a = a0[:]; l = 0 if L is None else L; r = len(a) - 1 if R is None else R; n = r - l + 1; L0, R0 = l, r
    first = f"l starts at index {l} and r at index {r}. Swap the values at l and r, then move both inward." if L is None else f"Reverse only indexes {l} to {r}. The greyed-out elements are outside the range and never move. l starts at {l}, r at {r}."
    out = [{"t": first, "a": a[:], "p": {l: "l", r: "r"}, "cls": {i: "dim" for i in range(len(a)) if i < L0 or i > R0}}]
    done = set(); sw = 0
    while l < r:
        x, y = a[l], a[r]; a[l], a[r] = a[r], a[l]; sw += 1; done |= {l, r}
        nl, nr = l + 1, r - 1
        p = {nl: "l", nr: "r"} if nl != nr else {nl: "l r"}
        if nl > nr: p = {nr: "r", nl: "l"}
        t = f"Swap {x} and {y}. Both are now in their final place. Move l to {nl} and r to {nr}."
        out.append({"t": t, "a": a[:], "p": p, "cls": {**{i: "dim" for i in range(len(a)) if i < L0 or i > R0}, **{i: "ok" for i in done}}})
        l, r = nl, nr
    fin = {i: ("ok" if L0 <= i <= R0 else "dim") for i in range(len(a))}
    if n % 2: out.append({"t": f"l and r meet at index {l}. The middle element is already in place, so the loop stops. <b>{sw} swaps for {n} elements</b>: n / 2 rounded down.", "a": a[:], "p": {l: "l r"}, "cls": fin})
    else: out.append({"t": f"l has passed r, so the loop stops. <b>{sw} swaps for {n} elements</b>: n / 2." + (" This range version is what rotation (2.4) uses." if L is not None else ""), "a": a[:], "p": {r: "r", l: "l"}, "cls": fin})
    assert a == a0[:L0] + a0[L0:R0+1][::-1] + a0[R0+1:] and sw == n // 2
    return out
REV_ONE = [
 {"t": "To swap a[l] and a[r], you cannot just copy one onto the other: the first copy would overwrite a value you still need. A spare box, <b>temp</b>, keeps it safe.", "a": [1,2,3,4,5,6,7], "p": {0: "l", 6: "r"}, "tmp": None},
 {"t": "Save the left value, 1, in temp.", "a": [1,2,3,4,5,6,7], "p": {0: "l", 6: "r"}, "tmp": 1, "code": {"py": "temp = a[l]", "java": "int temp = a[l];", "cpp": "int temp = a[l];"}, "cls": {0: "hi"}},
 {"t": "Copy 7 into index 0. 7 is now in two places, and 1 survives only because temp has it.", "a": [7,2,3,4,5,6,7], "p": {0: "l", 6: "r"}, "tmp": 1, "code": {"py": "a[l] = a[r]", "java": "a[l] = a[r];", "cpp": "a[l] = a[r];"}, "cls": {0: "hi"}},
 {"t": "Copy temp into index 6. The swap is done: 1 and 7 have traded places.", "a": [7,2,3,4,5,6,1], "p": {0: "l", 6: "r"}, "tmp": 1, "code": {"py": "a[r] = temp", "java": "a[r] = temp;", "cpp": "a[r] = temp;"}, "cls": {6: "hi"}},
 {"t": "Move both ends inward. The next swap is 2 and 6.", "a": [7,2,3,4,5,6,1], "p": {1: "l", 5: "r"}, "tmp": 1, "code": {"py": "l += 1\nr -= 1", "java": "l++;\nr--;", "cpp": "l++;\nr--;"}, "cls": {0: "ok", 6: "ok"}}]
REV_SCEN = [{"name": "One swap, up close", "steps": REV_ONE}, {"name": "Reverse 7 elements", "steps": _rev_steps([1,2,3,4,5,6,7])}, {"name": "Reverse 6 elements", "steps": _rev_steps([10,20,30,40,50,60])}, {"name": "Only indexes 1 to 4", "steps": _rev_steps([1,2,3,4,5,6,7], 1, 4)}]
REVCH = [{"name": "7 elements", "init": [1,2,3,4,5,6,7], "l": 0, "r": 6, "goal": "Reverse the whole array in place. Tap two elements to swap them."},
         {"name": "6 elements", "init": [10,20,30,40,50,60], "l": 0, "r": 5, "goal": "Reverse the whole array in place. Tap two elements to swap them."},
         {"name": "Indexes 1 to 4", "init": [1,2,3,4,5,6,7], "l": 1, "r": 4, "goal": "Reverse only indexes 1 to 4. The greyed-out elements must stay where they are."}]
for c in REVCH: c["min"] = (c["r"] - c["l"] + 1) // 2
assert [c["min"] for c in REVCH] == [3, 3, 2]

def _rng(a, l, r): return a[:l] + a[l:r+1][::-1] + a[r+1:]
def _rot_steps(a0, k, left):
    n = len(a0); A = a0[:k] if left else a0[n-k:]
    def cl(a, l=None, r=None): return {i: ("ba" if v in A else "bb") + (" rng" if l is not None and l <= i <= r else "") for i, v in enumerate(a)}
    plan = [(0, k-1, "the first block"), (k, n-1, "the rest"), (0, n-1, "the whole array")] if left else [(0, n-1, "the whole array"), (0, k-1, f"the first {k}"), (k, n-1, "the rest")]
    a = a0[:]
    if left: intro = f"Rotate left by {k}. Teal is block A, the first {k} elements: they must end up at the end. Yellow is block B, the rest."
    else: intro = f"Rotate right by {k}. Teal is block A, the last {k} elements: they must end up at the front. Yellow is block B, the rest."
    out = [{"t": intro, "a": a[:], "cls": cl(a)}]
    notes = ([f"Reverse indexes 0 to {k-1}. Block A is now backwards. That is on purpose.", f"Reverse indexes {k} to {n-1}. Block B is now backwards too.", "Reverse the whole array. B jumps in front of A, and each block flips back to the right order. <b>Done in 3 reversals.</b>"] if left else
             ["Reverse the whole array. A is now in front of B, but both blocks are backwards.", f"Reverse indexes 0 to {k-1}. Block A is the right way round.", f"Reverse indexes {k} to {n-1}. Block B is the right way round. <b>Done in 3 reversals.</b>"])
    for (l, r, _), t in zip(plan, notes):
        a = _rng(a, l, r); out.append({"t": t, "a": a[:], "cls": cl(a, l, r), "code": {"py": f"reverse(a, {l}, {r})", "java": f"reverse(a, {l}, {r});", "cpp": f"reverse(a, {l}, {r});"}})
    assert a == (rot_left(a0, k) if left else rot_right(a0, k))
    return out
def _naive_steps(a0, k):
    a = a0[:]; out = [{"t": f"Rotate left by {k}, one step at a time. Each step: take out the first element, shift the rest left, put it at the end.", "a": a[:], "cls": {}}]; moves = 0
    for rnd in range(1, k + 1):
        f = a[0]; a = [None] + a[1:]
        out.append({"t": f"Round {rnd}: take out {f}. That leaves a gap at the front.", "a": a[:], "tmp": f, "cls": {}})
        a = a[1:] + [None]; moves += len(a0) - 1
        out.append({"t": f"Shift the other {len(a0) - 1} elements one place left. Moves so far: <b>{moves}</b>.", "a": a[:], "tmp": f, "cls": {i: "hi" for i in range(len(a0) - 1)}})
        a = a[:-1] + [f]
        out.append({"t": f"Put {f} in the gap at the end." + (f" <b>{moves} moves for {k} rounds</b>: about n × k. Imagine n = 10⁵ and k = 5×10⁴." if rnd == k else ""), "a": a[:], "tmp": None, "cls": {len(a0) - 1: "hi"}})
    assert a == rot_left(a0, k) and moves == (len(a0) - 1) * k
    return out
ROT_SCEN = [{"name": "Left by 2", "steps": _rot_steps(A6, 2, True)}]
assert _rot_steps(A6, 2, False)
NAIVE_SCEN = [{"name": "One step at a time", "steps": _naive_steps(A6, 2)}]
RN, RK = 10**5, 5 * 10**4
RSW = RK // 2 + (RN - RK) // 2 + RN // 2
assert RN * RK == 5 * 10**9 and RSW == 10**5
A7 = [1,2,3,4,5,6,7]
ROTCH = [{"name": "Left by 3", "init": A7, "target": rot_left(A7, 3), "blockA": A7[:3], "goal": "Rotate left by 3. Tap the first and last element of a range to reverse it.", "hint": "Same recipe as on the Learn tab, with k = 3: reverse indexes 0 to 2 (block A), then 3 to 6 (block B), then 0 to 6 (the whole array)."},
         {"name": "Right by 2", "init": A6, "target": rot_right(A6, 2), "blockA": A6[-2:], "goal": "Rotate right by 2. You have only seen left rotation, so work out the reversals yourself.", "hint": "Right by 2 on 6 elements is the same as left by 4, so the left recipe works with k = 4. Or flip the order: reverse the whole array first (0 to 5), then the first 2 (0 to 1), then the rest (2 to 5)."},
         {"name": "Left by 8", "init": A6, "target": rot_left(A6, 8 % 6), "blockA": A6[:8 % 6], "goal": "Rotate left by 8. There are only 6 elements.", "hint": "Rotating left by 6 brings the array back to where it started. So left by 8 is the same as left by 8 % 6 = 2. Then use the recipe: 0 to 1, 2 to 5, 0 to 5."}]
assert rot_left(A7, 3) == [4,5,6,7,1,2,3]
def _rev_all(a):
    a = a[:]
    for i in range(len(a)):
        j = len(a) - 1 - i; a[i], a[j] = a[j], a[i]
    return a
assert _rev_all([1,2,3,4]) == [1,2,3,4]

part("2.3", 2, "Reverse", "Write reverse for an array.",
 steps=[
  step("learn", "Learn",
   {"k": "card", "h": "Why reverse matters", "p": ["Reverse is a building block. Rotation (the next part), palindrome checks and many two-pointer problems use it. Interviewers expect you to write it <b>in place</b>, in the same array, in under a minute."]},
   {"k": "card", "h": "The problem", "p": ["Turn [1, 2, 3, 4, 5, 6, 7] into [7, 6, 5, 4, 3, 2, 1] in the same array.", "The easy way is to build a new array by copying from the back. That is O(n) time, but it also needs n extra boxes. Can you do it without the copy?"]},
   {"k": "card", "h": "Swap the two ends, then move inward", "p": ["Put <b>l</b> at the first index and <b>r</b> at the last. Swap a[l] and a[r], then move l right and r left. Stop when they meet or cross.", "Each swap puts two elements in their final place, so n elements need <b>n / 2 swaps</b> (rounded down): O(n) time, O(1) extra space. Watch it, starting with one swap up close. The last tab reverses only part of the array, which the next part needs."]},
   board("steps", title="Try it: watch the ends swap", scen=REV_SCEN),
   {"k": "card", "h": "Why stop at the middle?", "p": ["Past the middle, every pair would be swapped a second time and put back. Reversing twice gives the original array, so a loop over all n indexes leaves the array unchanged."]},
   soft("Say it in an interview", "“I’ll keep one index at each end, swap, and move both inward until they meet. That is n/2 swaps, O(n) time and O(1) extra space. I’ll write it for a range l to r so I can reuse it, for example for rotation.”"),
   {"k": "prompt", "h": "Want to try your own array?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer that reverses your own array or range.", "text": P_VIZ("reversing an array, or a range l to r inside it, by swapping the two ends and moving inward", ["The learner types an array and optionally a range l to r.", "Show l and r as markers above the boxes and a temp box. A Next step button runs one line at a time: temp = a[l], a[l] = a[r], a[r] = temp, then l += 1 and r -= 1.", "Count the swaps and show that it is n / 2 rounded down. Explain in one sentence why the loop stops when l and r meet or cross."], "the array and the range")},
   nxt("Code", "practice")),
  step("practice", "Code",
   {"k": "card", "h": "Reverse in code", "p": ["<code>reverse(a, l, r)</code> reverses one range, from index l to index r. Pass 0 and n − 1 for the whole array. Writing it for a range costs nothing extra, and rotation (2.4) reuses it."]},
   {"k": "code", "langs": CODE["reverse"], "cap": None},
   {"k": "prompt", "h": "Trace the code with an AI tutor", "blurb": "Copy this prompt into your favourite AI chat. It does the first few steps of a trace table for you, then asks you to fill in each next row and checks it by running the code. It uses the language you picked above.", "by": P_WALK("how to reverse an array in place with two indexes", CODE["reverse"], "the array, l and r, and the temp value (in Python, the two values being swapped)")},
   {"k": "card", "h": "The lines that matter", "p": ["<b>while l < r.</b> The loop stops when the ends meet (odd length) or cross (even length). Loop over all n indexes instead and every pair is swapped twice: the array comes back unchanged.", "<b>temp.</b> In Java and C++, a[l] = a[r] overwrites the left value, so it must be saved first. Python’s <code>a[l], a[r] = a[r], a[l]</code> does that for you."]},
   {"k": "card", "h": "Built-in reverse", "p": ["Python: <code>a.reverse()</code> in place, or <code>a[::-1]</code> for a new list. Java: <code>Collections.reverse(list)</code> for a List; there is none for an int[]. C++: <code>std::reverse(a.begin(), a.end())</code>.", "In an interview, ask whether you may use them. Often the point of the question is to write it yourself."]},
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("How many swaps does reversing 10 elements take?", str(10 // 2), ["9", "10", "4"], "Each swap fixes two positions: 10 / 2 = 5."),
    mcq("A buggy version stops after 2 swaps. What does [1, 2, 3, 4, 5, 6, 7] become?", "[7, 6, 3, 4, 5, 2, 1]", ["[7, 6, 5, 4, 3, 2, 1]", "[1, 2, 3, 4, 5, 6, 7]", "[2, 1, 3, 4, 5, 7, 6]"], "Two swaps move only the outer two pairs; the inner three are untouched.", code="for i in range(2):\n    j = len(a) - 1 - i\n    a[i], a[j] = a[j], a[i]"),
    mcq("This loop runs over every index instead of half. What does [1, 2, 3, 4] become?", str(_rev_all([1,2,3,4])), ["[4, 3, 2, 1]", "[4, 2, 3, 1]", "[1, 3, 2, 4]"], "The first half reverses the array and the second half swaps every pair back.", code="for i in range(len(a)):\n    j = len(a) - 1 - i\n    a[i], a[j] = a[j], a[i]"),
    mcq("This swap is missing a temporary variable. For a = [1, 2, 3], l = 0, r = 2, what is a afterwards?", "[3, 2, 3]", ["[3, 2, 1]", "[1, 2, 1]", "[3, 2, 2]"], "a[0] becomes 3, then a[2] = a[0] copies the already overwritten value. The original 1 is lost.", code="a[l] = a[r]\na[r] = a[l]"),
    mcq("reverse(a, 2, 5) on [1, 2, 3, 4, 5, 6, 7] gives?", str(_rng([1,2,3,4,5,6,7], 2, 5)), ["[1, 2, 5, 4, 3, 6, 7]", "[1, 6, 5, 4, 3, 2, 7]", "[7, 6, 5, 4, 3, 2, 1]"], "Only indexes 2 to 5 (values 3, 4, 5, 6) are reversed. Both ends are inclusive."),
    mcq("What extra memory does the swap method use?", "O(1)", ["O(n)", "O(log n)", "O(n / 2)"], "Only l, r and temp, whatever the size of the array. Copying into a new array would be O(n)."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("reversing an array or a range in place with two indexes", "Write reverse for an array.", "Include a question on reversing a range l to r, and one on a buggy loop bound.")},
   {"k": "link", "label": "Now try it yourself", "href": "#/p/2.3.1"}
  )])
part("2.3.1", 2, "Try it: Reverse", "Solve at least one problem on your own, from a blank page.",
   {"k": "card", "h": "Now try it yourself", "p": ["Reading and playing are not the same as solving a problem on your own. Interviews test whether you can write it, from a blank page, without help.", "Pick the first problem below and give it a real try before you look anything up: about 20 minutes. If you get stuck, read a solution, then close it and write it again from memory the next day. Tick each one you try.", "<b>Best on a laptop:</b> you will be writing code."]},
   prac(("Reverse an array (GeeksforGeeks)", g("write-a-program-to-reverse-an-array-or-string"), "Target practice: write it yourself"), ("344. Reverse String", "https://leetcode.com/problems/reverse-string/", "LeetCode")),
   kind="try")
part("2.4", 2, "Rotate on top of reverse", "Build rotate from reverse and give the complexity of both.",
 steps=[
  step("learn", "Learn",
   {"k": "card", "h": "Rotate an array", "p": ["You can now reverse any range of an array. This part uses that to build a new operation, rotation, which is also an interview question on its own (LeetCode 189).", "Rotate [1, 2, 3, 4, 5, 6] <b>left by 2</b>: every element moves 2 places left, and the 1 and 2 that fall off the front wrap around to the end: [3, 4, 5, 6, 1, 2].", "Rotating <b>right</b> moves elements the other way: right by 2 gives [5, 6, 1, 2, 3, 4]. This page teaches left rotation, and you work out right rotation yourself in the challenge."]},
   {"k": "card", "h": "First idea: one step at a time", "p": ["Rotate left by 1: take out the first element, shift the rest left (the shifting from 2.2), and put it at the end. Do that k times."]},
   board("steps", title="Try it: rotate one step at a time", scen=NAIVE_SCEN),
   {"k": "card", "h": "Too slow for big inputs", "p": [f"That is about n × k moves. With n = 10⁵ and k = 5×10⁴, it is 5×10⁹ moves: close to a minute at 10⁸ steps per second. Copying into a new array is O(n), but it needs n extra boxes."]},
   {"k": "card", "h": "The trick: three reversals", "p": ["Call the first k elements block <b>A</b> and the rest block <b>B</b>. A left rotation turns <b>A B</b> into <b>B A</b>.", "Reversing the whole array puts B in front of A, but leaves each block backwards. So reverse each block first, then the whole array: each block is flipped twice and ends up the right way round.", "Three reversals, each O(n), with no extra array: rotate is <b>O(n) time and O(1) space</b>."]},
   board("steps", title="Try it: rotate with three reversals", scen=ROT_SCEN),
   {"k": "table", "plain": True, "head": ["Method", "Time", "Extra space", "Work at n = 10⁵, k = 5×10⁴"], "note": None, "rows": [
    ["One step at a time", "O(n × k)", "O(1)", "5×10⁹ moves"],
    ["Copy into a new array", "O(n)", "O(n)", "10⁵ copies, plus 10⁵ extra boxes"],
    ["Three reversals", "O(n)", "O(1)", "10⁵ swaps"]]},
   {"k": "card", "h": "When k is bigger than n", "p": ["Rotating 6 elements left by 6 gives back the same array. So left by 8 is the same as left by <b>8 % 6 = 2</b>. Always reduce k with k % n first."]},
   soft("Say it in an interview", "“I’ll rotate left by k with three reversals: the first k, the rest, then the whole array. Each reversal is O(n) with O(1) space, so rotate is O(n) time and O(1) space. I take k mod n first, because rotating by n changes nothing.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("rotchal", title="Rotate with reversals", intro=["Rotate the array using only range reversals. Stuck? Hint also colours the two blocks. The first tab uses a new k, the second asks for the direction you have not seen, and the third has k bigger than n. Each tab has two tests."], scen=ROTCH),
   {"k": "prompt", "h": "Want other arrays?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer that rotates your own array with three reversals.", "text": P_VIZ("rotating an array left or right by k using three range reversals", ["The learner types an array, a direction (left or right) and k, including k larger than n.", "Colour block A (the first k for a left rotation, the last k for a right rotation) and block B differently. Show k % n first.", "A Next step button runs one reversal at a time and outlines the range being reversed. Show the swap count and compare it with n × k moves for the one-step-at-a-time method."], "the array, the direction and k")},
   nxt("Code", "practice")),
  step("practice", "Code",
   {"k": "card", "h": "Rotate in code", "p": ["<code>rotate_left</code> calls reverse three times: the first k, the rest, then the whole array. <code>rotate_right</code> uses the same three reversals with the whole array first. Both reduce k with k % n."]},
   {"k": "code", "langs": CODE["rotate"], "cap": None},
   {"k": "prompt", "h": "Trace the code with an AI tutor", "blurb": "Copy this prompt into your favourite AI chat. It does the first few steps of a trace table for you, then asks you to fill in each next row and checks it by running the code. It uses the language you picked above.", "by": P_WALK("how to rotate an array with three reversals", CODE["rotate"], "the array, k after k % n, and which range l to r each reverse call works on (one row per reverse call is enough, and one row per swap inside the first call)")},
   {"k": "card", "h": "The lines that matter", "p": ["<b>k %= n.</b> Without it, k = 8 on 6 elements makes <code>reverse(a, 0, 7)</code> run past the end of the array: an IndexError in Python, an exception in Java, and undefined behaviour in C++.", "<b>if n == 0.</b> k % 0 is a division by zero, so an empty array returns early."]},
   {"k": "card", "h": "LeetCode 189 rotates right", "p": ["LeetCode 189 (Rotate Array) asks for a <b>right</b> rotation. Use rotate_right, or rotate left by n − k."]},
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("For [1, 2, 3, 4, 5, 6] this code gives?", str(_rng(_rng(_rng(A6, 0, 1), 2, 5), 0, 5)), ["[5, 6, 1, 2, 3, 4]", "[2, 1, 6, 5, 4, 3]", "[6, 5, 4, 3, 2, 1]"], "Reverse the first 2, reverse the rest, reverse all: a left rotation by 2.", code="reverse(a, 0, 1)\nreverse(a, 2, 5)\nreverse(a, 0, 5)"),
    mcq("Rotating one step at a time, k times, on n elements costs?", "O(n × k)", ["O(n)", "O(k)", "O(n + k)"], "Each one-step rotation shifts about n elements, and you do it k times."),
    mcq("Rotating [1..6] right by 2 is the same as rotating it left by how many?", str(6 - 2), ["2", "3", "6"], "Right by k equals left by n − k: 6 − 2 = 4."),
    mcq("Rotate [1, 2, 3, 4, 5, 6] left by 8. Result?", str(rot_left(A6, 8 % 6)), ["[1, 2, 3, 4, 5, 6]", "[5, 6, 1, 2, 3, 4]", "[3, 4, 5, 6, 1, 2, 7, 8]"], "8 % 6 = 2, so it is a left rotation by 2."),
    mcq("LeetCode 189: rotate [1, 2, 3, 4, 5, 6, 7] right by 3. Result?", str(rot_right([1,2,3,4,5,6,7], 3)), ["[4, 5, 6, 7, 1, 2, 3]", "[3, 2, 1, 7, 6, 5, 4]", "[7, 6, 5, 4, 3, 2, 1]"], "The last 3 elements wrap to the front."),
    mcq("How many swaps do the three reversals use on 6 elements with k = 2?", str(swaps_total(6, 2)), ["3", "4", "8"], "Reversing 2, 4 and 6 elements takes 1, 2 and 3 swaps."),
    order("Put the left-rotate-by-k steps in order.", ["Reverse the first k elements", "Reverse the remaining n − k elements", "Reverse the whole array"], "Blocks first, then the whole array. Reversing the whole array first gives a right rotation instead."),
    multi("Which are true for the three-reversal rotation? Select all.", ["Time O(n)", "Extra space O(1)"], ["Time O(k)", "It needs a copy of the array"], "Every element is touched a constant number of times, and it all happens in place."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("rotating an array left or right by k with three reversals", "Build rotate from reverse and give the complexity of both.", "Include a question with k larger than n, a right rotation, and a comparison with the one-step-at-a-time method.")},
   {"k": "link", "label": "Now try it yourself", "href": "#/p/2.4.1"}
  )])
part("2.4.1", 2, "Try it: Rotate on top of reverse", "Solve at least one problem on your own, from a blank page.",
   {"k": "card", "h": "Now try it yourself", "p": ["Reading and playing are not the same as solving a problem on your own. Interviews test whether you can write it, from a blank page, without help.", "Pick the first problem below and give it a real try before you look anything up: about 20 minutes. If you get stuck, read a solution, then close it and write it again from memory the next day. Tick each one you try.", "<b>Best on a laptop:</b> you will be writing code."]},
   prac(("Left rotate (read, remember the reverse-based solution)", g("array-rotation"), "Read"), ("Right rotate (try yourself)", g("print-array-after-it-is-right-rotated-k-times"), "Try"), ("Reversal algorithm", g("program-for-array-rotation-continued-reversal-algorithm"), "Read"), ("189. Rotate Array", "https://leetcode.com/problems/rotate-array/", "LeetCode")),
   kind="try")
part("2.q", 2, "Array quiz", "Mixed check across Topic 2.", quiz(
  mcq("The address of a[0] is 500 and ints are 8 bytes. What is the address of a[10]?", "580", ["508", "510", "88"], "500 + 10 × 8."),
  mcq("Delete the first element of an unsorted array of n elements (keeping the rest in order). Cost?", "O(n)", ["O(1)", "O(log n)"], "Everything shifts left by one."),
  mcq("Reverse of an array of 10 elements needs how many swaps?", "5", ["10", "9", "4"], "n/2 swaps; each fixes two positions."),
  mcq("Time and extra space of in-place reversal?", "O(n) time, O(1) space", ["O(n) time, O(n) space", "O(1) time, O(1) space", "O(n²) time, O(1) space"], "One pass, a few variables."),
  mcq("[1, 2, 3, 4, 5] rotated left by 1 is?", "[2, 3, 4, 5, 1]", ["[5, 1, 2, 3, 4]", "[1, 2, 3, 5, 4]"], "The first element moves to the end."),
  mcq("[1, 2, 3, 4, 5] rotated right by 1 is?", "[5, 1, 2, 3, 4]", ["[2, 3, 4, 5, 1]", "[5, 4, 3, 2, 1]"], "The last element moves to the front."),
  mcq("Which array fact makes search O(log n)?", "It is sorted", ["It has no duplicates", "It is contiguous"], "Binary search needs order."),
  multi("Which operations on an array of n elements take O(n) in the worst case? Select all.", ["Insert at the front", "Search in an unsorted array"], ["Read a[i]", "Overwrite a[i]"], "Reading and overwriting by index are O(1)."),
))

# ===== Topic 3 =====
# ----- 3.1 data, generated by running the algorithms -----
CHOC = [7, 3, 2, 4, 9, 12, 56]
def _c(x):  # compact: 10⁶, 1.7×10⁶
    e = int(math.floor(math.log10(x))); mt = round(x / 10**e, 1)
    if mt >= 10: mt, e = 1, e + 1
    return (f"{mt:g}×" if mt != 1 else "") + "10" + "".join("⁰¹²³⁴⁵⁶⁷⁸⁹"[int(d)] for d in str(e))
def _windows(a, m): return [(i, a[i + m - 1] - a[i]) for i in range(len(a) - m + 1)]
def _choc_brute(a, m): return min(max(g) - min(g) for g in itertools.combinations(a, m))
def _win_scen(a0, m):
    a = sorted(a0); W = _windows(a, m); best = min(g for _, g in W); bi = [i for i, g in W if g == best][0]
    st = [{"a": a0, "t": f"The packets as given. Packets of similar size are scattered, so nothing says which {m} to try."},
          {"a": a, "t": f"Sorted: {', '.join(map(str, a))}. Now the best group must be {m} neighbours: a window."}]
    b = None
    for i, g in W:
        nb = b is None or g < b; b = g if nb else b
        st.append({"a": a, "cls": {x: "hi" for x in range(i, i + m)}, "p": {i: "i", i + m - 1: f"i+{m-1}"},
                   "t": f"Window {', '.join(map(str, a[i:i+m]))}: gap {a[i+m-1]} − {a[i]} = <b>{g}</b>. " + ("New best." if nb else f"Best so far: {b}.")})
    st.append({"a": a, "cls": {x: "ba" for x in range(bi, bi + m)}, "t": f"All {len(W)} windows checked. The smallest gap is <b>{best}</b>: give out {', '.join(map(str, a[bi:bi+m]))}."})
    assert best == _choc_brute(a0, m) == choc(a0, m)
    return [{"name": f"{m} students", "steps": st}]
WIN_SCEN = _win_scen(CHOC, 3)
PICK4 = [12, 5, 9, 7]
assert _choc_brute(PICK4, 3) == 4 and math.comb(4, 3) == 4 and sorted(max(g) - min(g) for g in itertools.combinations(PICK4, 3)) == [4, 5, 7, 7]
SLIDE7 = sorted([7, 3, 2, 13, 12, 10, 56])  # the Sort first card lists this unsorted order
assert SLIDE7 == [2, 3, 7, 10, 12, 13, 56] and [g for _, g in _windows(SLIDE7, 3)] == [5, 7, 5, 3, 44] and _choc_brute(SLIDE7, 3) == 3
def _t(sec):
    if sec < 1: return "instant"
    if sec < 3600: return f"{sec:.0f} seconds" if sec < 120 else f"{sec/60:.0f} minutes"
    if sec < 86400 * 365: return f"{sec/86400:.0f} days" if sec >= 86400 else f"{sec/3600:.0f} hours"
    return "longer than the age of the universe" if sec / (86400 * 365) > 1.4e10 else f"{sec/(86400*365):,.0f} years"
_tsec, _cc = _t, _c
TRIP_ROWS = [[f"{n:,}" if n < 10**4 else _cc(n), (f"{math.comb(n, 3):,}" if math.comb(n, 3) < 10**7 else _c(math.comb(n, 3))), _t(math.comb(n, 3) / 10**8)] for n in [4, 5, 7, 10, 100, 1000, 10**4, 10**5]]
assert [r[1] for r in TRIP_ROWS][:5] == ["4", "10", "35", "120", "161,700"] and sum(math.comb(7 - 1 - s_, 2) for s_ in range(5)) == 35
GROW_ROWS = [[str(n), str(m), (f"{math.comb(n, m):,}" if math.comb(n, m) < 10**7 else _c(math.comb(n, m))), _t(math.comb(n, m) / 10**8)] for n, m in [(4, 3), (7, 3), (20, 10), (40, 20), (60, 30), (100, 50)]]
assert [r[2] for r in GROW_ROWS][:3] == ["4", "35", "184,756"], [r[2] for r in GROW_ROWS]
KTH_R, KTH_K = [1, 9, 5, 15, 2], 6
def _kth(rem, k):
    ans = k
    for x in sorted(rem):
        if x > ans: break
        ans += 1
    return ans
def _kth_brute(rem, k): return [x for x in range(1, 10**4) if x not in rem][k - 1]
def _kth_scen(rem0, k):
    a = sorted(rem0); ans = k
    st = [{"a": rem0, "t": f"Removed: {', '.join(map(str, rem0))}. We want the <b>{k}th</b> number left. First, sort the removed numbers."},
          {"a": a, "tmp": ans, "tl": "ans", "t": f"Sorted: {', '.join(map(str, a))}. If nothing were removed, the {k}th number would be {k}. Start with ans = {k}."}]
    for i, x in enumerate(a):
        if x > ans:
            st.append({"a": a, "tmp": ans, "tl": "ans", "p": {i: "x"}, "cls": {j: "dim" for j in range(i + 1, len(a))}, "t": f"{x} > {ans}. It is above the answer, and every later number is bigger still. <b>Stop.</b>"})
            break
        st.append({"a": a, "tmp": ans + 1, "tl": "ans", "p": {i: "x"}, "cls": {j: "dim" for j in range(i)}, "t": f"{x} ≤ {ans}: one of the numbers up to {ans} is gone, so the {k}th number left is one further on. ans becomes <b>{ans + 1}</b>."})
        ans += 1
    left = [x for x in range(1, ans + 1) if x not in rem0]
    st.append({"a": a, "tmp": ans, "tl": "ans", "t": f"The answer is <b>{ans}</b>. Check: the numbers left are {', '.join(map(str, left))}, … and the {k}th is {left[k-1]}."})
    assert ans == _kth_brute(rem0, k) == left[k - 1]
    return [{"name": "Sort, then walk", "steps": st}]
KTH_SCEN = _kth_scen(KTH_R, KTH_K)
NL_R = [1, 9, 5, 15, 2, 12]   # number-line boards: 12 > 10 stops the walk with 15 still to come
assert _kth(NL_R, KTH_K) == _kth_brute(NL_R, KTH_K) == 10
assert _kth(KTH_R, KTH_K) == 10 and _kth([1, 2, 3, 4], 1) == 5 and _kth([2, 5, 6], 3) == kth_missing({2, 5, 6}, 3)
CHOCCH = [{"name": "4 students", "arr": [43, 12, 58, 38, 27, 20, 45, 40], "m": 4},
          {"name": "Closest pair", "arr": [90, 15, 61, 47, 8, 55, 30, 76], "m": 2, "doneNote": "With 2 students this is the <b>closest pair</b> problem: after sorting, the two closest values are always neighbours."}]
for c in CHOCCH:
    W = _windows(sorted(c["arr"]), c["m"]); best = min(g for _, g in W)
    assert sum(1 for _, g in W if g == best) == 1 and best == _choc_brute(c["arr"], c["m"])   # one best window, checked by brute force
    c["goal"] = f"{len(c['arr'])} packets, <b>{c['m']} students</b>. Find the fairest window and check them all so you know nothing beats it."
_N, _K1, _K2 = 10**5, 10, 10**9
KTH_TBL = [["Scan the array for each number", "O(n × k)", "O(1)", _c(_N * _K1), _c(_N * _K2)],
           ["Hash set, then count up", "O(n + k)", "O(n)", _c(_N + _K1), _c(_N + _K2)],
           ["Sort, then walk", "O(n log n)", "O(1)", _c(_N * math.log2(_N)), _c(_N * math.log2(_N))]]
assert [r[3] for r in KTH_TBL] == ["10⁶", "10⁵", "1.7×10⁶"] and [r[4] for r in KTH_TBL] == ["10¹⁴", "10⁹", "1.7×10⁶"]
CHOC_ALL = math.comb(100, 50)
assert 10**29 < CHOC_ALL < 2 * 10**29 and math.comb(7, 3) == 35

part("3.1", 3, "When sorting is the first move", "Spot problems that become easy after a sort, and walk through their solutions.",
 steps=[
  step("learn", "Learn",
   card("Sorting can be the whole trick", "In 2.2 you saw that a sorted array makes search fast. Sorting can do more: some problems that seem to need every combination become a single pass once the array is sorted. This part shows two, and how to spot the next one."),
   card("The problem: chocolate packets", "Each packet holds some chocolates. Give one packet to each of <b>m</b> students. To be fair, make the <b>gap</b> as small as possible: the biggest packet given out minus the smallest.", "Start small: <b>4 packets</b> holding 12, 5, 9 and 7, and <b>3 students</b>. Each way to give out 3 packets is a <b>triplet</b>."),
   board("chocpick", arr=PICK4, m=3, title="Step 1: every triplet by hand", intro="Here are all 4 triplets of 12, 5, 9, 7. Type the gap of each, then tap the fairest."),
   card("Count the work", "To be sure you had the fairest triplet, you worked out the gap of every one: 4 gaps for 4 packets. Each extra packet adds many more triplets."),
   {"k": "table", "plain": True, "head": ["Packets n", "Triplets", "Time to check them all"], "note": "Triplets = n × (n − 1) × (n − 2) / 6. Time if a computer checks 10⁸ triplets a second.", "rows": TRIP_ROWS},
   card("Sort first", f"Checking every triplet grows like n³. Sorting changes the question. Take 7 packets: 7, 3, 2, 13, 12, 10, 56. Sorted, they are <b>{', '.join(map(str, SLIDE7))}</b>: {math.comb(7, 3)} triplets in all.", f"Start with the smallest packet, {SLIDE7[0]}. Below are all {math.comb(6, 2)} triplets that use it. Which is fairest?"),
   board("chocslide", arr=SLIDE7, m=3, title="Step 2: settle the first packet, then drop it"),
   card("Why you can drop the first packet", f"In a sorted array every triplet that uses the smallest packet has the same smallest, so its gap is just <b>its biggest minus that packet</b>. The neighbours give the smallest possible biggest. One check settles all of them, and the packet is done.", f"So you only check <b>windows</b>: m packets side by side. With n packets there are <b>n − m + 1</b> windows ({len(SLIDE7) - 3 + 1} here, settling {' + '.join(str(math.comb(7 - 1 - s_, 2)) for s_ in range(5))} = {math.comb(7, 3)} triplets). The gap of the window starting at i is <code>a[i + m − 1] − a[i]</code>."),
   card("What it costs", "Sorting is <b>O(n log n)</b>. The windows are one pass, O(n). Together: O(n log n), with O(1) extra space if you sort the array in place. For 10⁵ packets and 3 students: about 1.7×10⁶ steps to sort and 10⁵ windows, instead of 1.7×10¹⁴ triplets (19 days)."),
   card("Sorting in your language", "Every language has a library sort. It is O(n log n); do not write your own in an interview. Sorting in descending order or by your own rule comes in the next part."),
   {"k": "langtable", "rows": [
    ["Sort in place", "a.sort()", "Arrays.sort(a);", "sort(a.begin(), a.end());"],
    ["Sorted copy, keep the original", "b = sorted(a)", "int[] b = a.clone(); Arrays.sort(b);", "vector<int> b = a; sort(b.begin(), b.end());"]], "note": "Sorting in place changes the array you were given. If the caller still needs the original order, sort a copy, which costs O(n) extra space."},
   sig("Spot a sort-first problem", "Reach for a sort when the problem talks about values being <b>close</b> (smallest difference, closest pair, groups of similar size), about <b>rank</b> (the k-th smallest or largest), or about <b>equal values</b> (after sorting, duplicates sit next to each other).", "Do not sort when one pass already answers it (sum, largest value, count), or when the answer depends on the <b>original positions</b> (“the first value that…”, “return its index”): sorting throws the positions away."),
   soft("Say it in an interview", "“After sorting, the best group of m packets is always m neighbours, because skipping a packet can only widen the gap. So I sort in O(n log n) and slide a window of size m, taking a[i + m − 1] − a[i]. That is O(n log n) time and O(1) extra space if I may sort in place.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("choc", title="Hand out the packets", intro=["New packets. Sort them, then tap the first packet of a window to check it. Each tab has two tests. The second tab asks for 2 students: the closest pair."], scen=CHOCCH),
   {"k": "prompt", "h": "Want other packets?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer for your own packets.", "text": P_VIZ("the chocolate distribution problem: give one packet to each of m students so the gap between the largest and smallest packet is as small as possible, by sorting and sliding a window of m neighbours", ["The learner types the packet sizes and m.", "Show the packets unsorted first, then a Sort button. After sorting, outline the current window of m neighbours and show its gap as last minus first.", "A Next step button moves the window one place right and keeps the best gap so far. Count windows checked against n − m + 1.", "Let the learner also pick any m packets by hand; if the group skips a packet in sorted order, say which window beats or ties it."], "the packet sizes and m")},
   nxt("Compare with a second problem", "compare")),
  step("compare", "Compare",
   card("A second problem", "Write the natural numbers in a line: 1, 2, 3, 4, 5, … and so on, without end. You are given an array of numbers to <b>remove</b> from the line (all different, all positive) and a number <b>k</b>. Cross out every number that is in the array. Which number is the <b>k-th one still standing</b>?", f"Example: remove <b>{', '.join(map(str, NL_R))}</b>, k = <b>{KTH_K}</b>. Find the {KTH_K}th number left."),
   board("numline", mode="hand", rem=NL_R, k=KTH_K, N=16, title="Step 1: cross out, then count"),
   card("Without sorting", "That is the obvious method: walk 1, 2, 3, … and count the numbers that are not crossed out until the count reaches k. You walk about <b>k + n</b> numbers.", "For each one you ask “is it in the array?”. Scanning the array costs n each time: <b>O(n × k)</b>. Putting the array in a hash set first makes each question O(1): <b>O(n + k)</b> time, but <b>O(n)</b> extra memory. Either way, if k is a billion you walk a billion numbers."),
   card("With sorting: only the removed numbers matter", f"If nothing were removed, the {KTH_K}th number would be {KTH_K} itself. Each removed number <b>at or before</b> the answer pushes it one place right. A removed number after the answer changes nothing.", "Sort the removed numbers and look at them in order. Once one is after the answer, every later one is too, so you can stop."),
   board("numline", mode="sorted", rem=NL_R, k=KTH_K, N=16, title="Step 2: sorted, one removed number at a time"),
   {"k": "table", "plain": True, "head": ["Method", "Time", "Space", "k = 10", "k = 10⁹"], "note": "Rough step counts for n = 10⁵ removed numbers. 10⁸ steps is about one second.", "rows": KTH_TBL},
   card("The trade-off", "No method wins everywhere. For a small k, the hash set is fastest. For a huge k, only sorting finishes, and it needs no extra memory. In an interview, describe both and ask about the limits on k and on memory before you choose."),
   soft("Say it in an interview", "“Without sorting I’d walk 1, 2, 3, … and check each number against a hash set of the removed ones: O(n + k) time and O(n) space, fine if k is small. If k can be 10⁹, I sort the removed numbers, start at k and add one for each removed number at or below the answer. That is O(n log n) whatever k is, with O(1) extra space.”"),
   nxt("Code", "practice")),
  step("practice", "Code",
   card("Chocolate packets in code", "Sort, then slide a window of m over the sorted packets and keep the smallest gap. It sorts the array you pass in."),
   {"k": "code", "langs": CODE["choc"], "cap": None},
   {"k": "prompt", "h": "Trace the code with an AI tutor", "blurb": "Copy this prompt into your favourite AI chat. It does the first few steps of a trace table for you, then asks you to fill in each next row and checks it by running the code. It uses the language you picked above.", "by": P_WALK("the chocolate distribution problem: sort, then slide a window of m neighbours", CODE["choc"], "the sorted array, i, the first and last value of the window, the gap, and best")},
   card("The line that matters", "<b>The loop bound.</b> There are n − m + 1 windows, so i runs from 0 to n − m. Stop one early and you miss the last window. Go one further and <code>a[i + m − 1]</code> runs past the end of the array."),
   card("The k-th number left in code", "Sort the removed numbers, start at k, and move past each removed number at or below the answer."),
   {"k": "code", "langs": CODE["kth"], "cap": None},
   {"k": "prompt", "h": "Trace this one too", "blurb": "The same tutor prompt, for the second problem.", "by": P_WALK("finding the k-th smallest natural number left after removing some numbers: sort the removed numbers, then walk them", CODE["kth"], "x, ans, and whether the loop moved ans or stopped")},
   card("The lines that matter", "<b>x > ans, not x ≥ ans.</b> If the answer itself was removed (9 when ans is 9), ans must move past it. Stop on x ≥ ans and the walk on [1, 9, 5, 15, 2] with k = 6 returns 9, a number that was removed.", "<b>break.</b> It only saves time: once one removed number is above ans, all later ones are too, and none of them would change ans."),
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("Packets [7, 3, 2, 4, 9, 12, 56] go to <b>5</b> students. What is the smallest possible gap?", str(choc(CHOC, 5)), ["2", "5", "10"], f"Sorted: 2, 3, 4, 7, 9, 12, 56. The windows of 5 have gaps {', '.join(str(g) for _, g in _windows(sorted(CHOC), 5))}. The smallest is 9 − 2 = 7."),
    mcq("10 packets, 4 students. After sorting, how many windows do you check?", str(10 - 4 + 1), ["4", "10", str(math.comb(10, 4))], f"A window can start at index 0 to 6: n − m + 1 = 7. Checking every group would be {math.comb(10, 4)}."),
    mcq("Why does the best group never skip a packet, in sorted order?", "Swapping a skipped packet in for the biggest one never makes the gap bigger", ["A sorted array has no repeated values", "Neighbours in a sorted array always differ by 1", "The library sort keeps equal values together"], "The smallest stays the same and the new biggest is no bigger, so the gap can only shrink or stay."),
    mcq("Remove 3, 1, 8 and 4 from the natural numbers. What is the 5th smallest number left?", str(_kth([3, 1, 8, 4], 5)), ["5", "7", "8"], f"Sorted: 1, 3, 4, 8. ans goes 5 → 6 → 7 → 8, then 8 ≤ 8 makes it 9. Left: {', '.join(str(x) for x in range(1, 10) if x not in (3, 1, 8, 4))}: the 5th is 9."),
    mcq(f"This version stops on x ≥ ans. What does it return for removed [1, 9, 5, 15, 2], k = 6?", str(9), ["10", "6", "15"], "It stops when x = 9 and ans = 9, but 9 was removed. The check must be x > ans, so ans moves past a removed answer.", code=CODE["kth_bug"]),
    mcq("n = 10⁵ removed numbers, k = 10⁹, and very little spare memory. Which method?", "Sort, then walk", ["Hash set, then count up to k", "Check each number against the array"], "Counting up walks about 10⁹ numbers, and the set needs O(n) memory. Sort, then walk is O(n log n), about 1.7 million steps, with O(1) extra."),
    multi("Which of these get easier after sorting? Select all.", ["Find the two values closest to each other", "Find the 3rd smallest value", "Check whether any value appears twice"], ["Find the largest value", "Add up all the values"], "Closest values, ranks and duplicates all become neighbours or positions after a sort. The largest value and the sum are one O(n) pass; sorting only adds cost."),
    mcq("Return the index of the first value that appears twice, reading left to right. Does sorting first help?", "No: sorting loses the original positions the answer needs", ["Yes: duplicates become neighbours", "Yes: the answer is then at index 0"], "After sorting you can see that a value repeats, but not which repeat came first in the original array, or where it was."),
    mcq("Time of the sort-first chocolate solution for n packets?", "O(n log n)", ["O(n)", "O(n × m)", "O(n²)"], "The sort is O(n log n) and the windows are one O(n) pass. The sort dominates."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("spotting problems that become easy after sorting the array first (chocolate distribution, closest pair, k-th smallest after removing numbers)", "Spot problems that become easy after a sort, and walk through their solutions.", "Include short problem descriptions where the learner decides whether sorting helps (some where it does not, such as a sum or a question about original positions), and one trace of the sliding window on sorted packets.")},
   {"k": "link", "label": "Now try it yourself", "href": "#/p/3.1.1"}
  )])
part("3.1.1", 3, "Try it: When sorting is the first move", "Solve at least one problem on your own, from a blank page.",
   {"k": "card", "h": "Now try it yourself", "p": ["Reading and playing are not the same as solving a problem on your own. Interviews test whether you can write it, from a blank page, without help.", "Pick the first problem below and give it a real try before you look anything up: about 20 minutes. If you get stuck, read a solution, then close it and write it again from memory the next day. Tick each one you try.", "<b>Best on a laptop:</b> you will be writing code."]},
   prac(("Chocolate distribution problem", g("chocolate-distribution-problem"), "Target practice: write it yourself"), ("K-th smallest number after removing some natural numbers", g("k-th-smallest-element-removing-integers-natural-numbers"), "Try first, then read the walkthrough"), ("1984. Minimum Difference Between Highest and Lowest of K Scores", "https://leetcode.com/problems/minimum-difference-between-highest-and-lowest-of-k-scores/", "LeetCode"), ("1539. Kth Missing Positive Number", "https://leetcode.com/problems/kth-missing-positive-number/", "LeetCode")),
   kind="try")
# ----- 3.2 comparators: data, every count checked by running the same insertion sort the board uses -----
def ins_sort(items, key):
    a = list(items); q = 0
    for i in range(1, len(a)):
        j = i
        while j > 0:
            q += 1
            if key(a[j]) < key(a[j - 1]): a[j], a[j - 1] = a[j - 1], a[j]; j -= 1
            else: break
    return a, q
CMP_NUM = [7, 3, 9, 1]
CMP_WORDS = ["date", "fig", "apple", "kiwi", "pear"]
CMP_ORD, CMP_A = [2, 1, 8], [7, 1, 8, 2, 3]
CMP_ST = [("Ravi", 72), ("Asha", 85), ("Meena", 72), ("Dev", 85)]
_pos = {v: i for i, v in enumerate(CMP_ORD)}
k_ord = lambda x: (_pos.get(x, len(CMP_ORD)), x)
k_st = lambda s: (-s[1], s[0])
assert ins_sort(CMP_NUM, lambda x: x) == ([1, 3, 7, 9], 5)
assert ins_sort(CMP_NUM, lambda x: -x) == ([9, 7, 3, 1], 4)
assert ins_sort(CMP_WORDS, lambda w: (len(w), w)) == (["fig", "date", "kiwi", "pear", "apple"], 6)
assert ins_sort(CMP_A, k_ord) == ([2, 1, 8, 3, 7], 8)
assert ins_sort(CMP_ST, k_st) == ([("Asha", 85), ("Dev", 85), ("Meena", 72), ("Ravi", 72)], 6)
CMP_RUNS = [
 {"rule": "asc", "ruleText": "small to big.", "items": CMP_NUM, "keys": [[x] for x in CMP_NUM],
  "start": "The sort starts with the first two numbers.", "next": "Same numbers, big to small",
  "doneMsg": f"Sorted small to big, with {ins_sort(CMP_NUM, lambda x: x)[1]} answers from you. The sort did the moving; you only said which of two goes first. Now flip the rule."},
 {"rule": "desc", "ruleText": "big to small.", "items": CMP_NUM, "keys": [[-x] for x in CMP_NUM],
  "start": "Same four numbers, same sort. Only the rule has changed.",
  "doneMsg": f"Big to small, with {ins_sort(CMP_NUM, lambda x: -x)[1]} answers. The sort was the same; only your answer to “which goes first?” changed. That answer is all a <b>comparator</b> is."}]
CMP_WRUN = [{"rule": "lenalpha", "ruleText": "shorter word first. If two words have the same length, A to Z.", "items": CMP_WORDS, "keys": [[len(w), w] for w in CMP_WORDS],
  "start": "Look at the lengths first. Only when they tie, look at the letters.",
  "doneMsg": f"Done: {', '.join(ins_sort(CMP_WORDS, lambda w: (len(w), w))[0])}. Twice the lengths tied (date and kiwi, kiwi and pear) and the second level decided."}]
CMP_CH = [
 {"name": "Order list", "rule": "order", "order": CMP_ORD, "items": CMP_A, "keys": [list(k_ord(x)) for x in CMP_A],
  "ruleText": f"numbers in the order list <b>{', '.join(map(str, CMP_ORD))}</b> come first, in that order. Numbers not in the list go after them, smallest first.",
  "tags": [["1st", "2nd", "3rd"][_pos[x]] if x in _pos else "after" for x in CMP_A],
  "hint": "Each number now shows where it sits in the order list: 1st, 2nd, 3rd. An earlier place goes first. “after” means not in the list: it goes after every listed number, and between two of those the smaller goes first.",
  "start": "The sort asks about two numbers at a time. Answer by the rule.",
  "doneMsg": "Your rule had three cases: both listed, one listed, neither listed. The Code tab turns them into one key."},
 {"name": "Marks", "rule": "marks", "items": [list(s) for s in CMP_ST], "keys": [[-m, n] for n, m in CMP_ST],
  "ruleText": "higher marks first. Same marks: names A to Z.",
  "hint": "Compare the marks first: higher goes first. Only if the marks are equal, compare the names: A to Z.",
  "start": "The sort asks about two students at a time. Answer by the rule.",
  "doneMsg": "Big to small on marks, small to big on names: one rule, two directions."}]
GFG_A1, GFG_A2 = [2, 1, 2, 5, 7, 1, 9, 3, 6, 8, 8], [2, 1, 8, 3]
_p2 = {v: i for i, v in enumerate(GFG_A2)}
GFG_OUT = sorted(GFG_A1, key=lambda x: (_p2.get(x, len(GFG_A2)), x))
assert GFG_OUT == [2, 2, 1, 1, 8, 8, 3, 5, 6, 7, 9]
QO = ["plum", "ant", "grape", "bee", "kiwi"]
QO_OUT = sorted(QO, key=lambda w: (len(w), w))
assert QO_OUT == ["ant", "bee", "kiwi", "plum", "grape"]
QW = ["banana", "fig", "kiwi", "apple", "plum"]
QW_RULE = sorted(QW, key=lambda w: (-len(w), w))
assert QW_RULE == ["banana", "apple", "kiwi", "plum", "fig"]
QST = [("Lina", 64), ("Arun", 91), ("Zoya", 91), ("Bala", 64)]
assert sorted(QST, key=lambda s: (-s[1], s[0])) == [("Arun", 91), ("Zoya", 91), ("Bala", 64), ("Lina", 64)]
assert sorted(QST, key=lambda s: (s[1], s[0]), reverse=True) == [("Zoya", 91), ("Arun", 91), ("Lina", 64), ("Bala", 64)]
assert (-2_000_000_000 - 2_000_000_000 + 2**31) % 2**32 - 2**31 == 294967296
BW = ["plum", "fig", "kiwi", "apple", "date"]
BW_OUT = sorted(BW, key=lambda w: (len(w), w))
assert BW_OUT == ["fig", "date", "kiwi", "plum", "apple"]
assert sorted(BW, key=lambda w: (len(w), 0)) != BW_OUT and sorted(BW, key=lambda w: (-len(w), w)) != BW_OUT
BUILD_WORDS = dict(title="Step 3: from your answers to code", items=BW, target=BW_OUT,
 intro="Same rule, new words. Your two answers from Step 2 become the two blanks: first the length, then the tie-break. Fill them, then run the code.",
 tpl={"py": "words.sort(key=lambda w: ({0}, {1}))",
      "java": "Arrays.sort(words, (x, y) -> {\n    int c = {0};\n    if (c != 0) return c;\n    return {1};\n});",
      "cpp": "sort(words.begin(), words.end(),\n     [](const string& x, const string& y) {\n    if (x.size() != y.size())\n        return {0};\n    return {1};\n});"},
 slots=[{"label": "the first level: length", "right": "lenA", "opts": [
   {"id": "lenA", "py": "len(w)", "java": "Integer.compare(x.length(), y.length())", "cpp": "x.size() < y.size()", "msg": "this puts shorter words first."},
   {"id": "lenD", "py": "-len(w)", "java": "Integer.compare(y.length(), x.length())", "cpp": "x.size() > y.size()", "msg": "this puts longer words first, but the rule says shorter first."}]},
  {"label": "the tie-break, used only when the lengths are equal", "right": "wordA", "opts": [
   {"id": "wordA", "py": "w", "java": "x.compareTo(y)", "cpp": "x < y", "msg": "A to Z."},
   {"id": "wordD", "java": "y.compareTo(x)", "cpp": "x > y", "msg": "this breaks a tie Z to A; the rule says A to Z."},
   {"id": "none", "py": "0", "java": "0", "cpp": "false", "msg": "this gives every tie the same answer, so nothing puts plum, kiwi and date A to Z. (Python and Java leave them in the order they came in; C++ promises no order.)"}]}],
 doneMsg="The first blank is your Step 2 answer when the lengths differ; the second is your answer when they tie.")
_pa = {v: i for i, v in enumerate(GFG_A2)}
for d, t in (("last", None), ("zero", 0), ("neg", -1)):
    pass
assert sorted(GFG_A1, key=lambda x: (_pa.get(x, 0), x)) != GFG_OUT and sorted(GFG_A1, key=lambda x: (_pa.get(x, -1), x)) != GFG_OUT
assert sorted(GFG_A1, key=lambda x: (_pa.get(x, len(GFG_A2)), 0)) != GFG_OUT
BUILD_ORD = dict(title="Build the key", items=GFG_A1, target=GFG_OUT, order=GFG_A2,
 intro=f"<code>pos</code> maps each number in the order array to its place (2 → 0, 1 → 1, 8 → 2, 3 → 3) and <code>last</code> is {len(GFG_A2)}. Fill the two blanks, then run it.",
 tpl={"py": "a.sort(key=lambda x: (pos.get(x, {0}), {1}))",
      "java": "Arrays.sort(a, (x, y) -> {\n    int px = pos.getOrDefault(x, {0});\n    int py = pos.getOrDefault(y, {0});\n    if (px != py) return Integer.compare(px, py);\n    return {1};\n});",
      "cpp": "auto p = [&](int x) {\n    return pos.count(x) ? pos[x] : {0}; };\nsort(a.begin(), a.end(), [&](int x, int y) {\n    if (p(x) != p(y)) return p(x) < p(y);\n    return {1};\n});"},
 slots=[{"label": "the place of a number not in the order array", "right": "placeLast", "opts": [
   {"id": "placeLast", "py": "last", "java": "last", "cpp": "last", "msg": "after every real place."},
   {"id": "placeZero", "py": "0", "java": "0", "cpp": "0", "msg": "0 is also the place of 2, so unlisted numbers mix in with the 2s instead of going last."},
   {"id": "placeNeg", "py": "-1", "java": "-1", "cpp": "-1", "msg": "−1 comes before every real place, so unlisted numbers go first; the rule puts them last."}]},
  {"label": "the tie-break, for two numbers with the same place", "right": "valA", "opts": [
   {"id": "valA", "py": "x", "java": "Integer.compare(x, y)", "cpp": "x < y", "msg": "smallest first."},
   {"id": "valD", "py": "-x", "java": "Integer.compare(y, x)", "cpp": "x > y", "msg": "this puts unlisted numbers biggest first; the rule says smallest first."},
   {"id": "none", "py": "0", "java": "0", "cpp": "false", "msg": "every tie gets the same answer, so nothing puts the unlisted numbers smallest first. (Python and Java leave them as they came: 5, 7, 9, 6; C++ promises no order.)"}]}],
 doneMsg="That is the whole solution: one key, then the library sort.")
QREAD = {"py": "words.sort(key=lambda w: (-len(w), w))",
 "java": "Arrays.sort(words, (x, y) -> {\n    int c = Integer.compare(y.length(), x.length());\n    if (c != 0) return c;\n    return x.compareTo(y);\n});",
 "cpp": "sort(words.begin(), words.end(),\n     [](const string& x, const string& y) {\n    if (x.size() != y.size())\n        return x.size() > y.size();\n    return x < y;\n});"}
assert sorted(["kiwi", "banana", "fig", "plum"], key=lambda w: (-len(w), w)) == ["banana", "kiwi", "plum", "fig"]
CMP_LANG = [
 ["Small to big", "a.sort()", "Arrays.sort(a);", "sort(a.begin(), a.end());"],
 ["Big to small", "a.sort(reverse=True)", "Arrays.sort(b, Collections.reverseOrder());  // b is Integer[]", "sort(a.begin(), a.end(), greater<int>());"],
 ["Your own rule", "a.sort(key=lambda x: ...)", "Arrays.sort(b, (x, y) -> ...);  // b is Integer[]", "sort(a.begin(), a.end(), [](int x, int y) { return ...; });"]]

part("3.2", 3, "Comparators", "Sort ascending, descending and with a custom rule.",
 steps=[
  step("learn", "Learn",
   card("Sorting your way", "In 3.1 you sorted numbers small to big. Real problems want other orders: a leaderboard goes <b>big to small</b>, a word list goes <b>by length</b>, students go <b>by marks, and by name when marks tie</b>.", "The library sort handles every one of these. You only have to tell it one thing."),
   card("The one question a sort asks", "A sort never looks at the whole list at once. It picks <b>two items</b> and asks: <b>which goes first?</b> It moves them by your answer, then asks about another pair.", "Below, you answer for the sort. The rule is given; the sort decides which pair to ask about."),
   board("cmpsort", title="Step 1: you are the comparator", runs=CMP_RUNS),
   card("Small to big, big to small, in code", "Every language sorts small to big unless you say otherwise. For big to small you ask for the reverse order."),
   {"k": "langtable", "rows": CMP_LANG, "note": "Java can only take a rule for objects such as Integer[] or a List, not for an int[]. Python’s key= and the rule in Java and C++ come next."},
   card("A rule with two levels", f"Sort these words: <b>{', '.join(CMP_WORDS)}</b>. Rule: <b>shorter word first</b>. When two words have the same length, that level cannot decide, so a second level does: <b>A to Z</b>. The second level is the <b>tie-break</b>."),
   board("cmpsort", title="Step 2: a rule with a tie-break", runs=CMP_WRUN),
   card("Writing the rule in your language", "<b>Python</b> asks <i>what to sort by</i>: a <b>key</b> for each item. The key <code>(len(w), w)</code> is a pair, and pairs compare by the first part, then by the second on a tie.", "<b>Java</b> asks <i>which goes first</i>: <code>compare(x, y)</code> returns a negative number if x goes first, a positive number if y goes first, and 0 for a tie.", "<b>C++</b> asks <i>must x go first?</i>: <code>comp(x, y)</code> returns true only if x must go before y, and false for a tie."),
   board("cmpbuild", **BUILD_WORDS),
   sig("Spot a custom order", "Look for <b>“sort by …”</b> with something other than the value itself, <b>“if equal, then by …”</b>, <b>“in the order given by …”</b>, or records with several fields (name and marks, start and end). Each is a rule you write as a key or a comparator."),
   soft("Say it in an interview", "“The library sort is O(n log n); I just give it the rule. Here the rule is length, then alphabetical, so in Python the key is (len(w), w). In Java I’d return Integer.compare on the lengths and fall back to compareTo; in C++ I’d return true only when x must come first.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("cmpsort", chal=True, title="Answer for the sort", intro="New rules. The sort trusts every answer you give, so a wrong answer can leave the list out of order. Each tab has two tests.", runs=CMP_CH),
   {"k": "prompt", "h": "Want your own rules?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer for your own items and rules.", "text": P_VIZ("custom sorting rules: a sort that asks the learner which of two items goes first, under a rule the learner picks", ["The learner types a list of items (numbers, words, or name-and-marks pairs) and picks a rule: small to big, big to small, by length then A to Z, by marks high to low then name, or by the order of a second list.", "Run insertion sort one comparison at a time. For each comparison highlight the two items and ask the learner which goes first, then explain the rule's answer in one sentence.", "Show the key the rule gives each item (for example (length, word)), and count the comparisons."], "a list of items and a rule")},
   nxt("Code", "practice")),
  step("practice", "Code",
   card("The problem: sort by another array’s order", f"You get two arrays. Sort the first so that its numbers follow the order of the second. Numbers not in the second array go at the end, smallest first.", f"Example: <b>{GFG_A1}</b> by the order <b>{GFG_A2}</b> gives <b>{GFG_OUT}</b>."),
   card("Turn the three cases into one key", "Give each number its <b>place</b> in the order array: 2 is place 0, 1 is place 1, and so on. A number not in it gets place <b>len(order)</b>, after every real place. Sort by the pair <b>(place, number)</b>: the place puts listed numbers in order, and the number breaks the tie between unlisted ones.", "Look up the places in a map (value to place) built once, so each comparison is O(1). Total: O(m) to build it and O(n log n) to sort."),
   board("cmpbuild", **BUILD_ORD),
   card("The whole solution", "The same key, with the map built first. It sorts the array you pass in."),
   {"k": "code", "langs": CODE["relsort"], "cap": None},
   {"k": "prompt", "h": "Trace the code with an AI tutor", "blurb": "Copy this prompt into your favourite AI chat. It does the first few steps of a trace table for you, then asks you to fill in each next row and checks it by running the code. It uses the language you picked above.", "by": P_WALK("sorting an array by the order of another array, with a key of (place in the order, value)", CODE["relsort"], "the map of places, then for each comparison the two numbers, their places, and which goes first")},
   card("The lines that matter", "<b>The default place.</b> <code>pos.get(x, last)</code> (Java <code>getOrDefault</code>, C++ the <code>count</code> check) gives every unlisted number the same place, after all listed ones. Leave the default out and Python fails on an unlisted number, while C++’s <code>pos[x]</code> would quietly insert it with place 0, putting it first.", "<b>The tie-break.</b> Without the second part, unlisted numbers are not put smallest first. Python and Java keep them in the order they came in (their sorts are stable); C++ <code>sort</code> promises no order at all."),
   card("Two traps in Java and C++", "<b>Java:</b> do not return <code>x - y</code>. For x = −2,000,000,000 and y = 2,000,000,000 it overflows to <b>294,967,296</b>, a positive number, so the order comes out wrong. Use <code>Integer.compare(x, y)</code>.", "<b>C++:</b> use <code>&lt;</code>, never <code>&lt;=</code>. The comparator must return false for equal items; <code>&lt;=</code> breaks that rule and <code>sort</code> can crash or read past the array."),
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    order(f"Sort these by length first, and A to Z when the lengths tie: {', '.join(QO)}. Put them in the final order.", QO_OUT, "Length 3: ant, bee (A to Z). Length 4: kiwi, plum. Length 5: grape."),
    mcq("What order does this give for [4, 1, 3, 2]?", "[4, 3, 2, 1]", ["[1, 2, 3, 4]", "[4, 1, 3, 2]"], "The key is the negative value, so larger numbers have smaller keys and come first.", code="sorted(a, key=lambda x: -x)"),
    mcq(f"Which rule gives the order <b>{', '.join(QW_RULE)}</b>?", "Longer words first; same length, A to Z", ["Shorter words first; same length, A to Z", "Longer words first; same length, Z to A", "A to Z only"], "banana (6), apple (5), then kiwi and plum (4) in A to Z order, then fig (3)."),
    mcq("Which rule does this code sort by?", "Longer words first; same length, A to Z", ["Shorter words first; same length, A to Z", "Longer words first; same length, Z to A", "A to Z only"], "The first level compares lengths the other way round, so longer comes first. The tie-break is plain A to Z.", code=QREAD),
    mcq("A Java comparator returns a <b>negative</b> number for compare(x, y). What does the sort do?", "Puts x before y", ["Puts y before x", "Treats x and y as equal", "Throws an error"], "Negative: x first. Positive: y first. Zero: a tie."),
    mcq("In C++, which comparator sorts big to small?", "return x > y;", ["return x >= y;", "return x < y;", "return x - y;"], "It must be true only when x must go first. >= is also true for equal items, which breaks sort’s rule; x - y is true for any two different numbers."),
    mcq(f"Students {', '.join(f'{n} {m}' for n, m in QST)}. Higher marks first, ties A to Z. Which plan works?", "Sort by the pair (minus marks, name)", ["Sort by the pair (marks, name), then reverse the whole order", "Sort by the pair (marks, name)", "Sort by minus marks only"], "Negating the marks flips only that level. Reversing the whole order flips both levels, so ties come out Z to A: Zoya before Arun. Marks alone leaves ties in no promised order."),
    mcq(f"Sort {GFG_A1} by the order {GFG_A2}, unlisted numbers last and smallest first. What comes right after the two 8s?", "3", ["5", "9", "2"], f"Result: {GFG_OUT}. The listed numbers come in the order 2, 1, 8, 3, then 5, 6, 7, 9."),
    mcq("Why is <code>return x - y;</code> a risky Java comparator?", "x − y can overflow and flip its sign", ["It sorts big to small", "Java needs a boolean", "It is slower than Integer.compare"], "−2,000,000,000 − 2,000,000,000 overflows to 294,967,296, which says y goes first when x is smaller."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("sorting ascending, descending and with a custom rule: Python key functions, Java comparators, C++ comparators, tie-breaks, sorting by the order of another array", "Sort ascending, descending and with a custom rule.", "Include questions in Python, Java and C++, and at least two on tie-breaks")},
   {"k": "link", "label": "Now try it yourself", "href": "#/p/3.2.1"}
  )])
part("3.2.1", 3, "Try it: Comparators", "Solve at least one problem on your own, from a blank page.",
   {"k": "card", "h": "Now try it yourself", "p": ["Reading and playing are not the same as solving a problem on your own. Interviews test whether you can write it, from a blank page, without help.", "Set a timer for 20 to 30 minutes and give the first problem a real try before you look anything up. If you get stuck, read a solution, then close it and write it again from memory the next day. Tick each one you try, and tick Revisit for any you want to come back to.", "On LeetCode: read the constraints, use the hints, and plan in a comment block before you code. Read the top discussions after.", "<b>Best on a laptop:</b> you will be writing code."]},
   prac(("791. Custom Sort String", "https://leetcode.com/problems/custom-sort-string/", "LeetCode · Try first"), ("Sort an array according to the order defined by another array", g("sort-array-according-order-defined-another-array"), "Target practice: write it without looking at the Code tab")),
   kind="try")

# ===== Topic 4 =====
def ivs(names, st, en): return [{"n": n, "s": s, "e": e} for n, s, e in zip(names, st, en)]
def inside(st, en, t, incl=False): return [i for i, (s, e) in enumerate(zip(st, en)) if s <= t and (t <= e if incl else t < e)]
def events(st, en, incl=False, names="ABCDEFG"):
    ev = [(s, 1, names[i]) for i, s in enumerate(st)] + [(e, -1, names[i]) for i, e in enumerate(en)]
    return sorted(ev, key=lambda x: (x[0], -x[1] if incl else x[1], x[2]))
L41_S, L41_E = [3, 1, 4], [5, 3, 8]
assert inside(L41_S, L41_E, 3) == [0]
EV41 = events(L41_S, L41_E)
assert [(t, d) for t, d, _ in EV41] == [(1, 1), (3, -1), (3, 1), (4, 1), (5, -1), (8, -1)]
SH41 = [3, 0, 5, 2, 1, 4]                      # shuffled order of the chips (indexes into the sorted events)
C41_S, C41_E = [6, 2, 4, 9], [8, 4, 6, 10]
assert inside(C41_S, C41_E, 6, incl=True) == [0, 2] and inside(C41_S, C41_E, 6) == [0]
EVC = events(C41_S, C41_E, incl=True)
assert [(t, d, n) for t, d, n in EVC][:3] == [(2, 1, "B"), (4, 1, "C"), (4, -1, "B")]
SHC = [5, 2, 7, 0, 4, 1, 6, 3]
# events bridge: run the real Python for every choice of blanks
EVT = "events = []\nfor s, e in zip(starts, ends):\n    events.append((s, {0}))\n    events.append((e, {1}))\n{2}"
EV_O = [[("p", "+1"), ("m", "-1")], [("m", "-1"), ("p", "+1")], [("full", "events.sort()"), ("time", "events.sort(key=lambda ev: ev[0])")]]
def _evrun(a, b, c):
    ns = {"starts": L41_S, "ends": L41_E}; exec(EVT.format(a, b, c), ns); return [f"({t}, {d:+d})" for t, d in ns["events"]]
EV_RES = {f"{x}|{y}|{z}": _evrun(a, b, c) for x, a in EV_O[0] for y, b in EV_O[1] for z, c in EV_O[2]}
EV_TGT = EV_RES["p|m|full"]
assert EV_TGT == ["(1, +1)", "(3, -1)", "(3, +1)", "(4, +1)", "(5, -1)", "(8, -1)"]
assert all(v != EV_TGT for k, v in EV_RES.items() if k != "p|m|full")
assert EV_RES["p|m|time"] == ["(1, +1)", "(3, +1)", "(3, -1)", "(4, +1)", "(5, -1)", "(8, -1)"]
BUILD_EV = dict(title="Step 4: events in code", items=[], target=EV_TGT, results=EV_RES, outLabel="The events list after the sort:",
 itemsText=f"starts = {L41_S}, ends = {L41_E}, with [s, e): someone leaving at 3 is gone at 3.",
 intro="Build the events list from the two arrays, then sort it. Fill the three blanks and run it.",
 tpl={"py": EVT.format("{0}", "{1}", "{2}"),
      "java": "List<int[]> ev = new ArrayList<>();\nfor (int i = 0; i < starts.length; i++) {\n    ev.add(new int[]{starts[i], {0}});\n    ev.add(new int[]{ends[i], {1}});\n}\n{2}",
      "cpp": "vector<pair<int, int>> ev;\nfor (int i = 0; i < (int)starts.size(); i++) {\n    ev.push_back({starts[i], {0}});\n    ev.push_back({ends[i], {1}});\n}\n{2}"},
 slots=[{"label": "what an arrival does to the count", "right": "p", "opts": [
   {"id": "p", "py": "+1", "java": "+1", "cpp": "+1", "msg": "+1."},
   {"id": "m", "py": "-1", "java": "-1", "cpp": "-1", "msg": "an arrival adds a person, so it is +1, not −1."}]},
  {"label": "what a departure does to the count", "right": "m", "opts": [
   {"id": "m", "py": "-1", "java": "-1", "cpp": "-1", "msg": "−1."},
   {"id": "p", "py": "+1", "java": "+1", "cpp": "+1", "msg": "a departure removes a person, so it is −1, not +1."}]},
  {"label": "how to sort the events", "right": "full", "opts": [
   {"id": "full", "py": "events.sort()", "java": "ev.sort((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));", "cpp": "sort(ev.begin(), ev.end());", "msg": "by time, then by the ±1."},
   {"id": "time", "py": "events.sort(key=lambda ev: ev[0])", "java": "ev.sort((a, b) -> Integer.compare(a[0], b[0]));", "cpp": "stable_sort(ev.begin(), ev.end(), [](auto& a, auto& b) { return a.first < b.first; });", "msg": "sorting by time alone leaves the two events at 3 in the order they were added: A’s arrival before B’s departure. With [s, e) the departure must come first."}]}],
 doneMsg="Sorting the pairs compares the time first, then the ±1, and −1 is smaller than +1: at 3 the departure (3, −1) comes before the arrival (3, +1). That is the [s, e) rule, for free.")
FMT_LANG = [
 ["Two arrays to pairs", "pairs = list(zip(starts, ends))", "int[][] pairs = new int[n][];\nfor (int i = 0; i < n; i++) pairs[i] = new int[]{starts[i], ends[i]};", "vector<pair<int,int>> pairs;\nfor (int i = 0; i < n; i++) pairs.push_back({starts[i], ends[i]});"],
 ["Pairs to two arrays", "starts = [s for s, e in pairs]\nends = [e for s, e in pairs]", "for (int i = 0; i < n; i++) { starts[i] = pairs[i][0]; ends[i] = pairs[i][1]; }", "for (auto [s, e] : pairs) { starts.push_back(s); ends.push_back(e); }"]]
# 4.1 quiz facts
Q1S, Q1E = [2, 3, 5], [3, 6, 7]; assert len(inside(Q1S, Q1E, 4)) == 1
Q2S, Q2E = [2, 4, 5], [6, 7, 9]; assert inside(Q2S, Q2E, 4) == [0, 1] and inside(Q2S, Q2E, 7) == [2]
Q3S, Q3E = [3, 1, 4], [5, 2, 6]
Q3_ORD = [f"{t}{'S' if d > 0 else 'E'}" for t, d, _ in events(Q3S, Q3E)]
assert Q3_ORD == ["1S", "2E", "3S", "4S", "5E", "6E"]
assert len(inside([1, 3], [3, 5], 3, incl=True)) == 2 and len(inside([1, 3], [3, 5], 3)) == 1
QP = [[4, 9], [1, 3], [2, 8]]
# ----- 4.2 data -----
MH = [[8, 10], [1, 3], [15, 18], [2, 6], [17, 20]]
MW = [[9, 12], [1, 4], [4, 7], [13, 15], [2, 3], [10, 11]]
def merge_closed(iv):
    out = []
    for s, e in sorted(iv):
        if out and out[-1][1] >= s: out[-1][1] = max(out[-1][1], e)
        else: out.append([s, e])
    return out
assert merge_closed(MH) == [[1, 6], [8, 10], [15, 20]] and merge_closed(MW) == [[1, 7], [9, 12], [13, 15]]
MT = "intervals.sort()\nmerged = []\nfor iv in intervals:\n    if not merged or {0}:\n        merged.append(iv)\n    else:\n        merged[-1][1] = {1}"
MB_IN = [[5, 7], [1, 5], [2, 3], [9, 12]]
MB_O = [[("lt", "merged[-1][1] < iv[0]"), ("le", "merged[-1][1] <= iv[0]"), ("gt", "merged[-1][1] > iv[0]")], [("max", "max(merged[-1][1], iv[1])"), ("new", "iv[1]"), ("min", "min(merged[-1][1], iv[1])")]]
def _mrun(a, b):
    ns = {"intervals": [x[:] for x in MB_IN]}; exec(MT.format(a, b), ns); return [f"[{s}, {e}]" for s, e in ns["merged"]]
M_RES = {f"{x}|{y}": _mrun(a, b) for x, a in MB_O[0] for y, b in MB_O[1]}
M_TGT = M_RES["lt|max"]
assert M_TGT == ["[1, 7]", "[9, 12]"] and all(v != M_TGT for k, v in M_RES.items() if k != "lt|max")
BUILD_MERGE = dict(title="Step 3: your decisions in code", items=[], target=M_TGT, results=M_RES, outLabel="merged after the loop:",
 itemsText=f"intervals = {MB_IN}. Touching intervals merge.",
 intro="The two decisions you made become the two blanks: when to start a new interval, and the new end when you merge. Fill them and run it.",
 tpl={"py": MT.format("{0}", "{1}"),
      "java": "Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));\nList<int[]> merged = new ArrayList<>();\nint[] last = null;          // the block being built\nfor (int[] iv : intervals) {\n    if (last == null || {0}) {\n        last = iv;\n        merged.add(last);\n    } else\n        last[1] = {1};\n}",
      "cpp": "sort(intervals.begin(), intervals.end());\nvector<vector<int>> merged;\nfor (auto& iv : intervals) {\n    if (merged.empty() || {0})\n        merged.push_back(iv);\n    else\n        merged.back()[1] = {1};\n}"},
 slots=[{"label": "when does the next interval start a new one?", "right": "lt", "opts": [
   {"id": "lt", "py": "merged[-1][1] < iv[0]", "java": "last[1] < iv[0]", "cpp": "merged.back()[1] < iv[0]", "msg": "a gap: the merged end is before the next start."},
   {"id": "le", "py": "merged[-1][1] <= iv[0]", "java": "last[1] <= iv[0]", "cpp": "merged.back()[1] <= iv[0]", "msg": "<= also starts a new interval when they touch ([1, 5] then [5, 7]), but touching intervals merge here."},
   {"id": "gt", "py": "merged[-1][1] > iv[0]", "java": "last[1] > iv[0]", "cpp": "merged.back()[1] > iv[0]", "msg": "this is the overlap test, so it starts a new interval exactly when it should merge."}]},
  {"label": "the end of the merged interval", "right": "max", "opts": [
   {"id": "max", "py": "max(merged[-1][1], iv[1])", "java": "Math.max(last[1], iv[1])", "cpp": "max(merged.back()[1], iv[1])", "msg": "the bigger end."},
   {"id": "new", "py": "iv[1]", "java": "iv[1]", "cpp": "iv[1]", "msg": "taking the new end shrinks [1, 5] to [1, 3] when [2, 3] sits inside it. Take the bigger end."},
   {"id": "min", "py": "min(merged[-1][1], iv[1])", "java": "Math.min(last[1], iv[1])", "cpp": "min(merged.back()[1], iv[1])", "msg": "the smaller end cuts the merged interval short. Take the bigger end."}]}],
 doneMsg="Sort by start, then one walk: O(n log n) time.")
PK_S, PK_E = [1, 2, 4, 7], [5, 6, 8, 9]
_c = 0; _cs = []
for t, d, _ in events(PK_S, PK_E): _c += d; _cs.append(_c)
PK_I = _cs.index(max(_cs)); assert max(_cs) == 3 and events(PK_S, PK_E)[PK_I][0] == 4
CL1 = [[9, 13], [5, 8], [1, 2], [16, 17], [21, 23], [17, 21], [13, 16], [2, 7]]
CL2 = [[21, 23], [17, 21], [5, 8], [1, 2], [16, 17], [2, 5], [13, 16], [9, 13]]
def clash(iv): return any(a[0] < b[1] and b[0] < a[1] for a, b in itertools.combinations(iv, 2))
assert clash(CL1) and not clash(CL2)
assert sum(a[0] < b[1] and b[0] < a[1] for a, b in itertools.combinations(CL1, 2)) == 1   # exactly one clashing pair
_bylen = sorted(CL1, key=lambda x: (x[1] - x[0], x[0]))
assert not any(a[0] < b[1] and b[0] < a[1] for a, b in zip(_bylen, _bylen[1:]))   # sorting by length hides the clash
assert all(not (CL1[i][0] < CL1[i + 1][1] and CL1[i + 1][0] < CL1[i][1]) for i in range(len(CL1) - 1))   # and the input order hides it too
QS = [[2, 5], [1, 4], [3, 6]]; assert sorted(QS, key=lambda x: x[1]) == [[1, 4], [2, 5], [3, 6]]
QSORT = {"py": "intervals = [[2, 5], [1, 4], [3, 6]]\nintervals.sort(key=lambda x: x[1])",
 "java": "int[][] intervals = {{2, 5}, {1, 4}, {3, 6}};\nArrays.sort(intervals, (a, b) -> Integer.compare(a[1], b[1]));",
 "cpp": "vector<vector<int>> intervals{{2, 5}, {1, 4}, {3, 6}};\nsort(intervals.begin(), intervals.end(),\n     [](const vector<int>& a, const vector<int>& b) {\n         return a[1] < b[1];\n     });"}
assert merge_closed([[1, 3], [3, 4], [6, 8]]) == [[1, 4], [6, 8]]
QMX = [(1, 5), (2, 6), (4, 8), (10, 12)]
_cnt = {t: sum(1 for s, e in QMX if s <= t <= e) for t in (1, 2, 4, 10)}
assert max(_cnt, key=_cnt.get) == 4 and _cnt[4] == 3
assert max_nonoverlap(NO, lambda x: x[1]) == 3 and max_nonoverlap(NO, lambda x: x[0]) == 2

part("4.1", 4, "Input formats and events", "Read the different input formats for intervals.",
 steps=[
  step("learn", "Learn",
   card("A visitor log", "A café writes down when each visitor arrives and leaves. Each visit is an <b>interval</b>: a <b>start</b> and an <b>end</b>. Typical questions: who is inside at 4 o’clock? When is it busiest? Do any two visits overlap?", "Interval problems hand you the same log in different shapes. This part is about reading them; the next one solves the questions."),
   card("Drawing an interval", "Draw each visit as a bar on a timeline, from its start to its end. One rule must be stated: is someone still inside <b>at</b> the end time?", "Here the answer is no: <b>[s, e)</b> means inside from s up to, but not including, e. The open circle at the end of a bar shows that."),
   board("ivlab", title="Step 1: pairs", tasks=[{"mode": "draw", "src": "pairs", "iv": ivs("ABC", L41_S, L41_E), "lo": 0, "hi": 10,
     "q": "The log as a list of <b>pairs</b>, one [start, end] per visitor (A, B, C):", "fmt": "visits = [[3, 5], [1, 3], [4, 8]]",
     "start": "Draw A first: tap its start on the timeline, then its end.", "doneMsg": "All three drawn. In the pairs format each visitor’s start and end sit together."}]),
   card("Two arrays", f"The same log can come as <b>two arrays</b>: <code>starts = {L41_S}</code> and <code>ends = {L41_E}</code>. Visitor i is <b>starts[i] to ends[i]</b>: the index pairs them.", "So never sort one array on its own: that breaks the pairs. (Sorting both separately is fine only when you no longer care who is who, as you will see with events.)"),
   board("ivlab", title="Step 2: who is inside?", tasks=[{"mode": "inside", "bars": True, "iv": ivs("ABC", L41_S, L41_E), "t": 3, "lo": 0, "hi": 10,
     "q": "Same log, from the two arrays. The red line is t = 3.", "fmt": f"starts = {L41_S}\nends   = {L41_E}",
     "start": "Tap each visitor inside at t = 3, then Check.", "doneMsg": "B leaves at 3, so with [s, e) B is gone at 3, while A, arriving at 3, is inside."}]),
   card("Events", "Asking “who is inside?” at every moment is slow. Only two kinds of moment change the answer: an <b>arrival</b> (+1) and a <b>departure</b> (−1). List both for every visitor and sort them by time: these are the <b>events</b>.", "Walk the events in order, add the ±1, and the running count is how many are inside until the next event."),
   board("ivlab", title="Step 3: put the events in order", tasks=[{"mode": "events", "iv": ivs("ABC", L41_S, L41_E), "lo": 0, "hi": 10, "shuffle": SH41,
     "q": "Each visitor gives two events. Tap them in the order they happen.", "start": "Find the earliest event.", "doneMsg": "In order, with the count after each. At 3 two things happen; with [s, e) the departure goes first, so the count never wrongly shows B and A together."}]),
   board("cmpbuild", runLabel="Run it", testLabel="The events come out in the right order", **BUILD_EV),
   card("Three shapes, one log", "Pairs keep each visitor together; LeetCode usually gives these. Two arrays are pairs split by index; GeeksforGeeks often uses them (entry and exit times). Events you build yourself when you only need counts, not who is who.", "Converting between pairs and two arrays is one loop:"),
   {"k": "langtable", "rows": FMT_LANG},
   soft("Say it in an interview", "“First I’ll pin down the input: pairs or two arrays, and whether the end time is included. If someone leaves at 3 and another arrives at 3, are both inside at 3? With an exclusive end I sort departures before arrivals at the same time.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("ivlab", chal=True, title="Now the end is included", intro="A new log, and a different rule: <b>[s, e]</b>, so someone is still inside at their end time. Each tab has two tests.", tasks=[
    {"name": "Who is inside", "mode": "inside", "conv": "incl", "iv": ivs("ABCD", C41_S, C41_E), "t": 6, "lo": 0, "hi": 10,
     "q": "Read the two arrays (there is no picture this time).", "fmt": f"starts = {C41_S}\nends   = {C41_E}", "goal": "Pick exactly the visitors inside at t = 6",
     "hint": "The bars are drawn now. Look at who starts or ends exactly at 6.", "start": "Tap each visitor inside at t = 6, then Check."},
    {"name": "Event order", "mode": "events", "conv": "incl", "iv": ivs("ABCD", C41_S, C41_E), "lo": 0, "hi": 10, "shuffle": SHC,
     "q": "Same log. Tap the events in the order to process them.", "goal": "Put all 8 events in the right order", "bars": True, "doneMsg": "With [s, e] the arrivals at 4 and 6 come before the departures, so at 4 both B and C count as inside, just as the rule says.",
     "hint": "Two times have two events each. With [s, e], someone leaving at that time is still inside at that time.", "start": "Find the earliest event."}]),
   {"k": "prompt", "h": "Want your own logs?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer for your own intervals.", "text": P_VIZ("interval input formats: pairs, two arrays and events, with a choice of [s, e) or [s, e]", ["The learner types intervals as pairs or as two arrays and picks whether the end is included.", "Draw each interval as a bar on a timeline, with an open or filled circle at the end.", "Show the same log in all three formats side by side, and a slider for t that lists who is inside.", "Build the sorted events list with the running count, ordering ties by the chosen rule."], "intervals and a rule for the end")},
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq(f"A visitor log as two arrays: start = {Q1S}, end = {Q1E}, end not included. How many are inside at t = 4?", str(len(inside(Q1S, Q1E, 4))), ["0", "2", "3"], "Visitor 0 [2, 3) has left, visitor 1 [3, 6) is inside, visitor 2 [5, 7) has not arrived."),
    multi(f"start = {Q2S} (included), end = {Q2E} (not included). Who is inside at t = 4?", ["Person 0", "Person 1"], ["Person 2", "No one"], "Person 0 is [2, 6) and person 1 arrives at 4. Person 2 arrives at 5."),
    mcq("Same log. Who is inside at t = 7?", "Person 2 only", ["Persons 1 and 2", "Person 1 only", "No one"], "Person 1 is [4, 7): with the end not included, they are gone at 7. Person 2 is [5, 9)."),
    order(f"starts = {Q3S}, ends = {Q3E}. Put the events in the order a timeline processes them (S = start, E = end).", Q3_ORD, "Sort all six times: 1, 2, 3, 4, 5, 6. Index pairs them: visitor 1 is [1, 2]."),
    mcq("Do the visits [07:15, 08:00] and [07:45, 08:30] overlap?", "Yes: both cover 07:45 to 08:00", ["No: they start at different times", "Only if the end is included", "No: the second starts after the first one’s start"], "The second starts at 07:45, before the first ends at 08:00, so 07:45 to 08:00 is shared."),
    mcq(f"The pairs {QP} as two arrays?", "starts = [4, 1, 2], ends = [9, 3, 8]", ["starts = [1, 2, 4], ends = [3, 8, 9]", "starts = [4, 9, 1], ends = [3, 2, 8]"], "Keep the order and split each pair: index i holds the i-th pair. Sorting each array separately breaks the pairs."),
    mcq("Two visits [1, 3] and [3, 5], ends included. How many are inside at t = 3?", "2", ["1", "0"], "With [s, e], the first visitor is still inside at 3 and the second has arrived. With [s, e) it would be 1."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("interval input formats: pairs, two parallel arrays, events with +1 and -1, and included versus excluded end times", "Read the different input formats for intervals.", "Always state whether the end time is included")},
   {"k": "link", "label": "Next: 4.2 Sorting and traversal", "href": "#/p/4.2"}
  )])

part("4.2", 4, "Sorting and traversal", "Pick the sort key and the traversal for an interval problem.",
 steps=[
  step("learn", "Learn",
   card("From reading to solving", "In 4.1 you read intervals in three shapes. Most interval problems are solved the same way: <b>sort</b> them, then <b>walk</b> them once. The skill is picking the order and what to keep while walking."),
   card("The problem: merge meetings", f"A calendar has meetings {', '.join(f'[{s}, {e}]' for s, e in MH)}. Merge every group that overlaps into one block. Here meetings that only touch ([4, 7] after [1, 4]) also merge.", "Do it by hand first."),
   board("ivmerge", mode="hand", iv=MH, lo=0, hi=20, title="Step 1: merge by hand"),
   card("Sort by start", "By hand you hunted across all pairs. Sort by <b>start</b> and the hunt disappears: a meeting can only overlap the block you are building, because every block before it ended before this block began.", "So walk once: each next meeting either <b>merges</b> into the current block or <b>starts a new one</b>."),
   board("ivmerge", mode="walk", iv=MW, lo=0, hi=16, title="Step 2: one walk, one decision per meeting"),
   board("cmpbuild", runLabel="Run it", testLabel="The code gives the right merged list", **BUILD_MERGE),
   card("A second walk: the busiest moment", "“At most how many meetings at once?” needs no merging. Use the events from 4.1: sort them, walk them, keep the running count, and remember the highest.", "The count goes up only at an arrival, so the peak is always right after one."),
   board("ivlab", title="Step 4: find the peak", tasks=[{"mode": "peak", "iv": ivs("ABCD", PK_S, PK_E), "lo": 0, "hi": 10, "peak": PK_I,
     "q": f"starts = {PK_S}, ends = {PK_E}, with [s, e).", "start": "The counts are hidden. Tap the event you think leaves the most inside.", "doneMsg": "One sort of 2n events and one walk: O(n log n)."}]),
   card("One more key: by end", f"To keep the <b>most meetings with no overlap</b>, sort by <b>end</b> and take each meeting that starts at or after the end of the last one you kept (with [s, e), touching is fine). Finishing early leaves the most room. For {', '.join(map(str, NO))}: by end you keep {max_nonoverlap(NO, lambda x: x[1])}, by start only {max_nonoverlap(NO, lambda x: x[0])}, because (1, 4) blocks two shorter ones."),
   {"k": "table", "plain": True, "head": ["Question", "Sort by", "Walk"], "rows": [
     ["Merge overlapping intervals", "start", "extend the last block or start a new one"],
     ["Do any two overlap?", "start", "check each neighbouring pair"],
     ["Most at once", "events by time", "running count, keep the highest"],
     ["Most that do not overlap", "end", "keep one if it starts at or after the last kept end"]]},
   sig("Spot an interval problem", "Words like <b>meetings, bookings, time slots, ranges, schedules</b> mean intervals. “Merge”, “overlap”, “conflict”, “rooms needed”, “busiest” tell you which row of the table above to use. Ask whether touching intervals overlap before you write the comparison."),
   soft("Say it in an interview", "“I’ll sort by start, so a new interval can only overlap the last merged one. Then one pass: if it starts after the merged end I start a new block, otherwise I extend the end to the bigger of the two. That’s O(n log n) for the sort and O(n) for the walk.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("clash", title="Any clash?", intro="A program does not see a picture. It gets a list of meetings and can only compare two at a time. Meetings are [s, e): one that ends at 3 and one that starts at 3 do not clash. Each tab has two tests.", scen=[
    {"name": "Clash?", "iv": CL1, "lo": 0, "hi": 24, "goal": "Do any two of these meetings clash?"},
    {"name": "Another day", "iv": CL2, "lo": 0, "hi": 24, "goal": "And these?"}]),
   {"k": "prompt", "h": "Want other meetings?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer for your own intervals.", "text": P_VIZ("interval problems solved by sorting and one walk: merge intervals, any two overlap, and the most intervals open at once", ["The learner types intervals and picks a problem.", "Show the intervals as bars, sort them by the right key, then step through the walk one interval or event at a time, with a one-line reason for each step.", "Let the learner pick the sort key first and show what goes wrong with a bad key."], "intervals")},
   nxt("Code", "practice")),
  step("practice", "Code",
   card("Merge intervals", "Sort by start, then one walk. It sorts the list you pass in."),
   {"k": "code", "langs": CODE["merge"], "cap": None},
   {"k": "prompt", "h": "Trace the code with an AI tutor", "blurb": "Copy this prompt into your favourite AI chat. It does the first few steps of a trace table for you, then asks you to fill in each next row and checks it by running the code. It uses the language you picked above.", "by": P_WALK("merging overlapping intervals: sort by start, then extend or start a new block", CODE["merge"], "the current interval, the merged list, and whether the step merged or started a new block")},
   card("The lines that matter", "<b>&lt; or &lt;=.</b> The test “last merged end &lt; next start” starts a new block only when there is a gap, so touching intervals merge. If the problem says touching ones stay apart, it becomes &lt;=.", "<b>max.</b> The new end is the bigger of the two ends: a short interval inside a long one must not shrink it."),
   card("Most at once", "Build the events, sort them (time, then −1 before +1 for [s, e)), and keep the running count."),
   {"k": "code", "langs": CODE["maxover"], "cap": None},
   {"k": "prompt", "h": "Trace this one too", "blurb": "The same tutor prompt, for the events walk.", "by": P_WALK("the most intervals open at once, with sorted +1 and -1 events", CODE["maxover"], "the event, count and best")},
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("Intervals [5, 10], [1, 3], [2, 6] are to be merged. Which sort first?", "By start", ["By end", "By length", "Sort the starts and the ends separately"], "By start, each interval can only overlap the block being built. By end, [1, 10] would come after [5, 6] although it starts first, so a block you closed could still need it. Sorting starts and ends separately loses which end belongs to which start."),
    mcq("What order does this give?", "[[1, 4], [2, 5], [3, 6]]", ["[[3, 6], [2, 5], [1, 4]]", "[[1, 4], [3, 6], [2, 5]]", "[[2, 5], [1, 4], [3, 6]]"], "The key is the end, x[1]: 4, 5, 6.", code=QSORT),
    mcq("Match each problem to its sort: merge intervals, most non-overlapping intervals, most open at once.", "start; end; events by time", ["end; start; events by time", "start; events by time; end", "events by time; end; start"], "Merge walks by start, keeping the most uses earliest end, and the count walks the events."),
    mcq("Merge [[1, 3], [3, 4], [6, 8]], where touching intervals merge. What is merged after each interval?", "[1, 3] → [1, 4] → [1, 4], [6, 8]", ["[1, 3] → [1, 3], [3, 4] → [1, 3], [3, 4], [6, 8]", "[1, 3] → [1, 3] → [1, 3], [6, 8]"], "[3, 4] touches [1, 3], so the end grows to 4. [6, 8] starts after 4: a new block."),
    mcq("Intervals with both ends included: [1, 5], [2, 6], [4, 8], [10, 12]. At which of these times are the most people present?", "4", ["1", "2", "10"], f"At 4, three intervals cover it: [1, 5], [2, 6], [4, 8]. At 1 only one, at 2 two, at 10 one."),
    mcq("At most how many of [1, 5), [2, 6), [4, 8), [7, 9) are open together?", "3", ["2", "4"], "At t = 4: [1, 5), [2, 6) and [4, 8). [1, 5) has closed by 7."),
    mcq("After sorting meetings by start, which pairs must you check to know whether any two clash?", "Only each neighbouring pair", ["Every pair", "Only the first and last", "Only pairs with the same length"], "If any two clash, then some neighbouring pair clashes too: n − 1 checks after an O(n log n) sort."),
    mcq("Meetings [1, 3) and [3, 5). Do they clash?", "No", ["Yes"], "The first ends at 3, exactly when the second starts. With [s, e) nobody is in both at once."),
    mcq(f"Which key lets you keep the most meetings with no overlap from {', '.join(map(str, NO))}?", "End", ["Start", "Length"], f"By end: (2, 3), (3, 5), (5, 7) keeps {max_nonoverlap(NO, lambda x: x[1])}. By start, (1, 4) comes first and blocks two others: {max_nonoverlap(NO, lambda x: x[0])}."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("choosing the sort key and the traversal for interval problems: merge intervals, any two overlap, the most intervals at once, the most non-overlapping intervals", "Pick the sort key and the traversal for an interval problem.", "Always state whether touching intervals overlap")},
   {"k": "link", "label": "Now try it yourself", "href": "#/p/4.2.1"}
  )])
part("4.2.1", 4, "Try it: Intervals", "Solve at least one problem on your own, from a blank page.",
   {"k": "card", "h": "Now try it yourself", "p": ["Reading and playing are not the same as solving a problem on your own. Interviews test whether you can write it, from a blank page, without help.", "Set a timer for 20 to 30 minutes and give a problem a real try before you look anything up. If you get stuck, read a solution, then close it and write it again from memory the next day. Tick each one you try, and tick Revisit for any you want to come back to.", "On LeetCode: read the constraints, use the hints, and plan in a comment block before you code. Read the top discussions after.", "<b>Best on a laptop:</b> you will be writing code."]},
   prac(("Find the point where maximum intervals overlap", g("find-the-point-where-maximum-intervals-overlap"), "Try first"), ("Check if any two intervals overlap", g("check-if-any-two-intervals-overlap-among-a-given-set-of-intervals"), "Try first"), ("56. Merge Intervals", "https://leetcode.com/problems/merge-intervals/", "LeetCode · Target practice: write it without looking at the Code tab"), ("252. Meeting Rooms (Premium)", "https://leetcode.com/problems/meeting-rooms/", "LeetCode Premium · Try first"), ("253. Meeting Rooms II (Premium)", "https://leetcode.com/problems/meeting-rooms-ii/", "LeetCode Premium · Try first")),
   kind="try")

# ===== Topic 5 =====
def _tp(a, t):
    l, r = 0, len(a) - 1
    while l < r:
        if a[l] + a[r] == t: return f"{l} and {r}"
        if a[l] + a[r] < t: l += 1
        else: r -= 1
assert _tp([2, 2, 3, 5], 4) == "0 and 1"
part("5.1", 5, "Two sum on a sorted array", "Say why sorting helps, which pointer moves for a given sum, and code it.",
 steps=[
  step("learn", "Learn",
   {"k": "card", "h": "The problem", "p": ["You have a <b>sorted</b> array and a target. Find two numbers in it that add up to the target.", "Example: <code>[1, 2, 4, 5, 7, 9]</code> with target <b>12</b>. The answer is 5 and 7."]},
   {"k": "card", "h": "The slow way", "p": ["Check every pair. With 6 numbers that is 15 pairs. With 1000 numbers it is almost 500,000, so the work grows like N².", "Does the sorted order let us skip most of those checks? Play with it and see."]},
   board("pairtoy", arr=sortedA, target=12),
   {"k": "card", "h": "What a check tells you", "p": ["Look at the smallest and the largest number. <b>Too small:</b> even the biggest partner cannot save the small one, so it is out. <b>Too big:</b> even the smallest partner cannot save the big one, so it is out. Equal means you are done.", "Each check throws one number away, so you need at most n − 1 checks. That is O(n)."]},
   {"k": "card", "h": "Why it has to be sorted", "p": ["Everything above leans on one fact: the right end is the biggest and the left end is the smallest. Shuffle the array and that stops being true. The challenge shows what happens."]},
   sig("Spot a two-pointer problem", "A <b>sorted</b> array (or one you may sort) and a question about a <b>pair</b>: two numbers with a given sum or difference, the pair closest to a target, or whether any pair works. Pairs taken from <b>both ends</b> point here too: reversing, checking a palindrome.", "If the problem wants the pair’s <b>original positions</b> and the array is not sorted, sorting loses them: keep the positions with the values, or use a hash map later in the course."),
   soft("Say it in an interview", "“The array is sorted, so I keep one pointer at each end. If the sum is too small, the left number can never pair with anything, so I move left up. If it is too big, I move right down. Each step discards one number, so it is O(n) with O(1) space.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("ptrchallenge", title="Be the pointers", intro=["The pointers start at both ends. Each press is one check of the two numbers under them. Throw away numbers until you find the pair, so that all three tests pass."], scenarios=[
     {"name": "Sorted, target 12", "arr": sortedA, "target": 12},
     {"name": "Another sorted one", "arr": [2,3,5,8,11,14,18], "target": 22},
     {"name": "Unsorted", "arr": shuf, "target": 12, "failNote": "The numbers are not sorted, so the right end is not the biggest. A too-small sum no longer proves the left number is useless, and the pointers walk past the pair 5 + 7. Sort first, then use pointers."}],
     predict={"q": "The ends of <code>[1, 2, 4, 5, 7, 9]</code> sum to 10. The target is 12. Which number can you safely throw away?", "o": ["1 (the left one)", "9 (the right one)", "Neither, you must check more pairs"], "a": "1 (the left one)", "why": "1 is paired with the biggest number there is, and 10 is still too small, so 1 cannot be in any answer. Now play it out."}),
   {"k": "prompt", "h": "Want other inputs?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer where you type your own array and target.", "text": P_VIZ("the two-pointer technique for two sum on a sorted array", ["The learner types a sorted array and a target.", "L and R pointers shown on the array, with the current sum and one sentence saying which number is thrown away and why that is safe.", "A Step button and a Play button, and a counter of checks used against the n - 1 maximum.", "A second mode that takes an unsorted array and shows the same moves missing a valid pair."], "the array and target")},
   nxt("Code it and practise", "practice")),
  step("practice", "Code",
   {"k": "card", "h": "The code", "p": ["Each pass moves one pointer, so it is O(n) after sorting. If the array is not sorted, sort first: that costs O(n log n), and you will see sorting in Topic 3."]},
   {"k": "code", "langs": CODE["two_sum"], "cap": None},
   {"k": "card", "h": "LeetCode wants indexes", "p": ["This code returns the two values. LeetCode 167 (Two Sum II) asks for their <b>1-based indexes</b> instead, so return <code>[l + 1, r + 1]</code>. Read what a problem asks you to return before you code."]},
   {"k": "prompt", "h": "Trace the code with an AI tutor", "blurb": "Copy this prompt into your favourite AI chat. It does the first few steps of a trace table for you, then asks you to fill in each next row and checks it by running the code. It uses the language you picked above.", "by": P_WALK("the two-pointer technique for two sum on a sorted array", CODE["two_sum"], "the left and right pointers, the sum, and whether it moved left, moved right or stopped")},
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("The array is sorted in descending order: [9, 7, 5, 4, 2, 1], target 12. The two ends sum to 10, too small. Which pointer moves?", "R moves left (toward larger values)", ["L moves right", "Stop"], "In a descending array the large values are at the left, so to raise the sum the right pointer has to move toward them. What matters is which side holds the bigger values."),
    mcq("With duplicates: [2, 2, 3, 5], target 4. Which pair does the pointer method find?", "2 and 2 (indexes 0 and 1)", ["No pair, duplicates break it", "2 and 3", "It loops forever"], f"5 + 2 is too big, so R moves; 3 + 2 is too big, so R moves; 2 + 2 = 4 at indexes {_tp([2, 2, 3, 5], 4)}. Duplicates are fine: each check still rules out one number."),
    mcq("Why does this method need a sorted array?", "Order tells us which number can be thrown away after a check", ["It makes the loop shorter", "It uses less memory"], "Without order, a too-small sum proves nothing about the left number."),
    mcq("An array has 1000 numbers. At most how many checks does the pointer method need?", "999", ["1000 × 999 / 2", "500", "10"], "Each check discards one number, and it stops when one is left."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("the two-pointer technique for two sum on a sorted array", "Say why sorting helps, which pointer moves for a given sum, and code it.", "Include one question on a descending array and one on an array with duplicate values.")},
   {"k": "link", "label": "Now try it yourself", "href": "#/p/5.1.1"}
  )])
part("5.1.1", 5, "Try it: Two sum on a sorted array", "Solve at least one problem on your own, from a blank page.",
   {"k": "card", "h": "Now try it yourself", "p": ["Reading and playing are not the same as solving a problem on your own. Interviews test whether you can write it, from a blank page, without help.", "Pick the first problem below and give it a real try before you look anything up: about 20 minutes. If you get stuck, read a solution, then close it and write it again from memory the next day. Tick each one you try.", "<b>Best on a laptop:</b> you will be writing code."]},
   prac(("Two pointers technique: the problem and solution on GeeksforGeeks", g("two-pointers-technique"), "Read, then code it yourself"), ("Two Sum II, sorted input (LeetCode)", "https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/", "Target practice"), ("125. Valid Palindrome", "https://leetcode.com/problems/valid-palindrome/", "LeetCode"), ("344. Reverse String", "https://leetcode.com/problems/reverse-string/", "LeetCode")),
   kind="try")
# ----- 5.2 data -----
TS_IN, TS_T = [12, 3, 4, 1, 6, 9], 24
TS_A = sorted(TS_IN)
assert [c for c in itertools.combinations(TS_IN, 3) if sum(c) == TS_T] == [(12, 3, 9)]
def _walk1(a, t):   # find-one walk: returns (triplet, checks incl. the found check)
    n, ch = len(a), 0
    for i in range(n - 2):
        l, r = i + 1, n - 1
        while l < r:
            ch += 1; s = a[l] + a[r]
            if s == t - a[i]: return (a[i], a[l], a[r]), ch
            if s < t - a[i]: l += 1
            else: r -= 1
assert _walk1(TS_A, TS_T) == ((3, 9, 12), 7) and math.comb(6, 3) == 20 and math.comb(5, 2) == 10
def _tfix(sec): return "instant" if sec < 0.01 else f"{sec:.1f} seconds" if sec < 1 else _tsec(sec)
CMP_FIX = [[f"{n:,}" if n < 10**4 else _cc(n), (f"{math.comb(n, 3):,}" if math.comb(n, 3) < 10**7 else _cc(math.comb(n, 3))), _tfix(math.comb(n, 3) / 10**8),
            (f"{(n - 1) * (n - 2) // 2:,}" if n < 10**4 else _cc((n - 1) * (n - 2) // 2)), _tfix((n - 1) * (n - 2) / 2 / 10**8)] for n in [6, 100, 1000, 10**4, 10**5]]
assert CMP_FIX[3][4] == "0.5 seconds" and CMP_FIX[2][4] == "instant"
assert sum(6 - 2 - i_ for i_ in range(6 - 2)) == (6 - 1) * (6 - 2) // 2 == 10
# bridge: the two decisions become the two blanks
TS_TPL = "a.sort()\nfor i in range(len(a) - 2):\n    l, r = {0}, len(a) - 1\n    need = {1}\n    while l < r:\n        s = a[l] + a[r]\n        if s == need:\n            res = [a[i], a[l], a[r]]\n            break\n        elif s < need:\n            l += 1\n        else:\n            r -= 1\n    if res: break"
TB_IN, TB_T = [5, 2, 13, 10, 3, 6], 19
TB_O = [[("i1", "i + 1"), ("zero", "0"), ("i", "i")], [("diff", "target - a[i]"), ("tgt", "target"), ("neg", "a[i] - target")]]
def _tbrun(x, y):
    ns = {"a": TB_IN[:], "target": TB_T, "res": None}; exec(TS_TPL.format(x, y), ns)
    return [str(v) for v in ns["res"]] if ns["res"] else ["no triplet"]
TB_RES = {f"{xi}|{yi}": _tbrun(x, y) for xi, x in TB_O[0] for yi, y in TB_O[1]}
TB_TGT = TB_RES["i1|diff"]
assert TB_TGT == ["3", "6", "10"] and all(v != TB_TGT for k, v in TB_RES.items() if k != "i1|diff")
assert TB_RES["zero|diff"] == ["3", "3", "13"] and TB_RES["i1|tgt"] == ["2", "6", "13"] and TB_RES["i1|neg"] == ["no triplet"]
assert [c for c in itertools.combinations(TB_IN, 3) if sum(c) == TB_T] == [(10, 3, 6)]
BUILD_TS = dict(title="Step 3: your two decisions in code", items=[], target=TB_TGT, results=TB_RES, outLabel="The triplet it returns:",
 itemsText=f"a = {TB_IN}, target = {TB_T}.",
 intro="When you fixed a number, you decided two things: where the pair search starts, and what the pair must add up to. Those are the two blanks. Fill them and run it.",
 tpl={"py": TS_TPL.format("{0}", "{1}").replace("res = [a[i], a[l], a[r]]\n            break", "return a[i], a[l], a[r]").replace("\n    if res: break", "\nreturn None"),
      "java": "Arrays.sort(a);\nfor (int i = 0; i < a.length - 2; i++) {\n    int l = {0}, r = a.length - 1;\n    int need = {1};\n    while (l < r) {\n        int s = a[l] + a[r];\n        if (s == need)\n            return new int[]{a[i], a[l], a[r]};\n        else if (s < need) l++;\n        else r--;\n    }\n}\nreturn null;",
      "cpp": "sort(a.begin(), a.end());\nfor (int i = 0; i + 2 < (int)a.size(); i++) {\n    int l = {0}, r = a.size() - 1;\n    int need = {1};\n    while (l < r) {\n        int s = a[l] + a[r];\n        if (s == need)\n            return {a[i], a[l], a[r]};\n        else if (s < need) l++;\n        else r--;\n    }\n}\nreturn {};"},
 slots=[{"label": "where the pair search starts", "right": "i1", "opts": [
   {"id": "i1", "py": "i + 1", "java": "i + 1", "cpp": "i + 1", "msg": "right after the fixed number."},
   {"id": "zero", "py": "0", "java": "0", "cpp": "0", "msg": "starting at 0 lets the pair use the fixed number itself: 3 + 3 + 13 counts the 3 twice. Start right after i."},
   {"id": "i", "py": "i", "java": "i", "cpp": "i", "msg": "starting at i lets L sit on the fixed number, so 3 + 3 + 13 counts the 3 twice. Start at i + 1."}]},
  {"label": "what the pair must add up to", "right": "diff", "opts": [
   {"id": "diff", "py": "target - a[i]", "java": "target - a[i]", "cpp": "target - a[i]", "msg": "what is left after the fixed number."},
   {"id": "tgt", "py": "target", "java": "target", "cpp": "target", "msg": "the pair alone adds up to 19 (6 + 13), so with the fixed 2 the triplet makes 21. The pair needs target − a[i]."},
   {"id": "neg", "py": "a[i] - target", "java": "a[i] - target", "cpp": "a[i] - target", "msg": "that is negative here, so no pair ever matches. The pair needs target − a[i]."}]}],
 doneMsg="Fix a number, then two sum on the numbers after it, with the target reduced by the fixed number.")
TC1 = [-4, -1, -1, 0, 1, 2]; TC2 = [-2, 0, 0, 2, 2]
assert TC1 == sorted([-1, 0, 1, 2, -1, -4]) and triplets(TC1, 0, True) == [(-1, -1, 2), (-1, 0, 1)] and triplets(TC2, 0, True) == [(-2, 0, 2)]
assert len(triplets(TC2, 0, False)) == 2   # without skipping, (-2, 0, 2) comes out twice
# 4 sum: fix two, then two sum
assert sum(1 for _ in itertools.combinations(range(8), 2)) == 28
# count triangles: fix the largest side c = a[k]; if a[l] + a[r] > c then every l' in [l, r) works with r
def _tri_count(a):
    a = sorted(a); n = len(a); c = 0
    for k in range(n - 1, 1, -1):
        l, r = 0, k - 1
        while l < r:
            if a[l] + a[r] > a[k]: c += r - l; r -= 1
            else: l += 1
    return c
import random as _rnd
_rt = _rnd.Random(3)
for _ in range(300):
    _a = [_rt.randint(1, 12) for _ in range(_rt.randint(0, 8))]
    assert _tri_count(_a) == sum(1 for x, y, z in itertools.combinations(sorted(_a), 3) if x + y > z)
part("5.2", 5, "Triplets as two sum", "Reduce a bigger problem to two sum.",
 steps=[
  step("learn", "Learn",
   card("The problem", "In <a href=\"#/p/5.1\">5.1</a> you found <b>two</b> numbers that add up to a target. Now find <b>three</b>.", f"Example: <code>{TS_IN}</code> with target <b>{TS_T}</b>. The answer is 12 + 3 + 9."),
   board("tripick", arr=TS_IN, target=TS_T, title="Step 1: find it by hand", intro=f"Target <b>{TS_T}</b>. Tap any three numbers to see their sum."),
   card("Count the work", f"A program cannot see the answer at a glance. To be sure, it tries triplets one by one: {math.comb(6, 3)} of them for 6 numbers. That is the same count you met with the chocolate packets in 3.1, and it grows like <b>n³</b>."),
   {"k": "table", "plain": True, "head": ["Numbers n", "Triplets", "Time to check them all"], "note": "Triplets = n × (n − 1) × (n − 2) / 6, at 10⁸ checks a second.", "rows": TRIP_ROWS[3:]},
   card("Fix one number", f"Suppose the answer uses 1. Then the other two must add up to {TS_T} − 1 = <b>{TS_T - 1}</b>. That is two sum, and you can do two sum in one pass on a sorted array.", f"So sort first: <b>{', '.join(map(str, TS_A))}</b>. Fix each number in turn, from the left, and run two sum on the numbers <b>after</b> it."),
   board("tripwalk", arr=TS_A, target=TS_T, title="Step 2: fix one, then two sum"),
   card("What one pass settles", f"While 1 was fixed, four checks ruled out every pair after it. That settled all {math.comb(5, 2)} triplets that use 1. So when 3 is fixed, its partners only come from the numbers after it: any triplet with 1 is already done.", "Each fixed number costs one two sum pass, at most n checks. n fixed numbers make about <b>n² / 2</b> checks: <b>O(n²)</b>, plus O(n log n) for the sort."),
   {"k": "table", "plain": True, "head": ["n", "Every triplet", "Time", "Fix one + two sum", "Time"], "note": "Fix one + two sum: at most (n − 1)(n − 2) / 2 checks, at 10⁸ a second.", "rows": CMP_FIX},
   board("cmpbuild", runLabel="Run it", testLabel="The code returns the right triplet", **BUILD_TS),
   sig("Spot a fix-one problem", "The problem asks for <b>three (or four) numbers</b> with a condition on their <b>sum</b>: a triplet that adds up to a target, the triplet closest to a target, how many triplets make a triangle. Fix one, and the rest is a pair problem you know."),
   card("Variations: what changes?", "<b>Four numbers:</b> fix two with two loops, then two sum on the rest: O(n³).", "<b>Closest to a target:</b> the same walk, but keep the closest sum seen instead of stopping at an exact match. Two numbers closest to zero is the pair version: two pointers with target 0, where a negative sum moves L, a positive sum moves R, and you remember the sum nearest 0.", "<b>Count triangles</b> (a + b &gt; c): fix the <b>largest</b> side c. If a[l] + a[r] &gt; c, then every number from l up to r − 1 also works with a[r], so count r − l pairs at once and move R. Otherwise move L.", "<b>Every different triplet</b> (LeetCode 3Sum): the same walk, but keep going after a find, and skip repeated values so no triplet comes out twice. The challenge is this one."),
   soft("Say it in an interview", "“I’ll sort, then fix each number in turn. For a fixed a[i], the other two must add up to target − a[i], which is two sum on the part after i, so I use two pointers. That is O(n) per fixed number, O(n²) in all, with O(1) extra space besides the sort.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("tripwalk", mode="chal", title="Every different triplet", intro="Now find <b>every</b> triplet that adds up to 0, the way LeetCode 3Sum asks. Two triplets with the same values count once. Each tab has three tests.", scen=[
     {"name": "3Sum example", "arr": TC1, "target": 0},
     {"name": "More repeats", "arr": TC2, "target": 0}]),
   {"k": "prompt", "h": "Want other arrays?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer for your own numbers.", "text": P_VIZ("three sum: sort, fix each number in turn, then run two sum with two pointers on the numbers after it", ["The learner types an array and a target.", "Show the sorted array with the fixed number, L and R marked, the needed pair sum (target minus the fixed number), and one sentence for each move saying why it is safe.", "A mode that lists every different triplet, showing when a repeated fixed number or a repeated pair is skipped.", "A counter of checks next to the number of triplets a brute-force search would try."], "the array and target")},
   nxt("Code", "practice")),
  step("practice", "Code",
   card("Every different triplet", "This is the version LeetCode 3Sum asks for (there the target is 0). It sorts the array you pass in."),
   {"k": "code", "langs": CODE["three_sum"], "cap": None},
   {"k": "prompt", "h": "Trace the code with an AI tutor", "blurb": "Copy this prompt into your favourite AI chat. It does the first few steps of a trace table for you, then asks you to fill in each next row and checks it by running the code. It uses the language you picked above.", "by": P_WALK("three sum: fix one number, then two sum with two pointers on the rest, skipping repeated values", CODE["three_sum"], "the fixed index i, the pointers l and r, the pair sum s against need, and the triplets found so far")},
   card("The lines that matter", "<b>need = target − a[i]</b> turns the triplet into a pair problem. <b>l = i + 1</b> keeps the fixed number out of the pair and skips pairs already settled.", "<b>The two skips.</b> If a[i] equals the number before it, every triplet it could make was already found: <code>continue</code>. That is the Skip button in the challenge.", "After a find, the inner <code>while</code> moves l past copies of the value just used. In the challenge you did this by hand: when the same triplet came up again, you moved on without recording it."),
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("In 3Sum (target 0), after you fix x = a[i] in the sorted array, what is the next subproblem?", "Find two numbers after index i that add up to −x", ["Find a subarray before index i that adds up to x", "Count how many times x appears", "Try all combinations of three numbers"], "The other two must make up what is left: 0 − x. Pairs with numbers before i were settled when those numbers were fixed."),
    mcq("What is the main reason to sort before the two-pointer search?", "So a too-small or too-big sum tells you which pointer to move", ["So repeated values sit side by side", "So the triplets come out in order", "So binary search works"], "Without order a check proves nothing about either number. Repeats sitting together is a real bonus that makes skipping them easy, but the pointers need the order first."),
    mcq("Why does the pair search start at i + 1 and not at 0?", "Triplets using an earlier number were all checked when that number was fixed", ["Starting at 0 would be O(n³)", "The numbers before i are always negative", "It is only to save memory"], "Each earlier fixed number settled every triplet it is in. Starting at 0 would also let the pair use a[i] itself."),
    mcq("Total time for fix one + two sum (sort once, then one two-pointer pass per fixed number)?", "O(n²)", ["O(n)", "O(n³)", "O(n log n)"], "n fixed numbers, each with an O(n) pass. The O(n log n) sort is smaller."),
    mcq("How would you find four numbers that add up to a target?", "Fix two numbers with two loops, then two sum on the rest: O(n³)", ["Fix one number, then two sum on the rest: O(n²)", "Two pointers on the whole array: O(n)", "Sort, then binary search four times: O(log n)"], "Each extra number adds one more loop around the two sum: about n² pairs fixed, an O(n) pass each. Fixing one number leaves three to find, not two. (Fixing one and running 3Sum on the rest is the same method, O(n) × O(n²) = O(n³).)"),
    mcq("Array [−1, 0, 1, 2, −1, −4], target 0. Without skipping repeats, how many triplets does the method report?", str(len(triplets(Z, 0, False))), ["2", "4", "6"], f"It reports {', '.join(str(t) for t in triplets(Z, 0, False))}: (−1, 0, 1) comes out twice, once for each −1."),
    mcq("Same array with repeats skipped. How many different triplets?", str(len(triplets(Z, 0, True))), ["1", "3", "4"], "(−1, −1, 2) and (−1, 0, 1)."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("reducing three sum and four sum to two sum: sort, fix one number, then two pointers on the rest", "Reduce a bigger problem to two sum.", "Include one question on skipping repeated values and one on the closest-sum variation.")},
   {"k": "link", "label": "Now try it yourself", "href": "#/p/5.2.1"}
  )])
part("5.2.1", 5, "Try it: Pairs and triplets", "Solve at least one problem on your own, from a blank page.",
   {"k": "card", "h": "Now try it yourself", "p": ["Reading and playing are not the same as solving a problem on your own. Interviews test whether you can write it, from a blank page, without help.", "Walk through the first one, then set a timer for 20 to 30 minutes and give the others a real try before you look anything up. If you get stuck, read a solution, then close it and write it again from memory the next day. Tick each one you try, and tick Revisit for any you want to come back to.", "On LeetCode: read the constraints, use the hints, and plan in a comment block before you code. Read the top discussions after.", "<b>Best on a laptop:</b> you will be writing code."]},
   prac(("Find a triplet that sums to a given value", g("find-a-triplet-that-sum-to-a-given-value"), "See the solution first: walk through it"), ("15. 3Sum", "https://leetcode.com/problems/3sum/", "LeetCode · Medium · Target practice: write it without looking at the Code tab"), ("Count triangles", g("find-number-of-triangles-possible"), "Try first"), ("611. Valid Triangle Number", "https://leetcode.com/problems/valid-triangle-number/", "LeetCode · Medium · Try first"), ("Two elements whose sum is closest to zero", g("two-elements-whose-sum-is-closest-to-zero"), "Try first")),
   kind="try")

# ===== Topic 6 =====
# ----- 6.1 data -----
CF_A = [2, 0, 1, 2, 0, 1, 1, 0, 2, 1]
assert [CF_A.count(v) for v in (0, 1, 2)] == [3, 4, 3]
def _home_swaps(a, b):
    a = a[:]; i = 0; s = 0
    while i < len(a):
        h_ = a[i] - b
        if a[i] != a[h_]: a[i], a[h_] = a[h_], a[i]; s += 1
        else: i += 1
    assert a == sorted(a); return s
HM_A = [3, 7, 1, 6, 2, 5, 4]
HM_C1 = [4, 0, 6, 2, 5, 1, 3]; HM_C2 = [25, 23, 27, 21, 24, 22, 26]
assert sorted(HM_A) == list(range(1, 8)) and sorted(HM_C1) == list(range(7)) and sorted(HM_C2) == list(range(21, 28))
assert _home_swaps(HM_A, 1) == 5 and _home_swaps(HM_C1, 0) == 5 and _home_swaps(HM_C2, 21) == 5
# a cycle of length k needs k - 1 swaps, so n - (number of cycles) <= n - 1
def _cycles(a, b):
    seen, c = set(), 0
    for s in range(len(a)):
        if s in seen: continue
        c += 1; j = s
        while j not in seen: seen.add(j); j = a[j] - b
    return c
assert all(_home_swaps(a, b) == len(a) - _cycles(a, b) for a, b in [(HM_A, 1), (HM_C1, 0), (HM_C2, 21)])
import math as _m
SP_ROWS = [[_cc(n), _cc(round(n * _m.log2(n))), _cc(2 * n)] for n in (10**3, 10**6, 10**8)]
assert SP_ROWS[1] == ["10⁶", "2×10⁷", "2×10⁶"], SP_ROWS
# bridge 6.1: the two moves of the home walk become two blanks
HB_IN = [3, 5, 2, 1, 4]
HB_TPL = "i = 0\nwhile i < len(a):\n    if a[i] == i + 1:\n        i += 1\n    else:\n        home = {0}\n        a[i], a[home] = a[home], a[i]\n        {1}"
HB_O = [[("m1", "a[i] - 1"), ("v", "a[i]"), ("i1", "i + 1")], [("stay", "pass"), ("next", "i += 1")]]
def _hbrun(x, y):
    import sys as _s
    a = HB_IN[:]; ns = {"a": a}; code_ = HB_TPL.format(x, y).replace("while i < len(a):", "while i < len(a):\n    _n[0] += 1\n    if _n[0] > 200: raise TimeoutError")
    ns["_n"] = [0]
    try: exec(code_, ns)
    except IndexError: return ["crash: index 5 is past the end"]
    except TimeoutError: return ["never stops"]
    return [str(v) for v in a]
HB_RES = {f"{p}|{q}": _hbrun(x, y) for p, x in HB_O[0] for q, y in HB_O[1]}
assert HB_RES["m1|stay"] == ["1", "2", "3", "4", "5"] and all(v != HB_RES["m1|stay"] for k_, v in HB_RES.items() if k_ != "m1|stay"), HB_RES
BUILD_HOME = dict(title="Step 3: your moves in code", items=[], target=HB_RES["m1|stay"], results=HB_RES, outLabel="The array after the code runs:",
 itemsText=f"a = {HB_IN}: the values 1 to 5.",
 intro="On the board you made two decisions: where the value at i goes, and what to do after a swap. Those are the two blanks.",
 tpl={"py": HB_TPL,
      "java": "int i = 0;\nwhile (i < a.length) {\n    if (a[i] == i + 1) {\n        i++;\n    } else {\n        int home = {0};\n        int t = a[i];\n        a[i] = a[home];\n        a[home] = t;\n        {1}\n    }\n}",
      "cpp": "int i = 0;\nwhile (i < (int)a.size()) {\n    if (a[i] == i + 1) {\n        i++;\n    } else {\n        int home = {0};\n        swap(a[i], a[home]);\n        {1}\n    }\n}"},
 slots=[{"label": "the home of the value at i", "right": "m1", "opts": [
   {"id": "m1", "py": "a[i] - 1", "java": "a[i] - 1", "cpp": "a[i] - 1", "msg": "value v lives at index v − 1."},
   {"id": "v", "py": "a[i]", "java": "a[i]", "cpp": "a[i]", "msg": "value 5 would go to index 5, but the last index is 4. Indexes start at 0, so value v lives at index v − 1."},
   {"id": "i1", "py": "i + 1", "java": "i + 1", "cpp": "i + 1", "msg": "i + 1 is the next cell, not the value’s home. The home comes from the value: a[i] − 1."}]},
  {"label": "after a swap", "right": "stay", "opts": [
   {"id": "stay", "py": "pass  # stay at i", "java": "// stay at i", "cpp": "// stay at i", "msg": "the value that came back needs a home too."},
   {"id": "next", "py": "i += 1", "java": "i++;", "cpp": "i++;", "msg": "the value that came back to index i has not been sent home, and i never comes back to it. Stay at i after a swap."}]}],
 doneMsg="Send the value at i to index a[i] − 1, and stay at i until the value there is home.")
part("6.1", 6, "Special sort", "Use extra information about the data to avoid a general sort.",
 steps=[
  step("learn", "Learn",
   card("The problem", "Needs: the card on facts about your data in <a href=\"#/p/2.2\">2.2</a>, and sorting from <a href=\"#/p/3.1\">3.1</a>.", "A general sort works for any values, so it cannot use anything about them. It costs <b>O(n log n)</b>. Sometimes the problem tells you more: the values are only 0, 1 and 2, or they are exactly the numbers 1 to n. Then you can sort in <b>O(n)</b>."),
   board("countfill", arr=CF_A, title="Step 1: only 0, 1 and 2", intro="Ten numbers, and each is 0, 1 or 2. Instead of sorting, count each value, then write them back in order.", doneMsg="One pass to count and one to write back: about 20 steps for 10 numbers, so <b>O(n)</b>. This is <b>count and replace</b>."),
   card("When you may count and replace", "Only when the numbers are <b>just numbers</b>. If each 0, 1 or 2 is the status of an order that also has a customer and an amount, writing back plain 0s loses the orders. Then you have to move the real items.", "It also needs <b>few possible values</b>: a count for each one. Marks from 0 to 100 are fine; prices up to 10⁹ are not."),
   card("Values 1 to n", f"Now the array holds the numbers 1 to n, each once: <code>{HM_A}</code>. Sorted, 1 sits at index 0, 2 at index 1, and so on. So the value tells you where it belongs: <b>value v lives at index v − 1</b>. Call that its <b>home</b>."),
   board("homes", arr=HM_A, base=1, title="Step 2: send each value home", intro="i starts at index 0. If the value at i is not home, tap its home cell to swap it there. If it is home, move i on."),
   card("Why this is O(n)", "Every swap puts one value at its home, and a value at home never moves again. So there are at most <b>n − 1</b> swaps, and i walks the array once: <b>O(n)</b> time and <b>O(1)</b> extra space.", "Sairam calls this the <b>index approach</b>: the values double as indexes."),
   {"k": "table", "plain": True, "head": ["n", "General sort, about n log n", "Two passes, 2n"], "note": "Steps, roughly. At 10⁸ steps a second and n = 10⁸, the sort takes about 27 seconds and the two passes about 2.", "rows": SP_ROWS},
   board("cmpbuild", runLabel="Run it", testLabel="The code sorts the array", **BUILD_HOME),
   board("classify", title="Step 4: which trick fits?", intro="For each job, pick the fastest way that is allowed.", opts=["Count and replace", "Send each value home", "General sort"], items=[
     {"t": "One million exam marks, each a whole number from 0 to 100. Sort them.", "a": "Count and replace", "why": "Only 101 possible values, so count each mark and write them back: O(n).",
      "no": {"Send each value home": "Many students share a mark, so a mark has no single home index.", "General sort": "That works, but it costs O(n log n). Only 101 possible values: you can do better."}},
     {"t": "The numbers 1 to 50,000 in some order, each once. Sort them in place.", "a": "Send each value home", "why": "Each value has exactly one home, index v − 1. At most n − 1 swaps, no extra array.",
      "no": {"Count and replace": "It would work, but it needs an extra array of 50,000 counts, and the job says in place. Each value appears once, so it can go straight home.", "General sort": "That works, but it costs O(n log n). The values tell you their own positions."}},
     {"t": "Orders, each with a status of 0, 1 or 2 plus a customer and an amount. Put them in status order.", "a": "General sort", "why": "Counting would write back plain statuses and lose the customers and amounts. Sort the orders by status, with a key or comparator as in 3.2.",
      "no": {"Count and replace": "Writing back plain 0s, 1s and 2s loses the customer and amount on each order.", "Send each value home": "Many orders share a status, so a status has no single home index."}},
     {"t": "Prices of a million products, anything from 1 to 10⁹ rupees.", "a": "General sort", "why": "Too many possible values to count, and prices repeat and leave gaps, so no value has a home.",
      "no": {"Count and replace": "A count for every possible price is 10⁹ slots, far more than the million prices.", "Send each value home": "Prices repeat and leave gaps, so a price is not an index."}},
     {"t": "Only 0s, 1s and 2s, as plain numbers.", "a": "Count and replace", "why": "Three possible values and nothing else attached: count, then write back.",
      "no": {"Send each value home": "Many cells share the value 0, so 0 has no single home index.", "General sort": "That works, but it costs O(n log n) when three counts are enough."}}]),
   sig("Spot a special-sort problem", "The statement limits the <b>values</b>: only 0, 1 and 2 (or three colours), marks in a small range, or <b>“the numbers 1 to n”</b> (or 0 to n − 1). A small range points to counting. 1 to n points to the index approach: value v belongs at index v − 1."),
   soft("Say it in an interview", "“The values are only 1 to n, so I don’t need a general sort. Value v belongs at index v − 1. I walk i through the array and keep swapping a[i] to its home until the value at i is home. Each swap settles one value, so it is O(n) time and O(1) space.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("homes", mode="chal", title="Where is home now?", intro="Same idea, different values. Work out where each value belongs. Each tab has three tests.", scen=[
     {"name": "Values 0 to 6", "arr": HM_C1, "base": 0},
     {"name": "Roll numbers 21 to 27", "arr": HM_C2, "base": 21}]),
   {"k": "prompt", "h": "Want other arrays?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer for your own numbers.", "text": P_VIZ("sorting an array that holds the numbers 1 to n by sending each value to its home index v - 1 (swap until the value at i is home, then move i)", ["The learner types a list holding 1 to n in any order.", "Show i, the value at i and its home index, and one sentence per swap saying which value went home.", "A swap counter against the n - 1 maximum.", "A second mode that counts 0s, 1s and 2s and writes them back."], "the array")},
   nxt("Code", "practice")),
  step("practice", "Code",
   card("Count and replace", "Two passes: count each value, then write them back. Only for plain numbers with few possible values."),
   {"k": "code", "langs": CODE["sort012"], "cap": None},
   card("Send each value home", "For the numbers 1 to n. Stay at i after a swap: the value that came back needs its home too."),
   {"k": "code", "langs": CODE["place_home"], "cap": None},
   {"k": "prompt", "h": "Trace the code with an AI tutor", "blurb": "Copy this prompt into your favourite AI chat. It does the first few steps of a trace table for you, then asks you to fill in each next row and checks it by running the code. It uses the language you picked above.", "by": P_WALK("sorting the numbers 1 to n by sending each value to index value - 1", CODE["place_home"], "the index i, the value a[i], its home index, the array after each swap, and whether i moved")},
   card("The line that matters", "<b>home = a[i] − 1</b>, and moving i only when a[i] is already home. Moving i after every swap can leave the value that came back out of place.", "On LeetCode the same idea solves problems such as <b>first missing positive</b>: place each value home, then the first index whose value is wrong tells you the answer. You will meet that family later in the course."),
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq("Sorted result of [2, 0, 1, 2, 0, 1, 1] by count and replace?", "[0, 0, 1, 1, 1, 2, 2]", ["[0, 0, 1, 1, 2, 2, 2]", "[2, 2, 1, 1, 1, 0, 0]"], "Two 0s, three 1s, two 2s."),
    mcq("Which fact lets count and replace beat a general sort?", "There are only a few possible values, and they are plain numbers", ["The array is nearly sorted", "The array is very long", "The values are all different"], "You need one counter per possible value, and writing back plain values must not lose anything."),
    mcq("An array holds 1 to n. Where does the value 4 belong?", "Index 3", ["Index 4", "Index 0", "Wherever it is now"], "Value v belongs at index v − 1."),
    mcq("An array holds the numbers 0 to n − 1. Where does the value 4 belong?", "Index 4", ["Index 3", "Index 5"], "Now the smallest value is 0, at index 0, so value v belongs at index v."),
    mcq(f"Sending values home in {HM_A}: how many swaps in all?", str(_home_swaps(HM_A, 1)), ["7", "3", "6"], "Every swap sends one value home for good, and values already home never move. Here 5 swaps sort all 7."),
    mcq("The walk can stay at the same i for several swaps. Why is it still O(n)?", "Each swap settles one value for good, so there are at most n − 1 swaps in total", ["The inner loop runs at most twice", "i jumps ahead after each swap", "It is not O(n); it is O(n²)"], "Count the total work: at most n − 1 swaps plus n moves of i."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("special sort: count and replace for a few known values, and the index approach for the numbers 1 to n", "Use extra information about the data to avoid a general sort.", "Include one question on when count and replace is not allowed and one on the values 0 to n - 1.")},
   {"k": "link", "label": "Now try it yourself", "href": "#/p/6.1.1"}
  )])
_TRY = lambda extra: {"k": "card", "h": "Now try it yourself", "p": ["Reading and playing are not the same as solving a problem on your own. Interviews test whether you can write it, from a blank page, without help.", extra, "On LeetCode: read the constraints, use the hints, and plan in a comment block before you code. Read the top discussions after.", "<b>Best on a laptop:</b> you will be writing code."]}
part("6.1.1", 6, "Try it: Special sort", "Solve at least one problem on your own, from a blank page.",
   _TRY("Walk through the two solutions first, then set a timer for 20 to 30 minutes and write Sort Colors yourself. If you get stuck, read a solution, then close it and write it again from memory the next day. Tick each one you try, and tick Revisit for any you want to come back to."),
   prac(("Sort an array of 0s, 1s and 2s", g("sort-an-array-of-0s-1s-and-2s"), "See the solution first: read and walk through it"),
        ("75. Sort Colors", "https://leetcode.com/problems/sort-colors/", "LeetCode · Medium · Target practice: count and replace"),
        ("Sort an array that holds the values 1 to n", g("sort-array-contain-1-n-values"), "See the solution first: read and walk through it")),
   kind="try")

# ===== Topic 7 =====
# ----- 7.1 data -----
RW_A = [0, 3, 0, 5, 8, 0, 2]
def _mz(a):
    a = a[:]; w = 0
    for r in range(len(a)):
        if a[r] != 0: a[w], a[r] = a[r], a[w]; w += 1
    return a
assert _mz(RW_A) == [3, 5, 8, 2, 0, 0, 0]
def _dnf(a):
    a = a[:]; lo = mid = 0; hi = len(a) - 1; st = 0
    while mid <= hi:
        st += 1
        if a[mid] == 0: a[lo], a[mid] = a[mid], a[lo]; lo += 1; mid += 1
        elif a[mid] == 1: mid += 1
        else: a[mid], a[hi] = a[hi], a[mid]; hi -= 1
    return a, st
DN_A = [1, 2, 0, 2, 1, 0]
assert _dnf(DN_A) == (sorted(DN_A), len(DN_A))
RW_C1 = [7, 2, 9, 4, 3, 6, 8]; RW_C2 = [2, 0, 2, 1, 1, 0, 2]
assert _dnf(RW_C2) == (sorted(RW_C2), 7)
def _evens(a):
    a = a[:]; w = 0
    for r in range(len(a)):
        if a[r] % 2 == 0: a[w], a[r] = a[r], a[w]; w += 1
    return a
assert _evens(RW_C1) == [2, 4, 6, 8, 3, 9, 7]   # evens keep their order; the odds do not
# bridge 7.1
MB_IN = [4, 0, 0, 7, 0, 1]
MB_TPL = "w = 0\nfor r in range(len(a)):\n    if {0}:\n        a[w], a[r] = a[r], a[w]\n        {1}"
MB_O = [[("rn", "a[r] != 0"), ("wn", "a[w] != 0"), ("rz", "a[r] == 0")], [("w1", "w += 1"), ("none", "pass"), ("wr", "w = r")]]
def _mbrun(x, y):
    ns = {"a": MB_IN[:]}; exec(MB_TPL.format(x, y), ns); return [str(v) for v in ns["a"]]
MB_RES = {f"{p}|{q}": _mbrun(x, y) for p, x in MB_O[0] for q, y in MB_O[1]}
assert MB_RES["rn|w1"] == ["4", "7", "1", "0", "0", "0"] and all(v != MB_RES["rn|w1"] for k_, v in MB_RES.items() if k_ != "rn|w1"), MB_RES
BUILD_MZ = dict(title="Step 2: your two moves in code", items=[], target=MB_RES["rn|w1"], results=MB_RES, outLabel="The array after the code runs:",
 itemsText=f"a = {MB_IN}.",
 intro="On the board, r read every number and you decided two things: which numbers to keep, and what happens to w after a keep. Those are the two blanks.",
 tpl={"py": MB_TPL.replace("{1}", "{1}"),
      "java": "int w = 0;\nfor (int r = 0; r < a.length; r++) {\n    if ({0}) {\n        int t = a[w];\n        a[w] = a[r];\n        a[r] = t;\n        {1}\n    }\n}",
      "cpp": "int w = 0;\nfor (int r = 0; r < (int)a.size(); r++) {\n    if ({0}) {\n        swap(a[w], a[r]);\n        {1}\n    }\n}"},
 slots=[{"label": "which numbers to keep", "right": "rn", "opts": [
   {"id": "rn", "py": "a[r] != 0", "java": "a[r] != 0", "cpp": "a[r] != 0", "msg": "r reads; a non-zero is kept."},
   {"id": "wn", "py": "a[w] != 0", "java": "a[w] != 0", "cpp": "a[w] != 0", "msg": "that looks at the write slot, not the number r is reading. Keep a number when a[r] is not zero."},
   {"id": "rz", "py": "a[r] == 0", "java": "a[r] == 0", "cpp": "a[r] == 0", "msg": "that keeps the zeros and moves them to the front. Keep the non-zeros: a[r] != 0."}]},
  {"label": "after a keep", "right": "w1", "opts": [
   {"id": "w1", "py": "w += 1", "java": "w++;", "cpp": "w++;", "msg": "the slot at w is now filled, so the next keep goes one to the right."},
   {"id": "none", "py": "pass  # w stays", "java": "// w stays", "cpp": "// w stays", "msg": "w never moves, so every kept number lands in slot 0 and pushes the one before it away. After a keep, w moves on."},
   {"id": "wr", "py": "w = r", "java": "w = r;", "cpp": "w = r;", "msg": "w jumps to r, past zeros that are still on the left. w should move one slot at a time: w += 1."}]}],
 doneMsg="r reads every number once; a keep swaps it to w and moves w on.")
part("7.1", 7, "Rearrange", "Use extra information to rearrange in place, and come up with the visual logic yourself.",
 steps=[
  step("learn", "Learn",
   card("The problem", "Needs: swapping from <a href=\"#/p/2.3\">2.3</a>, two pointers from <a href=\"#/p/5.1\">5.1</a>, and extra space from <a href=\"#/p/1.5\">1.5</a>.", f"Move every 0 to the end of the array, keep the other numbers in their order, and do it <b>in place</b>: no second array. <code>{RW_A}</code> becomes <code>{_mz(RW_A)}</code>."),
   card("The easy way uses extra space", "Copy the non-zeros into a new array, then fill the rest with zeros. That is O(n) time but also <b>O(n) extra space</b>. Can two pointers do it inside the same array?"),
   board("rw", arr=RW_A, kind="two", rule="nonzero", title="Step 1: read and write pointers", intro="<b>r</b> reads each number once, left to right. <b>w</b> marks where the next non-zero goes. For each number r reads, decide: keep it (swap it to w) or skip it."),
   card("The general idea", "Sairam’s rule: <b>track the position of one group</b> with w, and scan with the other pointer r. When r finds a number that belongs to the group, <b>swap it to w</b> and move w on. Everything left of w is finished.", "Here the group was “not zero”. Change the rule and the same code solves other problems: evens before odds, negatives before positives."),
   board("cmpbuild", runLabel="Run it", testLabel="The code moves the zeros to the end", **BUILD_MZ),
   card("Three groups: 0s, 1s and 2s in one pass", "In <a href=\"#/p/6.1\">6.1</a> you counted 0s, 1s and 2s. When the items carry other data you cannot count and write back, so move the real items instead, with <b>three</b> pointers.", "<b>lo:</b> where the next 0 goes. <b>hi:</b> where the next 2 goes, from the right. <b>mid:</b> the number being read. Between lo and mid sit the 1s; between mid and hi, numbers not read yet."),
   board("rw", arr=DN_A, kind="three", title="Step 3: three groups", intro="mid reads. A 0 swaps to lo, a 1 stays, a 2 swaps to hi. Watch what comes back from each swap."),
   card("The trap", "After a 2 swaps with hi, the number that comes back from hi has <b>never been read</b>, so mid must stay and read it. After a 0 swaps with lo, what comes back was already read (it is a 1, or the same cell), so mid moves on.", "This one-pass version is also known as the <b>Dutch national flag</b> problem."),
   card("Is the order kept?", "Kept numbers keep their order: they are swapped to w in the order r meets them. The others can get shuffled. In move zeros that does not matter, since they are all 0. For evens before odds, the odds may come out in a different order; if a problem asks to keep both orders, check whether this swap method is allowed."),
   sig("Spot a rearrange problem", "The words <b>in place</b>, <b>move all … to the end</b> (or front), <b>segregate</b>, <b>partition</b>, or <b>group by</b> a yes or no property (zero, even, negative). Two or three groups, one pass, no extra array: read and write pointers."),
   soft("Say it in an interview", "“I keep a write pointer w for where the next kept element goes, and a read pointer r that scans once. When a[r] belongs in the first group I swap it to w and move w. That is one pass, O(n) time, and O(1) extra space. For three groups I use lo, mid and hi, and after swapping with hi I don’t move mid, because that value is unread.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("rw", mode="chal", title="Come up with the logic", intro="New rules, same pointers. Each tab has two tests.", scen=[
     {"name": "Evens first", "arr": RW_C1, "kind": "two", "rule": "even"},
     {"name": "0s, 1s and 2s", "arr": RW_C2, "kind": "three"}]),
   {"k": "prompt", "h": "Want other arrays?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer for your own numbers.", "text": P_VIZ("rearranging in place with a read pointer r and a write pointer w (keep: swap a[r] to w and move w), and the three-pointer lo/mid/hi version for 0s, 1s and 2s", ["The learner types an array and picks a rule (not zero, even, negative, or 0s/1s/2s).", "Show r and w (or lo, mid and hi) on the array, with the finished part shaded, and one sentence per step saying why the number was kept, skipped or swapped.", "Point out when a 2 comes back from hi unread, so mid stays.", "A Step button and a Play button."], "the array and the rule")},
   nxt("Code", "practice")),
  step("practice", "Code",
   card("Move zeros to the end", "One pass with a read pointer and a write pointer."),
   {"k": "code", "langs": CODE["move_zeros"], "cap": None},
   card("0s, 1s and 2s in one pass", "lo, mid and hi. The loop runs while mid ≤ hi, because hi marks the last number not yet read."),
   {"k": "code", "langs": CODE["three_way"], "cap": None},
   {"k": "prompt", "h": "Trace the code with an AI tutor", "blurb": "Copy this prompt into your favourite AI chat. It does the first few steps of a trace table for you, then asks you to fill in each next row and checks it by running the code. It uses the language you picked above.", "by": P_WALK("moving zeros to the end with a read pointer and a write pointer", CODE["move_zeros"], "the read pointer r, the write pointer w, the value a[r], whether it was kept, and the array after each step")},
   card("The lines that matter", "<b>The keep test</b> (<code>a[r] != 0</code>, the same in all three languages) is the rule, and it is the only line that changes between move zeros, evens first and negatives first.", "In the three-pointer version, the 2 branch moves <b>hi only</b>. Moving mid there too is the classic bug: the number that came back from hi is skipped."),
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq(f"Move zeros in {RW_A} with r and w. What is the array after r has read the first 3 numbers (r = 0, 1, 2)?", " ".join(map(str, S3)), [" ".join(map(str, RW_A)), "3 5 0 0 8 0 2", "0 0 3 5 8 0 2"], "The 3 swaps into slot 0; the zeros at r = 0 and r = 2 are skipped."),
    mcq("And after r = 3?", " ".join(map(str, S4)), [" ".join(map(str, S3)), "3 5 8 0 0 0 2"], "The 5 swaps into slot 1, and w moves to 2."),
    mcq("Time and extra space of the read and write pointer method?", "O(n) time, O(1) space", ["O(n²) time, O(1) space", "O(n) time, O(n) space"], "One pass, in place."),
    mcq("To put the evens first, which line changes in the move zeros code?", "The keep test: a[r] % 2 == 0 instead of a[r] != 0", ["The swap", "w += 1", "The loop"], "Only the rule for which numbers to keep changes."),
    mcq("In the 0s, 1s and 2s pass, mid reads a 2 and swaps it with hi. What next?", "Move hi in; mid stays to read the number that came back", ["Move both hi and mid", "Move mid only", "Move lo"], "The number from hi has not been read yet."),
    mcq(f"Evens first in {RW_C1} with r and w. What comes out?", " ".join(map(str, _evens(RW_C1))), ["2 4 6 8 7 9 3", "2 4 6 8 9 3 7"], "The evens keep their order. The odds are swapped out of the way and end up 3, 9, 7, not 7, 9, 3."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("rearranging in place with a read pointer and a write pointer, and the lo/mid/hi pass for 0s, 1s and 2s", "Use extra information to rearrange in place, and come up with the visual logic yourself.", "Include one question that predicts the array after k steps and one on why mid stays after a swap with hi.")},
   {"k": "link", "label": "Now try it yourself", "href": "#/p/7.1.1"}
  )])
part("7.1.1", 7, "Try it: Rearrange", "Solve at least one problem on your own, from a blank page.",
   _TRY("Walk through move zeros first. For the others, sketch the pointers on paper for a small array before you read anything: that sketch is the skill. Then set a timer for 20 to 30 minutes and code it. If you get stuck, read a solution, then close it and write it again from memory the next day. Tick each one you try, and tick Revisit for any you want to come back to."),
   prac(("Move all zeroes to the end", g("move-zeroes-end-array"), "See the solution first: walk through the logic and the code"),
        ("283. Move Zeroes", "https://leetcode.com/problems/move-zeroes/", "LeetCode · Easy · Target practice"),
        ("Segregate even and odd numbers", g("segregate-even-odd-numbers-set-3"), "Try first: sketch the pointers"),
        ("905. Sort Array By Parity", "https://leetcode.com/problems/sort-array-by-parity/", "LeetCode · Easy · Try first"),
        ("75. Sort Colors, in one pass", "https://leetcode.com/problems/sort-colors/", "LeetCode · Medium · Try first: lo, mid and hi"),
        ("Even positions greater than odd positions", g("rearrange-array-such-that-even-positioned-are-greater-than-odd"), "Try first: a different rearrange, so work out your own visual logic"),
        ("280. Wiggle Sort (Premium)", "https://leetcode.com/problems/wiggle-sort/", "LeetCode · Medium · Premium · Try first: your own logic"),
        ("Rearrange in maximum and minimum form", g("rearrange-array-maximum-minimum-form"), "Try first: a different rearrange, so work out your own visual logic"),
        ("Rearrange positive and negative numbers", g("rearrange-positive-and-negative-numbers-publish"), "Try first: sketch the pointers"),
        ("2149. Rearrange Array Elements by Sign", "https://leetcode.com/problems/rearrange-array-elements-by-sign/", "LeetCode · Medium · Close match: here the signs alternate and keep their order")),
   kind="try")

# ===== Topic 8 =====
# ----- 8.1 data -----
WA = [3, 9, 4, 7, 2, 8]
def _best(h): return max((j - i) * min(h[i], h[j]) for i, j in itertools.combinations(range(len(h)), 2))
def _wwalk(h, taller=False):
    l, r, b, mv = 0, len(h) - 1, 0, 0
    while l < r:
        b = max(b, (r - l) * min(h[l], h[r]))
        if (h[l] < h[r]) != taller: l += 1
        else: r -= 1
        mv += 1
    return b, mv
assert _best(WA) == 32 == area(WA) and _wwalk(WA) == (32, 5) and _wwalk(WA, True)[0] < 32
WC1 = [1, 8, 6, 2, 5, 4, 8, 3, 7]; WC2 = [4, 9, 3, 8, 6, 2, 7]
assert _best(WC1) == 49 == _wwalk(WC1)[0] and _best(WC2) == 35 == _wwalk(WC2)[0] and _wwalk(WC2, True)[0] < 35
W_ROWS = [[f"{n:,}" if n < 10**4 else _cc(n), f"{n * (n - 1) // 2:,}" if n < 10**4 else _cc(n * (n - 1) // 2), _tsec(n * (n - 1) / 2 / 10**8), f"{n - 1:,}" if n < 10**4 else _cc(n - 1)] for n in (6, 1000, 10**5)]
assert W_ROWS[2][1] == "5×10⁹", W_ROWS
# bridge 8.1
WB_TPL = "l, r = 0, len(h) - 1\nbest = 0\nwhile l < r:\n    low = min(h[l], h[r])\n    area = {0} * low\n    best = max(best, area)\n    if {1}:\n        l += 1\n    else:\n        r -= 1"
WB_O = [[("rl", "(r - l)"), ("rl1", "(r - l + 1)"), ("n", "len(h)")], [("lt", "h[l] < h[r]"), ("gt", "h[l] > h[r]"), ("al", "l < r")]]
WB_IN = [6, 9, 1, 4, 3, 7, 2]
def _wbrun(x, y):
    ns = {"h": WB_IN[:]}; exec(WB_TPL.format(x, y), ns); return [str(ns["best"])]
WB_RES = {f"{p}|{q}": _wbrun(x, y) for p, x in WB_O[0] for q, y in WB_O[1]}
assert _wwalk(WC2, True)[0] == 24 and _best(WB_IN) == 30
assert WB_RES["rl|lt"] == ["30"] and all(v != ["30"] for k_, v in WB_RES.items() if k_ != "rl|lt"), WB_RES
BUILD_W = dict(title="Step 3: your rule in code", items=[], target=["30"], results=WB_RES, outLabel="The best area it returns:",
 itemsText=f"h = {WB_IN}.",
 intro="Two decisions from the board: how wide a container is, and which wall to drop. Those are the two blanks.",
 tpl={"py": WB_TPL,
      "java": "int l = 0, r = h.length - 1;\nint best = 0;\nwhile (l < r) {\n    int low = Math.min(h[l], h[r]);\n    int area = {0} * low;\n    best = Math.max(best, area);\n    if ({1})\n        l++;\n    else\n        r--;\n}\nreturn best;",
      "cpp": "int l = 0, r = (int)h.size() - 1;\nint best = 0;\nwhile (l < r) {\n    int low = min(h[l], h[r]);\n    int area = {0} * low;\n    best = max(best, area);\n    if ({1})\n        l++;\n    else\n        r--;\n}\nreturn best;"},
 slots=[{"label": "the width", "right": "rl", "opts": [
   {"id": "rl", "py": "(r - l)", "java": "(r - l)", "cpp": "(r - l)", "msg": "the distance between the two walls."},
   {"id": "rl1", "py": "(r - l + 1)", "java": "(r - l + 1)", "cpp": "(r - l + 1)", "msg": "that counts the walls, not the gaps. Walls at index 1 and 6 hold water 5 wide: r − l."},
   {"id": "n", "py": "len(h)", "java": "h.length", "cpp": "(int)h.size()", "msg": "the width shrinks as the walls move in. Use the distance between them: r − l."}]},
  {"label": "when to drop the left wall", "right": "lt", "opts": [
   {"id": "lt", "py": "h[l] < h[r]", "java": "h[l] < h[r]", "cpp": "h[l] < h[r]", "msg": "drop the left wall when it is the shorter one."},
   {"id": "gt", "py": "h[l] > h[r]", "java": "h[l] > h[r]", "cpp": "h[l] > h[r]", "msg": "that drops the taller wall and keeps the short one that limits the water. Drop the left wall when it is the shorter: h[l] < h[r]."},
   {"id": "al", "py": "l < r", "java": "l < r", "cpp": "l < r", "msg": "that is always true inside the loop, so the left wall is always dropped, short or tall. Compare the heights."}]}],
 doneMsg="Width r − l times the shorter wall; then drop the shorter wall.")
part("8.1", 8, "Container with most water", "Capstone: try it first, then see why moving the shorter wall is safe, and code it.",
 steps=[
  step("learn", "Learn",
   card("The problem", "Needs: two pointers from <a href=\"#/p/5.1\">5.1</a>.", f"Each number is the height of a wall, one step apart: <code>{WA}</code>. Pick two walls. The water between them is as wide as the distance between them and as high as the <b>shorter</b> wall. Find the pair that holds the most."),
   board("water", arr=WA, title="Step 1: try some pairs", intro="Tap any two walls to see the water they hold."),
   card("Try it first", "This is the capstone of the segment. Before you read on, give it a real try: open <a href=\"#/p/8.1.1\">the try part</a>, set a timer for 20 to 30 minutes and attempt LeetCode 11. If you get stuck, come back here and walk through the rest. Either way, mark it to revisit."),
   card("Count the work", "A program cannot see the best pair. Checking every pair is n(n − 1) / 2 of them, and LeetCode allows n up to 10⁵."),
   {"k": "table", "plain": True, "head": ["Walls n", "Every pair", "Time", "Two pointers"], "note": "At 10⁸ checks a second.", "rows": W_ROWS},
   card("Start wide, drop a wall", "Start with the widest container: one wall at each end. Now look at the <b>shorter</b> wall. Pair it with any wall further in: the width shrinks and the water still cannot rise above that short wall. So no other container with it can win. It is finished: drop it and move that pointer in.", "That is the decision rule from <a href=\"#/p/5.1\">5.1</a> with a new reason: there the sum said which number was useless, here the shorter wall is."),
   board("water", mode="learn", arr=WA, title="Step 2: drop the shorter wall", intro="L and R start at the two ends. Each move drops one wall. The areas of the other pairs stay hidden, as they are for a program."),
   board("cmpbuild", runLabel="Run it", testLabel="The code finds the largest area", **BUILD_W),
   card("Equal walls", "If the two walls are the same height, every container with either one and a closer partner is narrower and no taller. So either can go. The code drops the right one."),
   sig("Spot a container problem", "Two positions in an array, and a value that depends on the <b>distance</b> between them and the <b>smaller</b> of the two (or another limit). Start at both ends and drop the side that limits the answer."),
   soft("Say it in an interview", "“I start with the two ends, the widest container. The area is the width times the shorter wall. Any container that keeps the shorter wall and moves the other one in is narrower and no taller, so I drop the shorter wall. Each step settles one wall: O(n) time and O(1) space.”"),
   nxt("Try the challenge", "challenge")),
  step("challenge", "Challenge",
   board("water", mode="chal", title="Find the most water", intro="Now you also keep the best area: save an area when it beats your saved best. Each tab has three tests.", scen=[
     {"name": "LeetCode example", "arr": WC1},
     {"name": "Tall walls inside", "arr": WC2}]),
   {"k": "prompt", "h": "Want other walls?", "blurb": "Copy this prompt into your favourite AI chat to get a visualizer for your own heights.", "text": P_VIZ("container with most water: two pointers at the ends, area = width times the shorter wall, then drop the shorter wall", ["The learner types a list of heights.", "Draw the walls as bars with the water between L and R, the width, the shorter wall and the area.", "One sentence per move saying which wall was dropped and why no container using it can win.", "A counter of moves against the n(n - 1)/2 pairs a brute-force search would check."], "the heights")},
   nxt("Code", "practice")),
  step("practice", "Code",
   card("The code", "One pass from both ends. LeetCode 11 asks for exactly this."),
   {"k": "code", "langs": CODE["container"], "cap": None},
   {"k": "prompt", "h": "Trace the code with an AI tutor", "blurb": "Copy this prompt into your favourite AI chat. It does the first few steps of a trace table for you, then asks you to fill in each next row and checks it by running the code. It uses the language you picked above.", "by": P_WALK("container with most water with two pointers", CODE["container"], "the left and right pointers, the two heights, the area, the best so far, and which pointer moved")},
   card("The line that matters", "<b>The comparison</b> <code>h[l] &lt; h[r]</code> (the same in all three languages) decides which pointer moves. It drops the wall that limits the water. Flip the comparison and the code drops the wall that could still help: on the challenge’s second tab it returns 24 instead of 35."),
   nxt("Check yourself", "quiz")),
  step("quiz", "Quiz",
   quiz(
    mcq(f"Heights {WA}. What is the largest area?", str(_best(WA)), ["27", "35", "40"], "Between the 9 (index 1) and the 8 (index 5): width 4 × height 8 = 32."),
    mcq("Which pointer moves each step?", "The one at the shorter wall", ["The one at the taller wall", "Always the left one", "Both"], "The shorter wall limits the height. Any container using it with a closer partner is narrower and no taller."),
    mcq("Why can keeping the shorter wall never beat the current area?", "The width shrinks and the height is still capped by the shorter wall", ["The taller wall is always in the answer", "The loop would run too long"], "Area = width × the shorter wall. The width falls, and the cap stays at most the shorter wall."),
    mcq("Time and extra space of the two pointer solution?", "O(n) time, O(1) space", ["O(n²) time, O(1) space", "O(n log n) time, O(n) space"], "Each step moves a pointer; they meet after n − 1 steps."),
    mcq("Does the array need to be sorted first, as in two sum?", "No: sorting would move the walls and change the widths", ["Yes, like two sum", "Only if there are equal walls"], "The positions are part of the answer. Here the shorter wall, not sorted order, tells you what to drop."),
   ),
   {"k": "prompt", "h": "Want more questions?", "blurb": "Copy this prompt into your favourite AI chat to get a fresh set of questions on this topic.", "text": P_QUIZ("container with most water with two pointers", "Choose which pointer moves and justify it, then code it.", "Include one question with equal walls and one that asks for the area after k moves.")},
   {"k": "link", "label": "Now try it yourself", "href": "#/p/8.1.1"}
  )])
part("8.1.1", 8, "Try it: Container with most water", "Crack it on your own, or walk through a solution and come back to it.",
   _TRY("Set a timer for 20 to 30 minutes and try it before you read 8.1’s walkthrough. If you get stuck, read the solution and walk through it, then write it again from memory the next day. Tick Revisit either way: this one is worth a second try."),
   prac(("11. Container With Most Water", "https://leetcode.com/problems/container-with-most-water/", "LeetCode · Medium · Try first, then revisit"),
        ("Container with most water", g("container-with-most-water"), "Walkthrough if you are stuck")),
   kind="try")

# ===== Checkpoint =====
# ===== Segment recap (optional, before the checkpoint) =====
assert (10**5) ** 2 / 10**8 == 100   # card 1: n² at 10⁵ is about 100 seconds
assert triplets(Z, 0, True) == [(-1, -1, 2), (-1, 0, 1)]
RECAP = [
 ("1.1", "n can be up to 10⁵. Which time classes are fast enough?", "O(n log n) or better. n² is 10¹⁰ steps: about 100 seconds."),
 ("1.2", "3n² + 100n + 7 in Big O?", "O(n²): keep the fastest-growing term and drop its constant."),
 ("1.3", "A loop that starts at i = n and halves i on each step. What does it cost?", "O(log n)."),
 ("1.4", "A loop over the list with a membership check inside: Python <code>x in lst</code>, Java <code>lst.contains(x)</code>, C++ <code>std::find</code>. What does it cost?", "O(n²): the check hides a loop over the list."),
 ("1.5", "Extra space: reverse in place, or build a reversed copy?", "In place: O(1). A copy: O(n)."),
 ("2.2", "Search and insert: unsorted array versus sorted array?", "Unsorted: search O(n), insert at the end O(1). Sorted: search O(log n), insert O(n) for the shifting."),
 ("2.4", "Rotate left by k, in place?", "Reverse the first k, reverse the rest, reverse the whole array: O(n) time, O(1) space. Take k mod n first."),
 ("3.1", "The problem says “smallest difference”, “closest”, “duplicates” or “k-th smallest”.", "Sort first: close and equal values end up side by side, and the k-th smallest sits at index k − 1."),
 ("4.1", "Do [1, 3] and [3, 5] overlap?", "It depends on whether the end is included. With [s, e] they share 3, so yes; with [s, e) the first has left at 3, so no. Ask before you choose &lt; or &lt;=."),
 ("3.2", "“Sort by length, then A to Z.”", "A custom rule with a tie-break level: in Python the key <code>(len(w), w)</code>; in Java and C++ a comparator that compares the lengths, then the words."),
 ("4.2", "Intervals: merge the overlapping ones.", "Sort by start. If the next interval starts at or before the last block’s end, extend that block to the bigger end; otherwise start a new block."),
 ("4.2", "Do any two meetings clash?", "Sort by start and check neighbours only: n − 1 checks."),
 ("4.2", "The most meetings going on at once.", "Events (time, +1 or −1), sorted, with a running count."),
 ("5.1", "A sorted array. Find a pair with a given sum.", "Two pointers at the two ends. Sum too small: move L right. Too big: move R left. O(n)."),
 ("5.2", "Three numbers with a given sum? Four?", "Sort, fix one, two sum on the rest for target − a[i]: O(n²). Four: fix two, O(n³)."),
 ("5.2", "3Sum: how do you avoid repeated triplets?", "Skip a fixed value equal to the one before. After a find, move L past copies of its value."),
 ("6.1", "Sort an array that holds only 0s, 1s and 2s, as plain numbers.", "Count each value, then write them back in order: two passes, O(n). Not for items that carry other data."),
 ("6.1", "Sort an array that holds the numbers 1 to n, in place.", "Value v belongs at index v − 1. Swap a[i] to its home until the value at i is home, then move i. At most n − 1 swaps: O(n)."),
 ("7.1", "Move all zeros to the end, in place, keeping the order of the rest.", "w marks where the next non-zero goes; r reads each number once. A non-zero swaps to w and w moves on. O(n), O(1) space."),
 ("8.1", "Container with most water: which pointer moves?", "Start at both ends. Move the shorter wall: any container that keeps it is narrower and no taller. O(n)."),
]
assert len(RECAP) == 20
part("S.r", 9, "Segment recap", "Recall the key ideas of the segment before the checkpoint. Optional: about 4 minutes.",
 board("flash", key="m1s1", title="Flashcards", intro="One card per key idea. Answer in your head, flip, and be honest: a “Not yet” card comes back once at the end.",
       cards=[{"part": a, "front": f, "back": b} for a, f, b in RECAP]),
 tag="optional", kind="recap")

part("S.q", 9, "Segment checkpoint", "Mixed check across the whole segment. Missed items go to your revision list.", quiz(
  mcq("Reduce 7N² + N log N + 30.", "O(N²)", ["O(N log N)", "O(N)"], "N² dominates."),
  mcq("What is the time complexity?", "O(n)", ["O(n²)", "O(n log n)"], "j never resets, so the inner steps total at most n.", code="j = 0\nfor i in range(n):\n    while j < n and a[j] < a[i]:\n        j += 1"),
  mcq("Insert at the front of an array of 9 elements. How many shift?", "9", ["0", "8", "1"], "Every element moves right by one."),
  mcq("Rotating [1..6] left by 2 uses which reversal order?", "first 2, remaining 4, then all", ["all, then first 2, then remaining 4", "first 4, remaining 2, then first 2"], "Reversing the blocks then the whole array gives a left rotation."),
  mcq("Which problem is NOT made easier by sorting?", "Find the maximum element", ["Find the closest pair", "Merge intervals"], "A single scan finds the maximum."),
  mcq("Sorting key for the most non-overlapping intervals?", "End time", ["Start time", "Length"], "The earliest finish leaves the most room."),
  mcq("Two pointer on sorted [1, 2, 4, 5, 7, 9], target 12. First check is 1 + 9 = 10. What next?", "Move L right", ["Move R left", "Found it"], "10 < 12, so 1 is in no answer."),
  mcq("Why does the two pointer rule fail on an unsorted array?", "Order is what tells you which value can be discarded", ["The pointers cross too early", "It uses too much space"], "Without order, 'too small' does not prove the left value is useless."),
  mcq("Triplet-sum method time after sorting?", "O(n²)", ["O(n)", "O(n³)"], "Fix one element, then run an O(n) pointer pass."),
  mcq("You know the array contains only 0, 1 and 2. Best sort time?", "O(n)", ["O(n log n)", "O(n²)"], "Count and write back."),
  mcq("In move-zeros, what does the write pointer w mark?", "Where the next non-zero element goes", ["The last zero", "The end of the array"], "Everything left of w is finished."),
  mcq("In container with most water, which pointer moves?", "The one at the shorter wall", ["The taller wall", "Both"], "The shorter wall is the limit; the taller side cannot help."),
))

# ---- finalize: ids on quiz items ----
for p in PARTS:
    for b in (p["blocks"] if not p.get("steps") else [x for s in p["steps"] for x in s["blocks"]]):
        if b["k"] == "quiz":
            for i, it in enumerate(b["items"]): it["id"] = f'{p["id"]}-{i}'

COURSE = {"title": "DSA Foundations Lab", "sub": "Module 1, Segment 1: Arrays, sorting and pointers", "topics": TOPICS, "parts": PARTS}
