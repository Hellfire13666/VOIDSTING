#!/usr/bin/env python3
"""Offline Evidence Guard classroom companion."""
import argparse
from pathlib import Path
import re

def main():
    p = argparse.ArgumentParser(description="VOIDSTING Evidence Guard: fictional evidence lessons")
    p.add_argument("--lesson", type=int, choices=range(1,21), metavar="1-20")
    p.add_argument("--list", action="store_true")
    p.add_argument("--version", action="version", version="Evidence Guard Guest 1.0")
    args = p.parse_args()
    raw = (Path(__file__).resolve().parent.parent / "GUEST-EDUCATION.md").read_text(encoding="utf-8")
    lessons = {}
    for m in re.finditer(r"^### (\d{2}) // (.+)\n\n\*\*Practice:\*\* (.+)\n\n\*\*Expected interpretation:\*\* (.+)$", raw, re.M):
        lessons[int(m[1])] = (m[2], m[3], m[4])
    if len(lessons) != 20:
        p.error("The companion guide must contain 20 lessons.")
    def show(n):
        title, question, answer = lessons[n]
        print(f"\n{n:02d} // {title}\nPractice: {question}\nExpected interpretation: {answer}\n")
    print("VOIDSTING // EVIDENCE GUARD | OFFLINE GUEST")
    if args.lesson:
        show(args.lesson)
        return
    for n, (title, _, _) in lessons.items():
        print(f"{n:02d} // {title}")
    if args.list:
        return
    while True:
        try:
            choice = input("Lesson 1-20 (0 to quit): ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if choice == "0":
            break
        if choice.isdigit() and int(choice) in lessons:
            show(int(choice))
        else:
            print("Choose 1-20 or 0.")
if __name__ == "__main__":
    main()
