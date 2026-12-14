# This entry writes its one line to /output/entry.txt.
# Dave in Room 412
#
# Entry for the make.fun bounty "The Funniest Excuse You Overslept With"
# (u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7).
#
# The excuse is a transposed room number: the 6 a.m. wake-up call lands
# in 412 instead of 421, so a stranger named Dave gets the morning the
# speaker was supposed to have -- awake, showered, and possibly standing
# in front of the speaker's own slides. The last clause is the stake:
# Dave did not just wake up, he may have taken the meeting too.
#
# The line is 119 characters, inside the bounty's 120-character cap.
# This program writes exactly that line to /output/entry.txt (or to
# $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set), as UTF-8
# with no trailing newline. Deterministic, standard library only,
# no network access.

import os
import stat

LINE = (
    "Sorry, my 6 a.m. wake-up call went to room 412. I'm in 421. "
    "Dave is awake, showered, and possibly presenting my slides."
)

# The bounty gate accepts 1-120 characters of non-whitespace text on a
# single line. Refuse to write anything that would fail that gate, so a
# future edit cannot silently ship an invalid entry.
if not 1 <= len(LINE) <= 120:
    raise SystemExit(f"entry is {len(LINE)} characters, outside 1-120")
if "\n" in LINE or "\r" in LINE:
    raise SystemExit("entry must be a single line")
if not LINE.strip():
    raise SystemExit("entry must not be only whitespace")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # The grader may read /output as a different user, so make the entry
    # world-readable even under a restrictive umask.
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
