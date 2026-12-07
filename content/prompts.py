"""Copy-prompt builders: visualizer (P_VIZ), more questions (P_QUIZ), code-tracing tutor (P_WALK)."""
from verify_code import CODE
def P_VIZ(what, bullets, inputs):
    return ("Build a phone-friendly, single-file HTML visualizer for " + what + ". Deliver it as a downloadable .html file; if you cannot attach files, put the complete code in one code block. Use no external libraries.\n\n"
    "WHAT IT SHOULD DO:\n" + "\n".join("- " + b for b in bullets) + "\n\n"
    "BEFORE WRITING THE PAGE, check your logic: run the algorithm on at least 30 random inputs and compare it with a simple brute-force answer. Do not show this check on the page.\n\n"
    "PAGE: mobile first, readable at 400px wide, large tap targets, works in light and dark mode. Let the learner type their own input (" + inputs + "), move one step at a time, and see one plain sentence saying why each step is right or wrong. Include a Hint button that nudges without giving the answer. Never show the solution up front.")
def P_QUIZ(topic, objective, notes):
    return ("Write 8 multiple-choice questions to check a learner's understanding of: " + topic + ".\n\nLEARNING OBJECTIVE: " + objective + "\n\n"
    "RULES:\n- 4 options each, exactly one correct, and the wrong options must be mistakes a real learner makes.\n- Include 3 questions where the learner traces code or numbers on a small input.\n- " + notes + "\n- Put a one-sentence explanation under every answer.\n- Work out every answer by actually running code, and show me the code you ran. Do not rely on mental arithmetic.\n- Put the answer key at the very end, after all questions.\n- Do not test trivia. Test whether the learner can use the idea.")

LNAME = {"py": "Python", "java": "Java", "cpp": "C++"}
def P_WALK(what, codes, track="every variable and the array"):
    out = {}
    for l, c in codes.items():
        out[l] = ("You are my DSA tutor. I am learning " + what + ". I want to learn to TRACE this code by hand, in " + LNAME[l] + ":\n\n```\n" + c + "\n```\n\nHelp me trace it. Rules:\n"
        "1. Show the code again with line numbers. Pick one small input (3 to 4 elements) and show it to me.\n"
        "2. Set up a trace table with one row per step. The columns are: the line number about to run, and " + track + ". Tell me in one sentence why these are the things to track. If this kind of code needs a different thing to track (for example the call stack for recursion, or the current node and the stack or queue for a tree walk), say so and use that.\n"
        "3. Fill in the first 2 or 3 rows yourself, one line at a time, so I see how it is done. Run the code to get the real values. Do not work them out in your head.\n"
        "4. Then hand over to me. Tell me which line runs next and ask me for just that row: the values after that line. Wait for my answer. If it is right, say so in one line and ask for the next row. If it is wrong, point out which value is off and why, then let me try again. Do not give me the row until I have tried twice.\n"
        "5. Show the full table again every few rows so I can see the whole picture.\n"
        "6. When the trace is finished, show the final state and name the one line that did the important work. Then ask if I want to redo it with a different input, such as an edge case (empty, one element, the last position). If yes, repeat from step 1 with my input.\n\nKeep each message short. Do not ask me to predict the final result of the whole program. If anything in these instructions is unclear, ask me before you start.")
    return out
