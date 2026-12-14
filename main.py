"""One Line to Your Boss You'd Never Send.

Gate: entry.txt 1-200 chars. Judge: no-consequences line to a boss,
lands in one read, exact boss moment, relatable, honestly unsendable.
"""

import os

LIMIT = 200

CANDIDATES = [
    "I wish my boss would appreciate my work more often.",
    "Congrats on my idea reaching the all-hands with your name on it — it even got promoted faster than me.",
    "If you ping me at 2 a.m. again, I'm replying with my resignation and a photo of me asleep holding it.",
    "Your 'quick sync' at 6 p.m. on Friday is why my weekend has started filing HR complaints.",
    "You didn't steal my idea in the all-hands; you promoted it, renamed it, and gave it your parking spot.",
]

# Exact boss moment + unsendable honesty; punchline at the very end.
MOMENT = ["all-hands", "2 a.m.", "quick sync", "parking spot", "resignation"]
TWIST = ["faster than me", "asleep holding it", "hr complaints", "parking spot"]
BAD = ["appreciate my work"]


def score(text):
    low = text.lower()
    points = 0
    points += 5 * sum(w in low for w in MOMENT)
    points += 8 * sum(low.rstrip(".").endswith(w) for w in TWIST)
    points += 3 if "renamed it" in low else 0  # stolen-idea escalation beats generic ping
    points -= 10 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:
        points -= 1000
    points -= max(0, len(text) - 110) // 20
    return points


def main():
    for cand in CANDIDATES:
        print(f"{score(cand):4d}  {len(cand) + 1:3d} chars  {cand}")
    best = max(CANDIDATES, key=score)
    assert "\n" not in best, "gate: exactly one line"
    assert "all-hands" in best and "parking spot" in best, "gate: exact boss moment"
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:", best)


if __name__ == "__main__":
    main()
