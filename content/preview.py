"""Preview of the one-card-at-a-time lesson design (Sairam, 9 Dec). Only docs/preview/ uses it; the live site is untouched.
apply(course) returns a copy of the course with the preview parts' Learn steps rewritten into shorter cards."""
import copy

FLOW_PARTS = ["1.1"]

def _c(h, *p): return {"k": "card", "h": h, "p": list(p)}

def _learn_11(old):
    b = {x.get("name"): x for x in old["blocks"] if x["k"] == "board"}
    table = next(x for x in old["blocks"] if x["k"] == "table")
    soft = next(x for x in old["blocks"] if x["k"] == "soft")
    nxt = next(x for x in old["blocks"] if x["k"] == "next")
    return [
        _c("Same answer, different speed", "Two programs can both give the right answer. On a big input, one finishes in a second and the other takes minutes.", "We want to know which is which <b>without running them</b>."),
        _c("Two programs", "Program A does <b>1000 × N</b> steps. Program B does <b>N × N = N²</b>.", "Which is faster? Slide N and see."),
        b["slider"],
        _c("Count steps, not seconds", "A stopwatch measures your laptop. Counting steps measures the algorithm.", "So we ask: <b>as N grows, how fast do the steps grow?</b> That is the <b>order of growth</b>."),
        _c("Shape beats constants", "The 1000 in front of A only moved the flip point to N = 1000.", "After that, N² is slower for good. At large N the <b>shape</b> of the growth decides."),
        _c("Steps in real time", "A computer does about <b>10⁸ simple steps a second</b>. Pick a size and see how long each family takes."),
        b["growth"],
        _c("Each family is a growth pattern", "Ignore the exact numbers. Watch what the steps do when <b>N doubles</b>."),
        table,
        soft, nxt]

def apply(course):
    c = copy.deepcopy(course)
    for p in c["parts"]:
        if p["id"] == "1.1":
            learn = next(s for s in p["steps"] if s["id"] == "learn")
            learn["blocks"] = _learn_11(learn)
    c["flow"] = FLOW_PARTS
    return c
