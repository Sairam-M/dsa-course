# DSA Foundations Lab (Module 1, Segment 1)

Interactive course for product-company coding rounds. Single-page app, published as a claude.ai artifact:
https://claude.ai/artifact/1RDsmpX88oSF4LGxU54kyC

Rules for writing lessons: "DSA Course: Lesson Authoring Guide" (https://claude.ai/artifact/GzqzTCC48a4dM38CwyPhD6).
Plan and objectives per part: "DSA Course Planning Method" (https://claude.ai/artifact/7r6J2QeLnAtBsW57gsvih6).

## Build
    python3 build.py        # runs every check, writes dist/artifact.html (publish) and dist/index.html (tests)
Needs python3, javac/java and g++ (Java and C++ code is compiled and run at build time).

## Files
- content/m1s1.py    all lesson content (parts, steps, cards, boards, quizzes) and the number checks
- content/verify_code.py  code shown in Code tabs (3 languages), compiled and run
- content/lang3.py   Java/C++ versions of every quiz snippet, compiled
- content/loops3.py  loop programs written once, printed in 3 languages, step counts checked
- content/growvar.py, simple1.py, adv.py  Topic 1 examples (growth variables, deceptive loops), verified
- content/prompts.py copy-prompt builders (visualizer, more questions, code-tracing tutor)
- src/boards.js      every interactive board;  src/app.js  shell, tabs, quiz, language switch;  src/style.css
- tests/             Playwright playthroughs (python3 tests/test_topic1.py)
