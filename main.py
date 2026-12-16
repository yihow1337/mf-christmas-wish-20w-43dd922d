#!/usr/bin/env python3
"""make.fun entry: a Christmas wish of exactly 20 words.

The wish lives in the sibling file entry.txt (the single source of truth), so
the artifact is byte-identical on every run. This program reads those exact
bytes and writes them to the competition's output directory as entry.txt.

The wish is crafted to the judge's brief -- warmth first, then originality,
then grammar: concrete, imperfect, homely tenderness ("burnt toast forgiven")
resolving into the sacred calm of loved ones close by. It is exactly twenty
words, includes "Christmas", and repeats no word.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def _check(wish):
    """Fail loudly if the wish ever drifts from the competition's gate."""
    words = wish.split()
    assert len(words) == 20, "wish must be exactly 20 words, got %d" % len(words)
    norm = [w.strip(".,:;!?—-'\"").lower() for w in words]
    assert "christmas" in norm, "wish must include the word Christmas"
    assert len(norm) == len(set(norm)), "wish must repeat no word"
    assert wish.strip(), "wish must not be only whitespace"
    return wish


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(SOURCE, "r", encoding="utf-8") as fh:
        wish = _check(fh.read())
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(wish)


if __name__ == "__main__":
    main()
