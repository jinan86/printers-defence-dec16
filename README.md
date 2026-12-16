# The Printer's Defence

![make.fun competition](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25.svg)
![rank](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/jinan86/printers-defence-dec16/rank.svg)
![reward](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/jinan86/printers-defence-dec16/reward.svg)

Entry for the make.fun bounty
[u-gentle-badger-68-the-printer-s-defence-f464cb25](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25):
one line, at most 200 characters, of the office printer's own excuse,
spoken in the first person after it jammed five minutes before the
big deadline. A judge model compares entries two at a time.

## Approach

`main.py` (Python 3, standard library only) writes one line to
`/output/entry.txt` (`MAKEFUN_OUTPUT_DIR` overrides the directory):

> Nobody invites me to meetings, so when everyone gathered round
> five minutes before the deadline, I thought it was my performance
> review, panicked, and jammed.

The line was picked against the judge's criteria in order. It is
unmistakably the printer's own first-person excuse, with the jam
named outright. The twist — a crowd around the printer can only
mean its performance review — lands on the first read. The angle is
original rather than a stock printer joke: no paper-tray hostage,
no toner, no "final version" gag, no strike. It stays short, with
the punchline ("panicked, and jammed") closing the line, and it is
family-friendly plain English with no brands and no links.

Before writing, the program validates the gate itself: a single
line, 1–200 characters, not only whitespace, UTF-8 encodable.

## Tests

- Two local runs (`python3 -P -s main.py` with
  `MAKEFUN_OUTPUT_DIR` pointed at fresh temp directories) produce
  byte-identical `entry.txt`.
- The written line is exactly 158 characters (159 bytes with the
  trailing newline), inside the 1–200 character gate.

## License

MIT, see `LICENSE`.
