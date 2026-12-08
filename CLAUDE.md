# DSA Foundations Lab

Interactive DSA course for product-company coding rounds, by Sairam M (99opentabs).
Live site: https://sairam-m.github.io/dsa-course/ (GitHub Pages, served from docs/).

Read these before any lesson work. They are the master copies of every rule and plan:
@guide/AUTHORING_GUIDE.md
@guide/M1S1_PLAN.md

Build: `python3 build.py` (checks every answer key, compiles and runs all Java and C++ code; writes dist/ for tests and docs/index.html for the site).
Test: Playwright scripts in tests/ at 360px and 390px; solve each new challenge right and wrong.
Quiz review: for each new or changed part, before pushing, run `python3 tests/quiz_review.py <part ids>`, solve every item in quiz_blind.txt without looking at the keys, run any code item in Python, Java and C++, then compare with quiz_keys.txt (also check each explanation and that every wrong option is wrong). Fix clear errors; flag judgement calls to Sairam. Details: "Quiz review" in the guide.
Publish: commit and push to main after each finished part. GitHub Pages updates in about a minute.
Keep guide/ current: Sairam does not edit these files himself except on the GitHub site.

Working style: one part at a time, wait for Sairam's reaction; flag decisions that are his, fix clear bugs yourself.
