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
| 3.2 Comparators | Sort ascending, descending and with a custom rule (Obj 3). Needs Sairam's list of common comparator mistakes | Old shape |
| 4.1 Input formats and events | Read the different input formats for intervals (Obj 1). Builds on choosing a sort key in Topic 3 | Old shape |
| 4.2 Sorting and traversal | Pick the sort key and the traversal for an interval problem (Obj 2) | Old shape |
| 5.1 Two sum on a sorted array | Say why sorting helps, which pointer moves for a given sum, and code it (Obj 1 to 3) | Rebuilt + 5.1.1 |
| 5.2 Triplets as two sum | Reduce a bigger problem to two sum (Obj 4) | Old shape |
| 6.1 Special sort | Use extra information about the data to avoid a general sort (Obj 1). Builds on the "facts about your data" card in 2.2 | Old shape |
| 7.1 Rearrange | Use extra information to rearrange in place, and come up with the visual logic yourself (Obj 1). Builds on the pointer board from Topic 5 | Old shape |
| 8.1 Container with most water | Capstone: try first; if stuck, read the solution and walk through it; mark for revisit (the guide's wording). Builds on the decision rule from Topic 5 | Old shape |

Topic quizzes (1.q, 2.q) and the segment checkpoint (S.q) stay plain quizzes; missed items go to the revision queue.

## LeetCode mapping

Source: the master sheet ([Google Sheet](https://docs.google.com/spreadsheets/d/14f0kmwQZmQFHQ6DqPFS0DvkFbxTvX8le/edit), also `Leetcode_Equivalent_Copy.xlsx`), 6 tabs, one per module. Map by the GFG link the course uses (looked up in the sheet's Original Links column, plus continuation rows with the same title), never by problem name. "Verified" is copied from the sheet.

| Part | GFG link used | LeetCode on that row | Verified |
| --- | --- | --- | --- |
| 2.2 | search-insert-and-delete-in-an-unsorted-array | 27 Remove Element; 35 Search Insert Position; 704 Binary Search | 27 yes; 35 and 704 no |
| 2.3 | write-a-program-to-reverse-an-array-or-string | 344 Reverse String | yes |
| 2.4 | array-rotation | 189 Rotate Array | yes |
| 3.1 | chocolate-distribution-problem | 455 Assign Cookies (closest) | no |
| 3.1 | k-th-smallest-element-removing-integers-natural-numbers | 215 Kth Largest Element | no |
| 3.2 | sort-array-according-order-defined-another-array | 791 Custom Sort String | yes |
| 4.2 | find-the-point-where-maximum-intervals-overlap | 253 Meeting Rooms II (Premium) | yes |
| 4.2 | check-if-any-two-intervals-overlap-among-a-given-set-of-intervals | 252 Meeting Rooms (Premium) | yes |
| 4.2 | (LeetCode link on the sheet) | 56 Merge Intervals | yes |
| 5.1 | two-pointers-technique | 167 Two Sum II; 125 Valid Palindrome; 344 Reverse String | yes |
| 5.2 | find-a-triplet-that-sum-to-a-given-value | 15 3Sum; 259 3Sum Smaller (Premium); 611 Valid Triangle Number | 15 yes; 259 and 611 no |
| 6.1 | sort-an-array-of-0s-1s-and-2s | 75 Sort Colors; 41 First Missing Positive | 75 yes; 41 no |
| 7.1 | move-zeroes-end-array | 283 Move Zeroes; 324 Wiggle Sort II; 75 Sort Colors | 283 yes; 324 and 75 no |
| 8.1 | (LeetCode link on the sheet) | 11 Container With Most Water | yes |

Gaps to settle with Sairam:

- GFG links the course uses that are not on the sheet (no LeetCode mapping): search-insert-and-delete-in-a-sorted-array (2.2), print-array-after-it-is-right-rotated-k-times and the reversal algorithm (2.4), find-number-of-triangles-possible, two-elements-whose-sum-is-closest-to-zero, smallest-difference-triplet-from-three-arrays (5.2), sort-array-contain-1-n-values (6.1), segregate-even-odd-numbers-set-3, rearrange-array-such-that-even-positioned-are-greater-than-odd, rearrange-array-maximum-minimum-form, rearrange-positive-and-negative-numbers-publish (7.1), analysis-of-algorithms (1.1; the sheet has fundamentals-of-algorithms).
- 35 and 704 sit on the sheet row "Sorted array - TODO: check if geeks link is there", which has no GFG link; the course shows them in 2.2.1.
- Sheet links for this segment the course does not use: fundamentals-of-algorithms, searching-algorithms, the LeetCode top interview array list.
