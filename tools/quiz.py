"""CCNA practice quiz, made for exam nerves.

    python tools/quiz.py               calm mode: no clock, explanation after every answer
    python tools/quiz.py --timed 20    exam mode: 20 questions, 1 minute 15 s each (like the real exam)
    python tools/quiz.py --week 2      only week 2 topics

Questions live in tools/questions.json (add your own!).
Wrong answers are saved in notes/mistakes.md so you review only what you missed.
"""
import json
import os
import random
import sys
import time
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def arg(name, default=None):
    if name in sys.argv:
        i = sys.argv.index(name)
        return sys.argv[i + 1] if i + 1 < len(sys.argv) else default
    return default


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # emojis on Windows consoles
    with open(os.path.join(HERE, "questions.json"), encoding="utf-8") as f:
        qs = json.load(f)
    week = arg("--week")
    if week:
        qs = [q for q in qs if str(q["week"]) == week]
    timed = "--timed" in sys.argv
    n = int(arg("--timed", "10") or 10) if timed else min(10, len(qs))
    random.shuffle(qs)
    qs = qs[:n]
    print(("⏱️  EXAM MODE: 75 s per question. Breathe. Skip with Enter.\n" if timed
           else "🌿 CALM MODE: no clock. Take your time.\n"))
    right = 0
    missed = []
    t_start = time.time()
    for i, q in enumerate(qs, 1):
        print(f"[{i}/{len(qs)}] {q['q']}")
        opts = q["options"][:]
        letters = "abcd"[:len(opts)]
        for letter, o in zip(letters, opts):
            print(f"   {letter}) {o}")
        t0 = time.time()
        reply = input("→ ").strip().lower()
        late = timed and time.time() - t0 > 75
        correct = letters[q["answer"]]
        if reply == correct and not late:
            right += 1
            print("   ✅ right")
        else:
            print(f"   ❌ {'too slow — ' if late else ''}answer: {correct}) {opts[q['answer']]}")
            missed.append(q)
        print(f"   💡 {q['why']}\n")
    mins = (time.time() - t_start) / 60
    pct = 100 * right // max(1, len(qs))
    print(f"🏁 {right}/{len(qs)} ({pct}%) in {mins:.0f} min.")
    print("   The CCNA pass mark is around 80%. Below that today? Normal. It's practice, not a verdict.")
    if missed:
        os.makedirs(os.path.join(ROOT, "notes"), exist_ok=True)
        with open(os.path.join(ROOT, "notes", "mistakes.md"), "a", encoding="utf-8", newline="\n") as f:
            f.write(f"\n## {date.today()}\n")
            for q in missed:
                f.write(f"- {q['q']} → **{q['options'][q['answer']]}** ({q['why']})\n")
        print("   Missed questions saved in notes/mistakes.md")


if __name__ == "__main__":
    main()
