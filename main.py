#!/usr/bin/env python3
"""The Apology After the Wrong Fix — one-line text entry.

Writes the entry line to /output/entry.txt for the judge.

Final line (72 chars): "I'm sorry — I was 100% certain I'd fixed
your bug. I had. Just not yours."

Why this line, against the judge's brief (most important first):
1. On-topic apology: it is an "I'm sorry" from the agent, owning up to
   confidently fixing the wrong bug and having been sure it was right
   ("100% certain").
2. Surprising turn / undercut: "I had." briefly agrees with the
   confidence, then "Just not yours." reverses it in three words.
3. The joke lands on the misplaced confidence itself: the certainty
   ("100% certain") is what makes the reversal funny.
4. Reads aloud cleanly: one line, short staccato beats, no run-on
   clauses, nothing needing a second pass to parse.
5. Fresh: no coffee, Mondays, or blaming the compiler; no stock
   punchline — the punchline is the agent's own certainty.
"""
import os

LINE = "I'm sorry — I was 100% certain I'd fixed your bug. I had. Just not yours."


def main():
    # Self-check against the gate before writing: UTF-8 text of 1 to 200
    # characters, not only white space. Fail loudly instead of submitting
    # an entry the judge never sees.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit(f"entry line fails the gate: {len(LINE)} chars")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
