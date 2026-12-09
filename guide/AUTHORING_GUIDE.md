# DSA Course: Lesson Authoring Guide

The rules for writing a lesson part so it comes out the way Sairam expects. Built from his feedback on M1 S1 (Topics 1 and 2 and part 5.1). This file is the master copy; edit it here (or on the GitHub site) as we learn more. The plan for each part is in [M1S1_PLAN.md](M1S1_PLAN.md).

## Start a new session here

1. **Get the code.** Attach the repo [Sairam-M/dsa-course](https://github.com/Sairam-M/dsa-course) to the session and clone it (branch `main`). Run `python3 build.py`. The build runs every check (answer keys computed by code, every Java and C++ snippet compiled and run) and writes `dist/` (for tests) and `docs/index.html` (the live site).
2. **Read** this guide and [M1S1_PLAN.md](M1S1_PLAN.md) (objectives per part, the LeetCode mapping, open gaps).
3. **Test** with the Playwright scripts in `tests/` at 360px and 390px (in a cloud session: `pip install playwright`, then launch with `executable_path='/opt/pw-browsers/chromium'`; `tests/test_3_1.py` does this). Solve each new challenge right and wrong, read the coaching text, look at the screenshots.
4. **Publish** by committing and pushing to `main`. GitHub Pages serves `docs/index.html` at **https://sairam-m.github.io/dsa-course/** within about a minute. Commit and push after each finished part. (The old claude.ai artifact page is retired and points to the Pages link.)
5. **Source material from Sairam.** Ask for what the segment needs: the guide doc PDF for the segment (`guide_doc_module_1_seg_1.pdf`, `Guidance_doc_Module_1_Segment_4.pdf`), the Notion exports (the M1 S1 quiz bank `ExportBlock-cfe528c2…`: existing quiz questions per objective for Topics 1, 2, 4 and 5, to reuse after checking against the [E]/[F] tags in the plan; and the roadmap and DSA DB pages per topic `ExportBlock-ad2059fb…`), `Resource_Links….md`, `gfg_lc_guide_verified_for_topmate.xlsx` (the LeetCode mapping sheet: one LeetCode problem per GFG link, with difficulty, acceptance and a Verified column; how to use it is in the plan), `Leetcode_Equivalent_Copy.xlsx` (the older sheet, used as a fallback), topic notes from his Drive (for Topic 1: Growth variable, Deceptive loops, Hidden costs PDFs), and the system design app spec for look and feel. Ask for a topic's notes before writing examples from scratch.

   Sairam's teaching decks (project files) show how he breaks a topic down; ask for the deck that matches a topic before writing it: `DSA Round Prep - Big picture` (his overall approach, the phases, try-first vs see-first), `Array`, `Hashmap _ Hashset - Intro`, `Hashmap _ HashSet - Problem patterns`, `Heap`, `Bit manipulation`, and `DP_-_Overview.pdf` (fixed solution structure for DP).

**Student-tester review.** A separate agent plays a first-time learner and reports bugs and confusions. It takes real time, so run it once per finished segment, and always before showing Sairam a new kind of board (3.1's first version skipped this and he found the problems himself). Review this policy after two or three runs. (Runs so far: 3.1, 5.2, the recap, 6.1 to 8.1. Each found real bugs: false coaching lines, tests that passed or failed for the wrong reason, rounding in growth tables, code that wraps badly in code-with-blanks boards. Keep it.)

**Quiz review.** Every new or changed part gets an automatic quiz correctness review before it is pushed, the same way as the student tester but per part, not per segment (Sairam, 8 Dec). Run `python3 tests/quiz_review.py <part ids>`. It writes `quiz_blind.txt` (each question with its code in all three languages and the options in A to Z order, no key) and `quiz_keys.txt`. Solve every item blind first, then compare. Run any item with code or a number in Python, Java and C++ (outputs, step counts, swap counts), check that each explanation is true in all three languages, and that every wrong option really is wrong. Fix clear errors; flag judgement calls (two defensible answers, a language where the key is not true) to Sairam. The first full run (all 158 M1 S1 items, 8 Dec) agreed with every key; it fixed one false explanation (3.2: Python and Java sorts are stable, so "marks only" keeps input order rather than "no promised order"). Sairam's calls on the flags: drop O(n²) from 1.3's "k negatives" question; 2.1's marks[5] answer reads "An error or a garbage value" (C++ does not check); 3.1's "first value that appears twice" stays about plain sorting.

**Working style.** One part at a time; wait for Sairam's reaction. Flag decisions that are his; fix clear bugs yourself. Sairam does not edit these files himself except on the GitHub site, so keep them current.

## Aim

Help a learner meet the part's objective. Assessment is a means to that, not the goal. Teach first, then let the learner play, then check only what is worth checking. Every part is built from objectives (Step 1: objectives and content design), then sequenced into topic parts (Step 2: sequencing).

Reference parts to copy from: **5.1 Two sum on a sorted array** (pattern), **1.1 Order of growth** and **2.1 Array basics** (concepts), **2.2** (process shown step by step), **1.3 / 1.4** (simple examples, advanced material split off to 1.6).

## Who this is for

Learners in Phase 1 of Sairam's prep plan (Learn, Block, Relearn): learning each topic for the first time and getting to the point where they can solve the standard problems. The interview bar they are heading for is working, optimal code for two medium problems in 30 to 45 minutes, explained aloud. Phase 2 work (connecting topics, optimising, mock rounds) is outside the app. The learner does not see the phase name.

## Principles

Sairam's teaching principles, seen in his decks and his feedback on 3.1. Every rule below traces back to one of these.

1. **Understand the problem before the solution.** Early steps help the learner understand the problem itself and the manual way of solving it, not just the final answer. Break the process into small, palatable steps.
2. **Build a proper mental model** of what we are doing, not a recipe to memorise.
3. **Build on what the learner knows.** The arc is: what we know, what the problem is, how it is solved. A new idea is motivated by the patterns and clues hidden in the problem.
4. **Active, not passive.** The learner does the thinking at each step: work it by hand, guess, decide, play. Introducing play is key. Every tap is a decision with a reason.
5. **By hand before code.**
6. **See the pattern under the surface.** Recognise a problem by its structure and the clues in its statement; see a variation as a change to a known technique.
7. **Struggle, but not for hours.** A real timed attempt, then the solution, then come back to it. Some topics are better learned by seeing the solution first.
8. **Stick to a template; make a new one when the old one does not fit.**
9. **Practical and honest about the goal:** the interview, corner cases, library quirks, common mistakes.
10. **Learn what is needed.** Mark material as later or skippable rather than teaching it all now.
11. **Think like the program.** A person sees the whole picture at once; a program sees a list and can only compare a few items at a time. Put the learner in the program's place, so a technique such as sorting feels necessary rather than a ritual (learned on 4.2's clash check).

## Devices

Mobile-first for learning, desktop for practice. Learn, Challenge and Quiz must work at 360px (short cards, tap targets, no horizontal page scroll). Try-it parts say "Best on a laptop: you will be writing code." On desktop the app is a centred 760px column; that is fine for now. For larger visuals later (trees, graphs), design the phone layout first and let desktop show more side by side.

## Part shape

A part has up to four tabs with a progress bar and a tick on each finished tab. The shape adapts to the topic; drop or rename a tab when it does not fit.

| Tab | What it holds |
| --- | --- |
| Learn | Why this matters (only when starting cold would feel random), the problem or idea in short cards, a toy at the moment the idea lands, an interview line |
| Challenge | One goal per tab with pass/fail tests that the learner reaches by doing something |
| Reference or Code | Reference: material that extends Learn (tables, links). Code: the code in three languages, the trace prompt, a card on the line that matters, reading links. Use Code only when the objective includes the code |
| Quiz | Optional (Sairam, 9 Dec). Questions that deepen understanding, then a copy-prompt card for more |

**Try it parts.** Every part with practice problems is followed by its own try part, numbered `.1` (2.3 then 2.3.1 "Try it: Reverse"). It is indented under its parent on the home list with a dashed outline. It holds a card on why trying matters (a real 20-minute attempt before looking anything up; if stuck, read a solution, then rewrite it from memory the next day; best on a laptop), then the GFG and LeetCode links with their tiers (read, walkthrough, try, target practice, LeetCode), each with a saved "I tried it" tick. Mark each problem **Try first** or **See the solution first**, following the segment's guide doc (topics such as slow-fast pointers, binary search, monotonic stack and union-find are usually see-first). Keep LeetCode help light: a 20 to 30 minute timer cue, a "revisit" tick next to "I tried it", and one habit line (read the constraints, use the hints, brainstorm in a comment block before coding, read the top discussions after). It counts as finished once one problem is ticked, so progress and Continue push learners into it. The parent's Quiz ends with a "Now try it yourself" link to it, and the app repeats that link beside the "Check yourself" button that leads to the Quiz, so a learner who skips the optional Quiz still finds it. One link per problem: LeetCode when the match is trusted, GfG otherwise; see-first, walkthrough and Premium problems show both (rule 6 in the plan's LeetCode section). Problems never sit inside Code or Reference tabs. Parts with no problems have no try part (Topic 1).

**Segment recap.** One optional part, `S.r`, just before the segment checkpoint: flashcards, one per key idea (about 28 cards at most, about 5 minutes; Sairam worries about longer decks). Front: a problem signal or a question; back: the idea in one line, with the part it comes from. Cards come from the signals cards (spot the pattern), the key facts of concept topics, and the gotchas. Tap to flip, then Knew it or Not yet; a Not yet card comes back once at the end of the same deck (not in the next segment's recap). The end screen lists the Not yet cards with links. The deck saves its place in the browser, so leaving to open a part and coming back keeps it. Flip, then mark; no swipe (Sairam, 8 Dec). Under the card: **Undo last card** (steps back one mark, also undoes Start over) and **Start over**. Cards must be usable on their own: say when (the condition), which way (L moves right), and name the language before each snippet (Python <code>x in lst</code>, Java <code>lst.contains(x)</code>, C++ <code>std::find</code>; Sairam, 8 Dec). Continue on the home page skips it (tag `optional`). Agreed with Sairam on 8 Dec; M1 S1 has 28 cards: the first 20, plus on 9 Dec the top 8 of 14 proposed from the quiz tag pass (growth ratios, loops after each other versus inside, a pointer that never goes back, slices and recursion use space, when sorting does not help, comparator traps, sort by end to keep the most meetings, mid stays after a swap with hi). Each card has a permanent id (`r01` to `r28`, first field of each `RECAP` entry) and the deck's place is saved by card id, so cards can be added, removed or reordered without resetting anyone's place: a new card joins the end of the first pass. Give a new card the next unused id and add it to `content/quiz_ids.json`. Do not change the board's `key` (`m1s1-v2`); it names the saved deck.

**Advanced parts.** Material that needs later tools gets its own part at the end of the topic, tagged `advanced: come back later`, with the prerequisites in its first card (1.6 needs a set, a stack, a heap, counting sort, lists of lists). The main part links to it. Continue on the home page skips advanced parts.

**Templates.** Use the template that fits the part; when none fits, make a new one and add it here.

- *Data structure:* what we already know and what problem it leaves; the concept; operations and their cost; implementation and the library calls in three languages; textbook problems; problem patterns; where it is used.
- *Pattern or algorithm:* the problem and a tiny example; solve it by hand; build the idea in stages (below); signals; code; variations ("what change to the known technique does this need? try the simpler version first").
- *DP problem (from DP_-_Overview):* the subproblem and its states; the recursive relation with the recursion tree; the overlapping subproblems; base case; memoised top-down code; tabulation; space optimisation.

**Dependency line.** The first card of a part (or topic) says which earlier parts it needs, as links, and only the pieces needed ("needs reverse from 2.3"). Never link forward.

**Simple examples in the main part.** Each idea gets the simplest example that meets the objective (1.3: two inputs, values not length, a condition, a fixed 26; 1.4: one loop that is O(n²), runs of equal values and a fixed outer loop that are O(n), one line that hides a loop). Harder examples move to the advanced part.

## Learn tab

- Open with why the learner needs this only when starting cold would feel random (1.1: "Two programs can both give the right answer. One copes with a big input and one does not."). When a part builds on the previous one, one linking sentence in the problem card is enough (2.4: "You can now reverse any range. This part uses that to build rotation, which is also an interview question on its own.").
- State the problem first, in plain words, with a tiny example. Do not discuss a nuance of a problem the learner has not met (5.1's first draft talked about pointer rules before saying what two sum is).
- Define every input a walkthrough uses (1.4's sliding window first ran without saying what the target t was).
- Never point forward to parts the learner has not reached (1.5 first said "you have already seen" 2.3 and 2.4).
- Cards are short: a sentence or two, key terms in bold, concrete numbers.
- Put a toy where the idea lands, not after a wall of text.
- If the objective names a term, teach the term (2.1's first draft expected address arithmetic but never introduced the index).
- Close with a "Say it in an interview" card only when the part gives the learner a real interview moment: two or three sentences they could say aloud while proposing an approach or defending its cost. It uses only what this part and earlier parts taught (claim, reason, time and space), and keeps good habits (name the brute force first, ask about the limits). Drop it where no such moment exists (Sairam, 9 Dec: a forced card reads as AI filler; 1.1 and 1.2 have no code yet and 2.1's card was a recited definition, so those three were dropped; the 9 Dec review also removed forward references (a hash set in 1.4, rotation in 2.3), three languages in one breath (3.2) and a false claim in 5.1).

## Build an idea in stages

Learned on 3.1 (Sairam's feedback: the first draft was "force fit, unnecessarily complicated, endless choosing"). When a part teaches an insight that beats brute force, build it the way a teacher would at a whiteboard, one small goal per stage:

1. **By hand, tiny, everything listed.** List every case of a tiny input and have the learner work out each result by typing it (3.1: all 4 triplets of a 4-packet array; the learner types each gap, then taps the smallest).
2. **Count the work as n grows.** A table of how many cases there are for growing n and how long checking them takes (3.1: triplets for n = 4 to 10⁵, 19 days at 10⁵).
3. **The insight as a discard rule, made visible.** Work from the program's view (principle 11): no picture that gives the answer away. Show everything the rule throws away, with the answers hidden, so the learner has to use the rule rather than scan numbers (3.1: all 15 triplets that use the smallest packet, gaps hidden; tap the fairest, then watch the other 14 crossed out and drop the packet; 15 + 10 + 6 + 3 + 1 = 35 triplets settled by 5 checks). Same shape as 5.1.

4. **Bridge from play to code.** After the learner has done it by hand, have them build the code from their own answers: fill the blanks of the real code with choices, run it on the same kind of input, and see the order or result it gives (3.2: the two levels of the word rule become the two blanks of the key or comparator). Sairam: the play alone did not carry over to the code.

Every tap in a stage must be a decision with a reason. Pressing "Next" through narration, or tapping every element of every window, is busywork. Tap budget: a challenge tab should pass in about 10 taps or fewer, and a tiny-input stage in about 15.

Small inputs hide the point: with 7 numbers a learner finds the answer by eye, so sorting looks pointless. Use the tiny input to teach the operation and a growth table to make the cost felt.


**Activities to consider.** Play is key; pick what fits the objective, do not force one in.

- *X or not X:* a classification game (Sairam's "Heap or not heap, let's play"). Quick taps, good on a phone.
- *Guess the output, then find the pattern:* show worked examples, have the learner predict the next, then name what the solutions share.
- *Make one:* a build task with several valid answers ("make a heap of [...]"); the board checks the property, not one fixed answer.
- *How would you do it by hand?* before any code.

A **toy** is free play with instant feedback (5.1: tap any two numbers, see their sum, see a number crossed out only when the check proves it useless).

A **challenge** has a goal, two or three tests that show pass, fail or pending, a Hint button, and one coaching sentence after every move. The learner reaches the goal by manipulating something, not by answering a question. If a task is really a question with a fixed answer, it belongs in the Quiz.

| Part | Bad challenge | Good challenge |
| --- | --- | --- |
| 1.1 | Pick the cheapest of three formulas with tricky constants | Four mystery programs: grow N, read the ratio, name the family (guessing before growing N is blocked) |
| 2.1 | Five questions ending in address arithmetic | Hands-on index tasks, including adding a student and seeing the last index change |
| 5.1 | A multiple-choice question about which pointer moves | Drive the pointers. Tests: find the pair, at most n − 1 checks, never discard part of an answer, every move follows the sum |

Rules learned so far:

- **Test the objective, not a side skill.** Prefer large, realistic numbers over trick numbers.
- **Every move must be justified.** A board must not reward a move that happens to work for the wrong reason (5.1 once accepted throwing away 9 when the sum was too small).
- **Match the challenge to the level of the topic.** For simple operations the challenge is the mechanics (do the shifting yourself). A decision problem comes second, with no predict gate.
- **Show a process one step at a time.** Start with an empty box, move one element per step with a Next step button and a one-line caption (2.2 is the model). Step data is generated in Python by running the algorithm.
- **Drop a tab that only repeats Learn** (2.3 has no Challenge).
- **Teach one case, let the learner work out its twin** (2.4 teaches left rotation; the challenge asks for right). This is a logic try in the app; a coding try belongs in a try part. Change the inputs Learn used (2.4 Learn k = 2, challenge k = 3 on 7 elements).
- **Do not show the answer on screen.** Colours or markers that help in Learn can give the answer away; start the challenge plain and let Hint turn them on.
- **Show counts only after a correct pick** when the counts would reveal the answer (2.2 workloads).
- **Ask the question the tab is about.** "Tap the line that keeps this O(n)" when the key line itself costs nothing (1.4).
- **Think like the program.** When a picture would give the answer away, hide it and allow only the moves a program has (compare two items, sort). The picture can appear after the verdict (4.2's clash check: Sairam spotted the clash on the diagram, so sorting felt pointless).
- **Never mutate course data in a board.** Copy arrays per render (2.1 once kept a sixth box after leaving the tab).
- **Coaching must be true in every state.** Check each message against the edge cases: an empty range (lo = mid = 0), neighbours (no closer partner), a move that a later step can repair (6.1 once said a skipped value "stays out of place" when a later swap fixed it).
- **One test per idea.** Drop a test that can only fail together with another (7.1's "one pass" test).
- **Never render an optional attribute as null** (`disabled:null` disables the element for good). Set the property in code only when true.

## Cards for patterns

- **Signals card** for each problem pattern: the words or features in a problem statement that point to it (from Sairam's keyword lists in the Hashmap patterns deck). Write it with `sig(title, ...)`, titled "Spot a … problem": it has its own look (amber, with a Signals tag) so learners can find it again. M1 S1 has one in 3.1, 3.2, 4.2, 5.1 and 5.2.
- **Contrast card** only when two patterns are easy to confuse and the difference is worth it (pair sum stores the value; subarray sum stores the running sum).
- **Common errors and library gotchas** where they really bite: loop start and end, `abs` in a comparison, Python heaps are min heaps and C++ `priority_queue` is a max heap.
- **Define terms that sound alike** the first time they appear (subarray, subsequence, subset).

Decided against: a recall or summary card in every part (it would make the course heavy). Instead, each segment ends with one optional **recap** (below).

## Predict then play

A prediction gate is optional. Use it only when the learner probably holds a belief worth testing ("5N + 100 steps: what happens when N doubles?"). Not for trivia ("index of the last of 5 boxes?"). When used, the board shows greyed out behind the question and unlocks when answered or skipped.

## Quiz tab

- **Quizzes are optional** (Sairam, 9 Dec), so the course suits both hands-on and theory-first learners. A part is finished when its Learn and Challenge tabs are ticked (Learn alone when there is no Challenge); answering every quiz question also finishes it. The tab label stays "Quiz"; a line at the top of the tab says it is optional. The topic quizzes (1.q, 2.q) are tagged `optional`, so Continue skips them. The segment checkpoint (S.q) still counts.
- **No repeats.** A question must not redo a board the learner has just done with the same numbers or the same task (the 9 Dec tag pass removed 26 such questions). Each question is either *recall* (worth seeing again: a candidate for the recap) or *check* (a quick test that the idea landed). The tag list is in the doc [M1 S1 quiz tags and recap proposal](https://claude.ai/artifact/5UtVeoMxxyMwq41EGA5XsW).
- **Quiz item ids are permanent** (9 Dec, ahead of login). Every `mcq`, `multi` and `order` call ends with `id="…"`, and saved answers are keyed by it. The 132 items of 9 Dec kept the ids they had by position (`5.1-0`); the number is now just a label.
  - A new question takes a new id, the part id plus the next number never used in that part (look in `content/quiz_ids.json`), and the id goes into that file's `issued` list.
  - Removing a question: delete it and add its id to `retired` (it stays in `issued`). Never renumber the others and never reuse an id.
  - Fixing wording, a typo or an explanation keeps the id. A question whose meaning or answer changes gets a new id (and the old one is retired), so an old answer never counts for a different question.
  - The build fails on a missing, repeated, unlisted or reused id.

- Keep questions that deepen understanding or are important. No target count.
- Reuse Sairam's existing quiz items where valid (tag [E] correct, [F] needs a fix, [N] new in planning).
- Most answer keys are computed by running Python at build time, and the build fails on a wrong one. The Java and C++ versions of quiz snippets are only compiled at build time, not run, so the quiz review (above) runs them.
- Options are shuffled by the app; answers are stored by option text.
- Types: `mcq`, `multi`, `order`. Snippets are given in Python and translated in `content/lang3.py` (compiled at build time), or passed as a ready three-language dict.

## Copy-prompt cards

Built by `content/prompts.py`:

- `P_VIZ` (Challenge or Learn): asks an AI chat to build a visualizer for the learner's own inputs, verifying its logic by running code.
- `P_QUIZ` (Quiz): asks for more questions on the objective.
- `P_WALK(what, codes, track)` (Code tab only): a trace tutor, one version per language. Sairam tested it in ChatGPT. Rules: the goal is learning to trace, never to guess the final answer; show the code with line numbers and a small input; set up a trace table (line about to run plus the things to track, and why); the AI fills the first two or three rows by running code; then the learner fills each next row, gets checked, and gets the row only after two tries; at the end name the key line and offer a rerun on an edge case; ask if anything is unclear. Write what to track into `track` (array: the array, loop variable, value moved; two pointers: left, right, sum, decision; recursion: the call stack; tree walk: current node plus the stack or queue).

## Code and languages

- Every piece of code is in Python, Java and C++: code blocks, quiz snippets, toys and challenges. One "Code in" switch under the objective on every part (and on home) is saved in the browser; every code element follows it.
- Verified at build time: `content/verify_code.py` (Code tabs), `lang3.py` (quiz snippets), `loops3.py` (loop programs written once, printed in three languages, step counts checked by running Java and C++), `growvar.py`, `simple1.py`, `adv.py` (Topic 1 examples).
- Prose names all three languages where it mentions a call (`x not in out`, `out.contains(x)`, `find`). Chip and button labels use plain words ("j runs n times").
- Check every example from a source by running it. Sairam's Topic 1 notes had four bugs (removing while iterating, C++ `s += ch` is not O(n²), a Java typo).
- Long code lines scroll sideways inside the code box. Do not wrap them. Keep lines short so most fit at 360px.
- Link GFG and LeetCode only after the idea is taught, in try parts. LeetCode problems come from the mapping sheet `gfg_lc_guide_verified_for_topmate.xlsx`, looked up by GFG link, never by problem name. Follow its Verified column, using the rules in the plan's LeetCode section. Mark Premium problems. Tamil-only material is dropped unless usable.

## Writing style

Plain words, short sentences, concrete numbers, key terms in bold. Feedback names the specific mistake ("you multiplied by 8, but index 7 is 7 steps from the start"), not just "wrong".

## UI rules

- Colours follow VS Code's Dark Modern and Light Modern themes, with VS Code blue as the accent (Sairam, 8 Dec; it replaced the teal of the system design app). Fonts stay: Bricolage Grotesque headings, Inter body, JetBrains Mono code. Light and dark mode.
- Every colour is a variable at the top of `src/style.css`; boards and content use no hard-coded colours. `--accent` is for links, borders, bars and the selected state; `--fill` is the solid fill of buttons, active tabs and the flashcard answer face (in dark mode it is darker than `--accent` so white text stays readable).
- Colour carries meaning: green (`--ok`) is correct, passed or done; red (`--bad`) is wrong; yellow (`--hi`) is a highlight or the Signals card. Never use the blue accent to mean "correct". Text colours keep at least 4.5:1 contrast with their background.
- Check at 360px and 390px. No horizontal page scroll. Wrap titles and table headers. Tables wrap or scroll inside their card. A row of up to 7 array cells fits on one line on a phone.
- Show big numbers compactly (2×10⁷).
- Tab labels stay short. No empty boxes or leftover placeholder text. Totals only where adding makes sense.

## Building and checking a part

1. Write the part in `content/m1s1.py` (every quiz item and flashcard with a new permanent id, see the Quiz tab rules) with the helpers `part`, `step`, `card`, `soft`, `prose`, `think`, `code`, `table`, `prompt`, `nxt`, `quiz`, `mcq`, `multi`, `order`, `board`, `prac`; try parts use `kind="try"`, advanced parts a `tag`.
2. Add Python assertions for every number a board or question relies on.
3. Run `python3 build.py`. It fails on a wrong key or a broken snippet.
4. Play it with Playwright at 360px and 390px, in at least two languages: solve each challenge right and wrong, read the coaching, check overflow and console errors, read the screenshots.
5. Run the quiz review on the part (`tests/quiz_review.py`, above).
6. Commit and push to `main` (publishes to GitHub Pages).
7. Wait for Sairam's reaction before the next part.

## Boards available (src/boards.js)

| Board | Used for |
| --- | --- |
| growth (orders, bigO, budget, families), slider, mystery | Topic 1.1 growth tables, two functions at N, mystery programs |
| terms, simplify | 1.2 term shares and the constant; strike out terms |
| linecount, build | 1.3 line counts per n; build a program for a target class |
| growvar | 1.3 and 1.6 "which variable grows" with code and input presets |
| spot, foo | 1.4 tap the line that decides the cost; one loop that is O(n²) |
| steps | Generic step-through (array, highlights, pointer labels, temp box, code line), data generated in Python |
| idx, tasks, array | 2.1 indexes and tasks |
| looktoy, shift, shiftchal, workloads | 2.2 search, shifting toy and challenge, which array for which job |
| revchal, rotchal | 2.3 reverse by swapping; 2.4 rotate with reversals (colours behind Hint) |
| pairtoy, ptrchallenge, pointer | 5.1 two sum toy and challenge; triplet, container and move-zeros walks |
| chocpick, chocslide, choc | 3.1 in stages: all triplets of 4 packets listed, the learner types each gap and taps the smallest; sorted: every triplet using the smallest packet with gaps hidden, tap the fairest, the rest are crossed out, drop it; challenge: sort, tap each window's first packet, give out the best |
| cmpsort | 3.2 "you are the comparator": the sort (insertion sort on neighbours) asks which of two highlighted items goes first; Learn blocks a wrong answer and explains it, the challenge applies it (the sort trusts you) and tests the final order and every answer. Rules: asc, desc, lenalpha, marks, order |
| cmpbuild | 3.2 bridge from play to code: the code with blanks for each level of the rule (options per language), "Run it" sorts the same kind of items with the chosen code and names the wrong blank (or says which blanks are off when more than one is). Choices stay when the language changes. The code wraps here so the blanks stay visible at 360px |
| ivlab | 4.1 interval timeline tasks: draw [s, e) or [s, e] pairs, who is inside at time t, event order, busiest moment (bars hidden so the learner uses events). cfg.chal gives challenge tabs with tests |
| ivmerge | 4.2 merge: hand mode (tap two overlapping intervals, buttons labelled by values) and walk mode ("Merge into it" or "Start a new one" after sorting by start) |
| clash | 4.2 challenge from a program's view: no picture, only the list of 8 meetings. Sort by start, end or length, compare neighbours (budget n − 1 checks), then "Clash found" (needs a checked clashing pair) or "No clash" (needs every neighbour checked after a sort by start or end). The timeline shows only at the end |
| cmpbuild (results mode) | cfg.results keyed by the chosen option ids gives the output for non-sort code (4.1 events, 4.2 merge) |
| tripick | 5.2 stage 1: tap any three numbers, see their sum, count triplets tried |
| tripwalk | 5.2 fix one, then two sum: the fixed number, L and R on the numbers after it, the needed pair sum. Learn mode blocks a wrong move and explains it, finds one triplet and counts triplets settled. Challenge mode (cfg.scen tabs): record every different triplet; tests: all found, no repeats, every move has a reason (including Skip for a repeated fixed number) |
| (wins.js) | Not a board: completion pill, segment card, badges and today's plan (see Celebrations) |
| flash | Segment recap flashcards (`kind="recap"` part): a card deck with a 3D flip (question face, blue answer face), Knew it / Not yet slides the card away, progress bar, the end screen shows the score and links the Not yet cards' parts. Undo last card and Start over sit under the card and on the end screen; no swipe |
| countfill | 6.1 count and replace: the learner types how many of each value, the board writes them back |
| classify | X or not X: each item has chips for the options, a wrong pick explains itself (6.1 "which trick fits?") |
| homes | 6.1 index approach: value v lives at index v − base; tap the home cell to swap the value at i there. Learn blocks wrong taps and skips values already home; the challenge (cfg.scen, other bases) has "It is home: move i on" and tests sorted, at most n − 1 swaps, every swap sends a value home |
| rw | 7.1 read and write pointers: kind two (Keep or Skip for a rule: nonzero, even, neg) and kind three (lo, mid, hi with four move buttons, including the trap of moving mid after a swap with hi). Learn blocks wrong moves; the challenge (cfg.scen) tests the grouping and every move |
| water | 8.1 walls as bars with the water drawn: toy (tap two walls), learn walk (drop the shorter wall; wrong moves blocked; the last pair is settled for you), challenge (save a new best, drop the shorter wall; three tests) |
| timeline, merge, tally, swap, range, pointer | Old-shape boards, no longer used by M1 S1 parts (tally and pointer were 6.1 to 8.1 before the rebuild) |

New topics usually need one new board, designed from the objective.

## Status

- Every M1 S1 part is rebuilt in the new shape: Topic 1 (1.1 to 1.5, plus advanced 1.6), Topic 2 (2.1 to 2.4), 3.1, 3.2, Topic 4 (4.1, 4.2), Topic 5 (5.1, 5.2), 6.1, 7.1, 8.1 (built together on 8 Dec at Sairam's request). Try parts: 2.2.1, 2.3.1, 2.4.1, 3.1.1, 3.2.1, 4.2.1, 5.1.1, 5.2.1, 6.1.1, 7.1.1, 8.1.1. The recap has 28 cards. M1 S1 has 132 quiz questions after the 9 Dec tag pass.
- Topic quizzes and the checkpoint stay plain quizzes. Next: Sairam's review of 6.1 to 8.1, then M1 S4 (needs its guide doc).
- 6.1 teaches count and replace and the index approach (Sairam's Array deck). The deck's third special-sort approach, the pointer approach for 0s, 1s and 2s, sits in 7.1 as "three groups" because it builds on read and write pointers (Sairam agreed, 8 Dec).
- 8.1 is try-first: a Try it first card after the toy sends the learner to 8.1.1 before the walkthrough.
- 3.1 has five tabs (Learn, Challenge, Compare, Code, Quiz): Compare holds the guide's "second problem, good for trade-off comparison". Five tabs fit at 360px.
- The app is M1 S1 only. M1 S4 onward is not built.
- Live site: https://sairam-m.github.io/dsa-course/ (GitHub Pages from `docs/`).

## Random practice and the module page (agreed 8 Dec)

Target practice lives in the try parts; random practice is the other half of Sairam's practice plan. The design doc is [Random practice: cut-offs and M1 draft sets](https://claude.ai/artifact/DfsqNXNYjgBuUopB4Ymj8x); the problem table and scripts are in the project files under `random-practice/`.

- **Sets:** 2 problems after each segment (1 from the pool, 1 wild card) and 4 at the end of each module (3 pool, 1 wild card), about 25 minutes each. 12 per module, 72 in all. Fixed sets (seeded draw, checked by hand), never a fresh draw.
- **Pool:** every topic studied so far in the course (it grows), from Top Interview 150, LeetCode 75, Grind 169, NeetCode 150 and Blind 75 (314 problems). Filter by difficulty first, then an acceptance cut-off per module (M1: Easy 55%+, plus one Medium 60%+ at the module end). No Premium, no problems used in try parts, no repeats.
- **Wild card, generic rules with per-module overrides:** at most 4 segments ahead; input uses only data structures the learner has met; solvable slowly with what they know.
- **Topic labels hidden.**
- **Tagging check per module:** each problem's "ready after" segment comes from its LeetCode tags; check it against that module's Notion content (Sairam uploads it) when generating the module's sets.
- **Pages (Sairam, 9 Dec):** the entry page (`#/`) lists all six modules (only Module 1 opens; the others say Coming soon). The module page (`#/m/1`) lists the segments, each with Open segment and a random practice button ("Start" or "Go to", with "n of 2 tried"), and a Timed round card at the end. Random practice has its own page per set (`#/rp/1/s1` to `s4`, `#/rp/1/end`): the explanation sits in a collapsible "How random practice works" card (open until the learner has ticked any random practice problem, then closed), then the problems. A set opens when its segment is built; the module's 4 open when every segment is. The segment page (`#/s/1`) goes back to the module page and ends with a row to its set. Part pages go back to the segment. Data and checks: `content/practice.py` (no repeats, none of the try-part problems, the module's cut-offs, module subtitles); the page never gets the wild-card flag or the acceptance rate.
- **Each problem:** "Problem n · difficulty · 25 min", the LeetCode link, an optional notes box (saved in the browser), "I tried it" and Revisit. The learner is not forced to write an approach (Sairam, 9 Dec); a try counts once "I tried it" is ticked. After the tick: the NeetCode video when one exists, else LeetCode's Solutions tab.
- **Segment titles for M1 S2 to S4** come from the Notion DB pages per segment; they are drafts for Sairam to rename.
- **Notion exports (checked 8 Dec):** one per module (M1 `ad2059fb`, M2 `6da060cd`, M3 `f8a2b960`, M4 `ead142b2`, M5 `cc5bb79c`, M6 `f0cafb4c`). Each holds every DSA DB page of its module (Notion cuts long page names to 50 characters). Each zip also carries the whole DSA DB table (205 rows). Module 6 has 12 pages with no segment (Tarjan, max flow, Bellman-Ford and similar). Five small link-only subpages that wrap a GfG link (Find the Missing Number, BST from level order and three others) are not exported.

## Celebrations and today's plan (built 9 Dec, approved by Sairam the same day)

Code in `src/wins.js`, styles at the end of `src/style.css`, test `tests/test_wins.py`. Preview every moment at `#/wins` (not linked from the app; Sairam found it helpful for reviewing, so keep it current when a moment changes).

- **Three tiers, so a bigger win feels bigger.** Part finished (Learn and Challenge, or every quiz item, or a try part ticked): a small pill slides up at the bottom for 3 seconds with a sparkle, no popup; back on the segment page the part's dot pops. Segment checkpoint finished (every S.q item answered): a small card with a light confetti burst, three stats (parts finished, checkpoint right first try, problems tried) and "Start random practice" as the next step (Segment 2 is not built). Random practice set, timed round or module finished: a gold badge with rays and more confetti.
- **Each moment fires once** (`mem.won`). Progress saved before this release is recorded silently, so nobody gets a burst on first load. Unticking and ticking again does not repeat it.
- **Today's plan:** its own look so it does not read as a module or an info card (Sairam, 9 Dec): a blue-edged block with a tint, a dated header ("Today · Wed 9 Dec", "My plan"), a 3-step meter that fills green, and three numbered slots, empty ones dashed with "+ Add a part". It sits on the segment page (and on the module page once it has parts). "Suggest 3" takes the next three parts Continue would pick; "Pick parts" turns the part list into add buttons with a sticky "n of 3 picked, Done" bar. Finished parts cannot be added. A finished part is struck through with a sparkle the next time the segment page shows; when every planned part is done the pill says "Today's plan done" and the card shows "Day done" with Plan more. On a new day, finished parts drop off and unfinished ones stay.
- Colours come from the theme variables (`--ok`, `--hi`, `--accent`, `--fill`). With reduced motion on, nothing moves; the same pill, card and badge show still.

## Progress storage (9 Dec, ahead of login)

Progress is one object (`mem` in `src/app.js`) saved in the browser under `dsa-m1s1-v1`, with a version number `v` (now 2). Everything in it is keyed by something permanent: quiz item ids, flashcard ids, part ids, tab ids, problem links. `migrate()` in `app.js` upgrades an older save on load, one version step at a time; it only adds, never deletes, and a save from a newer version is read but never overwritten. Version 2 moved the recap deck's place into `mem.deck`. Login later is a version 3 step plus a change to `load` and `save` only (for example Supabase or Firebase from a script tag; the views do not change). Problem ticks are keyed by link, so swapping a problem's link drops its tick (Sairam: fine, swaps are rare). The preview's screen bookmarks (`mem.flow`) are a convenience kept in the browser only, never synced. Any change to the saved shape needs a migration step and the tests in [STORAGE_CHANGE_LOG.md](STORAGE_CHANGE_LOG.md).

## Open items

- **One card at a time (preview, 9 Dec).** A first reviewer on a phone and Sairam found lesson pages congested, mostly the theory parts (the personas never flag visual crowding, so check screenshots for it). A Brilliant-style 1.1 is at `docs/preview/` (https://sairam-m.github.io/dsa-course/preview/#/p/1.1), built by `build.py` from `content/preview.py` (shorter 1.1 Learn cards), `src/preview/flow.js` and `src/preview/flow.css`; the live page is unchanged. Slim header (back, number and title on one line, Goal button for the objective, theme icon), underline tabs with ticks, no language picker on a step without code, Learn as one screen at a time (a text card starts a screen; boards and tables join the card before them) with a dot meter and a fixed Back and Continue bar; the last screen's button is the step's next link. Its progress uses its own save key. Round 2 (Sairam, 9 Dec): a board with a goal holds Continue until its coaching turns green, with the goal shown above the bar and a "Skip for now" link (a soft lock, so a stuck learner can move on); the Quiz is one question per screen ("Question 1 of 3", Continue after an answer or Skip, then an end screen with the score, the more-questions prompt and the try part or next part); Challenge and Reference stay one page. Buttons, options and icons get a stronger edge (`--edge`, about 3:1 in dark mode) because borders vanished at low screen brightness. Round 3 (Sairam, 9 Dec, from his phone screenshots): the 1.1 Challenge had no clue what to do, so in the preview it is guided too: a warm-up screen (the prediction), then one mystery per screen with numbered steps (1 Double N and watch the steps, 2 Name its growth family; the family buttons wait for two doublings), then a summary with the tests. Card edges are a little stronger (`--cardedge`). The soft lock shows only a small Skip link (Sairam: the goal text above the bar was too many options). If a language picker comes back, make it a small chip in the header row, shown only on tabs with code. Test: `tests/test_preview_flow.py`. Sairam plans to get his friend's feedback before any rollout.

- New rules from the teaching decks (templates, dependency line, signals cards, try-first/see-first tags, timer cue in try parts) apply from 3.2 on; parts built before 3.2 get them in a later sweep. The Revisit tick is in the app for every try part.
- Not seen: the guidance videos, and the Stack, Queue, Deque, crossover and KMP quiz forms.
- Old M1 S1 quiz fixes were not carried over; the new quizzes were written fresh.
- GFG, LeetCode and Drive links have not been opened.
- The visualizer and quiz prompts have not been tried in a real AI chat (the trace prompt has).
- 4.2.1 has no LeetCode practice for sorting by end (the mapping sheet has none); 435 Non-overlapping Intervals is a candidate, Sairam's call.
- Stacks and heaps: which module teaches them (1.6 says "later").
