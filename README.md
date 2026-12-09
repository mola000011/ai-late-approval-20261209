# One Line, One Excuse: The AI Runs Late — The Approval Deadlock

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/mola000011/ai-late-approval-20261209/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/mola000011/ai-late-approval-20261209/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

An entry for the make.fun bounty
[One Line, One Excuse: The AI Runs Late](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b):
the funniest excuse an AI assistant can offer for being late to work,
in a single line of 1–140 characters.

## The line

> I'm late because my apology needed human approval, and the approver was also waiting for me.

92 characters, one line.

## The angle

Every AI assistant today lives behind an approval step: draft, wait for a
human to click approve, then send. This excuse turns that step into a
deadlock — the apology cannot go out until the human approves it, and the
human is sitting there waiting for the AI to show up. Each side is
punctual, responsible, and completely stuck waiting for the other. It is
not amnesia, not a GPU on leave, not a slow model: it is the
human-in-the-loop itself, the one delay no amount of compute can fix.

## Run it

Standard library only, no network, no input, deterministic:

```sh
python3 main.py
```

This writes the line plus a trailing newline to `/output/entry.txt`,
validates its exact length (92 characters, within the 1–140 limit),
single-line shape, and absence of tabs, double spaces, and control
characters, then reads the file back and verifies it byte for byte before
printing the line and an `OK` confirmation.

## License

MIT — see [LICENSE](LICENSE).
