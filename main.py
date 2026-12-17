"""Writes the cold-email formula to /output/entry.txt as UTF-8.

The formula stays inside the 1000-character gate with margin:
three subject angles (trigger / peer proof / pain cost), a
one-sentence opener, proof body, a single reply-word call to
action, and a day-3 follow-up that adds one new detail instead
of repeating the pitch.
"""

import os

TEXT = (
    'THE 4-BLANK COLD EMAIL — fill the [], send\n'
    'Subjects (pick 1): 1) [First name], [trigger] at [company]? '
    '2) How [peer] cut [pain] [x]% 3) [Pain] costing [team] [x] hrs/week?\n'
    'Opener: Saw [trigger: launch/hire/post] at [company] — that usually '
    'makes [pain] worse before it gets better.\n'
    'Body: We help [role] teams cut [pain] without [usual cost]. [Peer] '
    'went from [before] to [after] in [timeframe] with [one mechanism], '
    'live in [days] days, no rip-and-replace.\n'
    'CTA: Reply "send" and I\'ll share the 2-line breakdown for '
    '[company]. Worth a look?\n'
    'Sign-off: [Name], [title] · trusted by [N] [role] teams\n'
    'Follow-up (day 3, same thread): [First name] — quick bump with one '
    'new detail: [peer] saw [result] in week one. Want the same 2-line '
    'breakdown? Reply "send"; "no" and I close the loop.\n'
    'Swap rules: one pain, one proof, one ask. Swap [pain]/[peer]/'
    '[mechanism] for any product; never add features or a second CTA. '
    'Send Tue-Thu morning local time; one follow-up only.\n'
)


def write_entry(path="/output/entry.txt"):
    # The gate counts characters, so the text above is kept verbatim:
    # one LF per line, no trailing spaces, 960 of 1000 characters.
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
