"""Module page data: segments of each module and the random practice sets.

Design agreed with Sairam on 8 Dec (guide: "Random practice"). Each segment ends with
2 problems (1 from the growing pool, 1 wild card) and each module with 4 more (3 pool,
1 wild card), about 25 minutes each. Sets are fixed: drawn with a seed from the
314-problem union of Top Interview 150, LeetCode 75, Grind 169, NeetCode 150 and
Blind 75, then checked by hand. The table and the draw scripts are in the project
files under random-practice/. Topic labels and the pool/wild split stay hidden from
learners; "wild" here is for review only and is not sent to the page.
"""
import pathlib, re

def lc(id, title, slug, diff, ac, wild=False, video=None):
    return {"id": id, "t": title, "u": f"https://leetcode.com/problems/{slug}/", "d": diff, "ac": ac,
            "wild": wild,
            # after the attempt: a NeetCode walkthrough video when one exists, else LeetCode's solutions tab
            "after": ({"t": "NeetCode video walkthrough", "u": f"https://www.youtube.com/watch?v={video}"} if video
                      else {"t": "Solutions on LeetCode", "u": f"https://leetcode.com/problems/{slug}/solutions/"})}

M1 = {
  "id": 1, "title": "Module 1",
  "sub": "Arrays, hashing and linear structures",
  "segments": [
    {"n": 1, "title": "Arrays, sorting and pointers", "built": True,
     "topics": "Complexity, array operations, sorting and comparators, intervals, two pointers, special sorts, rearranging",
     "rp": [lc(345, "Reverse Vowels of a String", "reverse-vowels-of-a-string", "Easy", 62.8),
            lc(1732, "Find the Highest Altitude", "find-the-highest-altitude", "Easy", 84.6, wild=True)]},
    {"n": 2, "title": "Prefix sums, windows, matrices and bits", "built": False,
     "topics": "Prefix sums, sliding window, matrices, bit manipulation, missing and repeating numbers",
     "rp": [lc(724, "Find Pivot Index", "find-pivot-index", "Easy", 64.3, video="u89i60lYx8U"),
            lc(217, "Contains Duplicate", "contains-duplicate", "Easy", 64.9, wild=True, video="3OamzN90kPg")]},
    {"n": 3, "title": "Hashing", "built": False,
     "topics": "Hash maps and sets, frequency counts, pair sums, subarrays with a running sum",
     "rp": [lc(1, "Two Sum", "two-sum", "Easy", 58.2, video="KLlXCFG5TnA"),
            lc(1046, "Last Stone Weight", "last-stone-weight", "Easy", 66.9, wild=True, video="B-QCq79-Vfw")]},
    {"n": 4, "title": "Stacks, queues and linked lists", "built": False,
     "topics": "Stacks, queues, linked lists, sliding window with a queue, pattern matching",
     "rp": [lc(88, "Merge Sorted Array", "merge-sorted-array", "Easy", 56.1, video="P1Ic85RarKY"),
            lc(141, "Linked List Cycle", "linked-list-cycle", "Easy", 55.4, wild=True, video="gBTe7lFR3vc")]},
  ],
  "end": [lc(228, "Summary Ranges", "summary-ranges", "Easy", 55.0),
          lc(242, "Valid Anagram", "valid-anagram", "Easy", 68.9, video="9UtInBqnCgA"),
          lc(73, "Set Matrix Zeroes", "set-matrix-zeroes", "Medium", 63.9, video="T41rL0L3Pnw"),
          lc(202, "Happy Number", "happy-number", "Easy", 60.6, wild=True, video="ljz85bxOYJ0")],
}

# ---- checks ----
_all = [p for s in M1["segments"] for p in s["rp"]] + M1["end"]
assert [len(s["rp"]) for s in M1["segments"]] == [2, 2, 2, 2] and len(M1["end"]) == 4
assert len({p["id"] for p in _all}) == 12, "a problem repeats"
for s in M1["segments"]:
    assert sum(p["wild"] for p in s["rp"]) == 1
assert sum(p["wild"] for p in M1["end"]) == 1
# never repeat target practice: no problem a try part already links
_course = set(re.findall(r"leetcode\.com/problems/([a-z0-9-]+)", (pathlib.Path(__file__).parent / "m1s1.py").read_text()))
for p in _all:
    assert p["u"].split("/")[-2] not in _course, p["t"] + " is already in a try part"
# cut-offs: M1 is Easy at 55% and up, plus one Medium at 60% and up at the module end
for p in _all:
    assert (p["d"] == "Easy" and p["ac"] >= 55) or (p in M1["end"] and p["d"] == "Medium" and p["ac"] >= 60), p["t"]
assert sum(p["d"] == "Medium" for p in M1["end"]) == 1

def public(m):
    """What the page gets: no wild-card flag, no acceptance rate."""
    strip = lambda p: {k: v for k, v in p.items() if k not in ("wild", "ac")}
    return {**m, "segments": [{**s, "rp": [strip(p) for p in s["rp"]]} for s in m["segments"]],
            "end": [strip(p) for p in m["end"]]}

MODULE = public(M1)

# The entry page lists every module; only M1 is built. Subtitles from the mapping sheet's
# pattern titles per module (drafts for Sairam to rename).
MODULES = [{"id": 1, "title": "Module 1", "sub": M1["sub"], "built": True},
           {"id": 2, "title": "Module 2", "sub": "Recursion, stacks, linked lists and heaps", "built": False},
           {"id": 3, "title": "Module 3", "sub": "Sorting algorithms, binary search, backtracking and greedy", "built": False},
           {"id": 4, "title": "Module 4", "sub": "Dynamic programming", "built": False},
           {"id": 5, "title": "Module 5", "sub": "Trees and binary search trees", "built": False},
           {"id": 6, "title": "Module 6", "sub": "Graphs", "built": False}]
