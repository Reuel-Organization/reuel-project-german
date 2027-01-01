#!/usr/bin/env python3
"""Checks that no Hebrew, Aramaic or Greek word was left out of the translation.

    python3 check.py            all 66 books
    python3 check.py GEN JHN    only these

Compares aligned/ (the translation, in which every word names the original word behind it) with original/ (the original words,
numbered). Needs nothing but Python 3.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
wanted, verses, words, silent, faults = {a.upper() for a in sys.argv[1:]}, 0, 0, 0, []

for path in sorted((HERE / "original").glob("*.txt")):
    book = path.stem.split("-")[1]
    if wanted and book not in wanted:
        continue
    ours = dict(line.split(" ", 1) for line in (HERE / "aligned" / path.name).read_text(encoding="utf-8").splitlines() if line)
    there = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        place, rest = re.match(r"(\d+:\d+)(?: \(=\d+:\d+\))? (.*)", line).groups()
        there.add(place)
        original = {int(n): word for n, word in re.findall(r"(\d+)\.(\S+)", rest)}
        text = re.sub(r"\[\[.*?\]\]", "", ours.get(place, ""))                # notes do not count
        unsaid = {int(n) for found in re.findall(r"~(\d+(?:\+\d+)*)", text) for n in found.split("+")}
        named = {int(n) for n in re.findall(r"\d+", re.sub(r"~\d+(?:\+\d+)*", "", text))}
        if missing := sorted(set(original) - named - unsaid):
            faults.append(f"{book} {place}: no place for " + ", ".join(f"{n} {original[n]}" for n in missing))
        if extra := sorted((named | unsaid) - set(original)):
            faults.append(f"{book} {place}: there is no word {extra}")
        verses, words, silent = verses + 1, words + len(original), silent + len(unsaid)
    faults += [f"{book} {place}: not in the original" for place in ours if place not in there]

print(f"{verses} verses and psalm titles, {words} original words: {words - silent} are in the text, {silent} are marked as not expressed, {len(faults)} problems")
print("\n".join(faults[:50]))
sys.exit(bool(faults) or not verses)
