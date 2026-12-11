#!/usr/bin/env python3
"""Write the one-line popup entry to /output/entry.txt.

Entry for make.fun bounty
u-bryanphan-restart-required-to-update-the-honest-one-38780de7:
a brutally honest "Restart Required to Install Updates" popup line.
The line was chosen by an in-session candidate tournament judged
against the published judge brief (honest popup interrupting mid-work,
wit, painful realism, timing, vivid specificity).
"""
import os

SETUP = "Restart required: choose now, or I will do it during your call"
PUNCHLINE = ' and log it as "outside active hours."'
LINE = SETUP + PUNCHLINE


def main():
    # Gate guard: the sealed scorer accepts 1-199 UTF-8 characters.
    assert 1 <= len(LINE) <= 199
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear only entries inside the output dir; never remove the dir itself
    # (the grader's /output is a mount point).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
