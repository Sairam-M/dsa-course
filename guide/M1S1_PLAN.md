# M1 S1 plan

Module 1 Segment 1, from Sairam's guide doc (`guide_doc_module_1_seg_1.pdf`, which holds the objectives and reading order). His existing quiz questions are in the Notion quiz bank export (`ExportBlock-cfe528c2…`): pages per Topic 1 objective, o1 (arrays), o2 (intervals) and o - tp (two pointers). Each part lists its objective (the guide's objective number in brackets) and what it builds on. The detailed Step 2 notes for parts not yet rebuilt (planned cards, illustration, practice tiers, quiz items tagged [E]/[F]/[N]) are in the "M1 S1 plan" tab of the [DSA Course Planning Method doc](https://claude.ai/artifact/7r6J2QeLnAtBsW57gsvih6), kept read-only as background; read that tab before rebuilding a part. Where it disagrees with this file or the guide, this repo wins.

## Parts and objectives

| Part | Objective | Status |
| --- | --- | --- |
| 1.1 Order of growth | Say which of two functions is bigger at a given N, and where the order flips (Obj 1) | Rebuilt |
| 1.2 Big O and simplifying | Reduce an expression to its class and name the class (Obj 2) | Rebuilt |
| 1.3 Counting steps in code | Give the Big O of a simple program and name the variable that grows (Obj 3, 4) | Rebuilt |
| 1.4 Deceptive code and hidden costs | Analyse a program by what it does, not by counting loops (Obj 5) | Rebuilt |
| 1.5 Space complexity | Say how much extra memory code uses and which variable drives it (new objective) | Rebuilt |
| 1.6 Deceptive code (advanced) | Name the growth variable and the real cost of harder code: sets, sliding windows, strings, subsets, digits, stacks and heaps | Rebuilt (advanced) |
| 2.1 Array basics | Name array terms and structure, state the advantages, and know the library methods (Obj 1) | Rebuilt |
| 2.2 Search, insert and delete | Say how sorted and unsorted arrays differ for each operation, and give the complexity (Obj 2, 5) | Rebuilt + 2.2.1 |
| 2.3 Reverse | Write reverse for an array (Obj 3) | Rebuilt + 2.3.1 |
| 2.4 Rotate on top of reverse | Build rotate from reverse and give the complexity of both (Obj 4, 5) | Rebuilt + 2.4.1 |
| 3.1 When sorting is the first move | Spot problems that become easy after a sort, and walk through their solutions (Obj 1, 2). Builds on the sorted-array facts in 2.2 | Rebuilt + 3.1.1 |
| 3.2 Comparators | Sort ascending, descending and with a custom rule (Obj 3). Builds on sorting in 3.1 | Rebuilt + 3.2.1 |
| 4.1 Input formats and events | Read the different input formats for intervals (Obj 1). Builds on choosing a sort key in Topic 3 | Rebuilt |
| 4.2 Sorting and traversal | Pick the sort key and the traversal for an interval problem (Obj 2) | Rebuilt + 4.2.1 |
| 5.1 Two sum on a sorted array | Say why sorting helps, which pointer moves for a given sum, and code it (Obj 1 to 3) | Rebuilt + 5.1.1 |
| 5.2 Triplets as two sum | Reduce a bigger problem to two sum (Obj 4) | Rebuilt + 5.2.1 |
| 6.1 Special sort | Use extra information about the data to avoid a general sort (Obj 1): count and replace, and the index approach for 1 to n. Builds on the "facts about your data" card in 2.2 | Rebuilt + 6.1.1 |
| 7.1 Rearrange | Use extra information to rearrange in place, and come up with the visual logic yourself (Obj 1): read and write pointers, and lo/mid/hi for 0s, 1s and 2s. Builds on two pointers from Topic 5 | Rebuilt + 7.1.1 |
| 8.1 Container with most water | Capstone: try first; if stuck, read the solution and walk through it; mark for revisit (the guide's wording). Builds on the decision rule from Topic 5 | Rebuilt + 8.1.1 |

Topic quizzes (1.q, 2.q) and the segment checkpoint (S.q) stay plain quizzes; missed items go to the revision queue. The optional segment recap (S.r, 28 flashcards: 20 agreed with Sairam on 8 Dec, 8 more from the quiz tag pass on 9 Dec) sits just before the checkpoint.

## LeetCode mapping

**Source (from Dec 2026):** `gfg_lc_guide_verified_for_topmate.xlsx` (project files). One tab per module; one row per source link with columns Pattern Title, Segment, Link Type (gfg_problem, gfg_topical, leetcode_problem, leetcode_list), Source URL, LC Title, LC Link, Difficulty, Acceptance Rate, Topics, Pattern, Core Constraint, Why it Matches, Key Difference, Confidence and **Verified** (Verified - Correct, Verified - Incorrect, Unverified, Not Applicable). It covers every GFG link this segment uses, but gives only one LeetCode problem per link, and the matches were suggested by an LLM. M1 S1 is the Module 1 tab, Segment 1 (33 rows).

The older sheet (`Leetcode_Equivalent_Copy.xlsx`, [Google Sheet](https://docs.google.com/spreadsheets/d/14f0kmwQZmQFHQ6DqPFS0DvkFbxTvX8le/edit)) is the fallback. It lists several hand-picked problems on some rows, and its Verified column is a plain yes or no.

How to pick the LeetCode problem for a try part:

1. Look up the GFG link the course uses in the new sheet's Source URL column (by link, never by problem name).
2. **Verified - Correct:** use it.
3. **Verified - Incorrect:** do not use it. Use the old sheet's problem for that link if the old sheet marks it verified. Otherwise there is no LeetCode problem.
4. **Unverified:** read both problems and judge the match yourself. Use the match only if the core task is the same, and label it "close match" when it differs. Record the judgement in the table below and flag it to Sairam.
5. Mark Premium problems. The try part can show Difficulty and Acceptance from the sheet.
6. **One link per problem (Sairam, 8 Dec).** When the LeetCode match is trusted (Verified - Correct, the old sheet's yes, or a same-task judgement Sairam accepted), show only the LeetCode problem. Otherwise show only the GfG one. Two exceptions show both: a problem marked see-first or "read the walkthrough" keeps its GfG page for the written solution, and a Premium problem keeps its GfG page (its tier says free solutions turn up by searching the name). A close match that skips the lesson's key step (1539 comes already sorted) also keeps its GfG page.

| Part | GFG link used | New sheet | Verified | Use |
| --- | --- | --- | --- | --- |
| 2.2 | search-insert-and-delete-in-an-unsorted-array | Search a 2D Matrix | Incorrect | 27 Remove Element (old sheet, yes) |
| 2.2 | search-insert-and-delete-in-a-sorted-array | 702 Search in a Sorted Array of Unknown Size (Premium) | Unverified | Weak: it is only binary search. No LeetCode: the GfG page (35 and 704 dropped, 8 Dec) |
| 2.3 | write-a-program-to-reverse-an-array-or-string | Pancake Sorting | Incorrect | 344 Reverse String (old sheet, yes) |
| 2.4 | array-rotation | 189 Rotate Array | Correct | 189 |
| 2.4 | print-array-after-it-is-right-rotated-k-times; reversal algorithm | 189 Rotate Array | Unverified | 189, same task |
| 3.1 | chocolate-distribution-problem | 1681 Minimum Incompatibility (Hard) | Unverified | Wrong match. Course uses 1984 Minimum Difference Between Highest and Lowest of K Scores: the same problem, high confidence (Sairam agreed, 8 Dec) |
| 3.1 | k-th-smallest-element-removing-integers-natural-numbers | 1539 Kth Missing Positive Number | Unverified | Medium: the same question, but LeetCode gives the list sorted, which skips 3.1's step. Course shows 1539 as a close match next to the GfG page (Sairam agreed, 8 Dec) |
| 3.2 | sort-array-according-order-defined-another-array | 1122 Relative Sort Array | Incorrect | 791 Custom Sort String (old sheet, yes) |
| 4.2 | find-the-point-where-maximum-intervals-overlap | Maximum Number of Events That Can Be Attended | Incorrect | 253 Meeting Rooms II (Premium, old sheet, yes) |
| 4.2 | check-if-any-two-intervals-overlap-among-a-given-set-of-intervals | Interval List Intersections | Incorrect | 252 Meeting Rooms (Premium, old sheet, yes) |
| 4.2 | (LeetCode link on the sheet) | 56 Merge Intervals | Not Applicable | 56 |
| 5.1 | two-pointers-technique | Fixed Point | Incorrect | 167 Two Sum II; 125; 344 (old sheet, yes) |
| 5.2 | find-a-triplet-that-sum-to-a-given-value | 4Sum | Incorrect | 15 3Sum (old sheet, yes) |
| 5.2 | find-number-of-triangles-possible | 611 Valid Triangle Number | Unverified | 611, same task |
| 5.2 | two-elements-whose-sum-is-closest-to-zero | 1200 Minimum Absolute Difference | Unverified | Weak: it compares neighbours, not pair sums. No LeetCode |
| 5.2 | smallest-difference-triplet-from-three-arrays | Count Good Triplets | Unverified | Dropped from 5.2.1 (Sairam, 8 Dec): a different technique |
| 6.1 | sort-an-array-of-0s-1s-and-2s | Relative Sort Array | Incorrect | 75 Sort Colors (old sheet, yes) |
| 6.1 | sort-array-contain-1-n-values | 581 Shortest Unsorted Continuous Subarray | Unverified | Wrong match. No LeetCode |
| 7.1 | move-zeroes-end-array | 283 Move Zeroes | Correct | 283 |
| 7.1 | segregate-even-odd-numbers-set-3 | 905 Sort Array By Parity | Unverified | 905, same task |
| 7.1 | rearrange-array-such-that-even-positioned-are-greater-than-odd | 280 Wiggle Sort (Premium) | Unverified | 280, same task |
| 7.1 | rearrange-array-maximum-minimum-form | 280 Wiggle Sort (Premium) | Unverified | Weak. No LeetCode |
| 7.1 | rearrange-positive-and-negative-numbers-publish | 922 Sort Array By Parity II | Unverified | Close match. Course uses 2149 Rearrange Array Elements by Sign, labelled close match (Sairam, 8 Dec: fine, it blends a few concepts) |
| 8.1 | (LeetCode link on the sheet) | 11 Container With Most Water | Not Applicable | 11 |

Sairam accepted the same-task judgements (905, 611, 1984, 1539, 2149) on 8 Dec. 1984 and 2149 are not on either sheet.

Topical and list links on the new sheet (not problems): fundamentals-of-algorithms, divide and conquer intro, LeetCode recursion II card (1.1); array-data-structure, searching-algorithms, LeetCode top interview array list (Topic 2); LeetCode top interview two-pointers list (Topic 5). The course does not use them yet.
