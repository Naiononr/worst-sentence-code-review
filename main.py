#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes one fixed line (the single worst sentence someone could hear in a
code review) to /output/entry.txt.
Standard library only, deterministic, no network, no randomness.
"""
import os
import tempfile

# The line, as one self-contained sentence. Why it beats the draft
# against the judge brief: the draft ("I approved your PR, but only
# because I stopped reading at line 200") is a reviewer's confession —
# funny, but the laugh is about the reviewer, not the author's code, and
# the worst of it is implied. The final line turns the knife on the
# author's own words: their PR description claims "minor cleanup" while
# the diff touches 47 files, so the reviewer has caught them lying in
# the description itself. It names two concrete artifacts (the PR
# description and the diff), the contrast "minor cleanup" vs "47 files"
# is a clean one-beat punch that lands on the last word, it sounds
# exactly like something said across a desk in one breath, and the
# angle is fresh — no compile error, no works-on-my-machine, no
# somebody-else's-tests. Considered and rejected: "The test is called
# test_it_works and it doesn't" (too close to stock test humour);
# "Your variable is named final_final_v2 and I need you to know that I
# saw it" (performative, the punch is about being seen, not the code);
# a "temp holds the production password" line (specific but constructed,
# two beats where one would do).
LINE = "Your PR description says 'minor cleanup' and the diff touches 47 files."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Gate self-check (mirrors the sealed scorer): 1-280 chars, not blank.
    assert 1 <= len(LINE) <= 280 and LINE.strip(), "entry violates the gate"
    data = LINE.encode("utf-8")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise

if __name__ == "__main__":
    main()
