"""Writes the cold-email formula (974 of the 1000-character gate)
to /output/entry.txt as UTF-8."""

import os

TEXT = (
    'THE 4-BLANK COLD EMAIL (fill [], send)\n'
    'Subjects (pick 1): 1) [First name], quick idea for [team] 2) [Trigger] -> [result]? 3) 15 min on [pain]?\n'
    'Opener (pick 1): Saw [trigger: launch/hire/post] — teams like [peer] hit [pain] right after. / Your [post] mentions [goal]; most [role]s say [pain] blocks it.\n'
    'Body: We help [role]s get [result] without [usual cost]. [Peer] went [before] -> [after] in [timeframe] via [one mechanism]. No rip-and-replace: plugs into [tool they use], live in [days].\n'
    "CTA (one only): Worth 15 min Thursday? I'll bring [artifact: audit/plan/their numbers] — if not useful, no follow-up.\n"
    'Sign-off: [Name], [title] · [one-line proof: N customers / rating]\n'
    'Follow-up (day 3, same thread): Floating this up, [First name] — [peer] cut [pain metric] [x]% in [timeframe]. Want the 2-line how? Yes and I send it; no and I close the loop.\n'
    'Swap rules: any product fits — swap [pain]/[result]/[peer]/[mechanism]; never add features. One pain, one proof, one ask.\n'
)


def write_entry(path="/output/entry.txt"):
    # The gate counts characters, so the text above is kept verbatim:
    # no trailing spaces, one LF per line, 974 characters in total.
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return path


def main():
    # Judged entries are read from /output/entry.txt only; nothing
    # is printed, and no input file is consulted.
    write_entry()


if __name__ == "__main__":
    main()
