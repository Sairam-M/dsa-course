# Storage change log

How saved progress changed, and the tests that proved nothing validated was altered. Plan reviewed by Sairam on 9 Dec: [Progress storage before login: plan and test plan](https://claude.ai/artifact/UdeW9ZD5zfnAH7Hd9op17H). The rules that apply from now on are in the guide under "Progress storage" and the Quiz tab's "Quiz item ids".

## Version 2 (9 Dec)

**What changed**

1. Every quiz item has a permanent id written in `content/m1s1.py` (`id="5.1-0"`), equal to the id it had by position, so no saved answer needed converting. `content/quiz_ids.json` lists every id issued and retired; the build fails on a missing, repeated, unlisted or reused id.
2. Every recap flashcard has a permanent id (`r01` to `r28`). The deck's place is saved in the progress object (`mem.deck["m1s1-v2"]`) by card id, not in its own key by position.
3. The progress object has a version, `v: 2`. `migrate()` in `src/app.js` turns a version 1 save (no `v`) into version 2 by copying the deck's place from `dsa-flash-m1s1-v2`. It only adds. A broken save is kept aside under `dsa-m1s1-v1-broken`; a save from a newer version is read but never overwritten.

The old deck key `dsa-flash-m1s1-v2` is left in browsers for one release so a rollback loses nothing. Remove this note, and the key in Reset progress, in the release after.

**Tools** (in `tests/storage/`)

| Script | What it does |
| --- | --- |
| `stamp_ids.py` | One-off: wrote each item's position id into its `mcq`/`multi`/`order` call. Inserts only `id="…"`; fails if one call site makes several items |
| `snapshot.py OUT` | Dumps the whole built course (live and preview) with item and card ids removed, plus each item's id next to its position id |
| `check_source_diff.py REV` | Removes the inserted ids from `m1s1.py` and diffs against REV; prints any other changed line |
| `test_migration.py OLD_DOCS NEW_DOCS` | Playwright at 360px: plays the old build to make a real save, loads it in the new build, and the edge cases below |

**Results** (baseline: commit d986933, the last commit on `main` before this change, which includes the interview card fixes)

| # | Test | Result |
| --- | --- | --- |
| 1 | Whole-course snapshot, ids removed, before and after | Identical (byte for byte) |
| 2 | Each of the 132 item ids equals its old position id; each of the 28 card ids matches its position | Pass: 132 of 132 items, 28 of 28 cards |
| 3 | `quiz_review.py` on every part: `quiz_blind.txt` and `quiz_keys.txt` before and after | Identical (both files) |
| 4 | `check_source_diff.py`: lines changed in `m1s1.py` other than the inserted ids | 132 quiz ids and 28 card ids inserted; the only other changed lines are the helper functions, the id check in the finalize block and the flashcard list (43 lines) |
| 5 | `build.py`: every key verified, all Java and C++ compiled and run, ledger checked | Passes (34 parts, 132 items) |
| 5b | Ledger checks fire: item without id, shared id, id not in the ledger, removed id not retired, retired id back; and pass when the ledger is right | All 7 cases behave as expected |
| 6 | Real save from the old build (Java, quiz answers right and missed in 1.q and S.q, 2.1 Learn ticked, 2.3.1 tried and Revisit, a random practice tick and note, today's plan, recap stopped at card 10 with two Not yet and one undo): what the learner sees on 9 pages is identical in the new build, no celebration fires, no errors | Pass (all 9 pages identical) |
| 7 | After migration: `v: 2`, every old answer and tick present, celebrations unchanged, deck place stored by card id, old deck key still there | Pass |
| 8 | Reload twice: storage identical. The deck shows the same card, saves its next card, and undo works after a reload | Pass |
| 9 | Empty browser; broken save; save without a deck; finished deck; a `v: 3` save (not overwritten after answering a question) | Pass |
| 10 | A card added at the front of the deck: a learner mid-deck keeps their card, and the new card comes at the end of the first pass, once | Pass |
| 11 | Reset progress clears answers, ticks and the deck, keeps the language; the deck restarts at card 1 | Pass |
| 12 | `/preview/` keeps its own save; `test_preview_flow.py` output is identical except that the untouched live save now shows `"v":2` | Pass |
| 13 | Every script in `tests/`, run on the old and the new build: output compared line by line | Same output on old and new for all 15 scripts, except `test_preview_flow.py` (test 12). `test_1_3_1_4.py` stopped with the same error on both builds because it still used the old 1.3 and 1.4 examples (since moved to 1.6); it was updated to the current examples on 9 Dec and passes |
| R | Rollback: the new save opened in the old build shows the same home, quiz, revise, practice and try pages | Pass |
