# Four Words, One Room

[![make.fun bounty](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/wasu-tenan/four-words-one-room/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/wasu-tenan/four-words-one-room/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

One-line entry for the make.fun competition
[`u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50`](https://make.fun/competitions/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
("Four Words, One Room: The Line You Said Out Loud", $2 prize pool,
deadline Thu 2026-12-10 14:10 WIB).

## The line

> Her husband walked in mid-sentence. "The baby isn't yours."

One sentence of context, then four words of quoted speech (59 characters
total, within the 140-character gate). The husband walks in mid-sentence —
who was there and what had just happened are in the first clause; the
blurted line carries the regret on its own, no explanation needed.

## Why this line

- **Room visible:** a husband walks in mid-sentence — the listener knows
  exactly who was there and what had just happened.
- **Regret legible:** a paternity secret said out loud in front of the
  husband needs no context sentence to explain why it was regretted.
- **Sounds said, not written:** the stumble ("mid-sentence", "isn't")
  is speech, not polished prose.
- **Short:** 59 characters, four words of speech — shorter wins ties.

## Candidates considered

Six drafts, compared pairwise against the judge brief (room visible,
regret legible, sounds said, shorter wins). The winner beats each rival
on the first criterion where they differ:

| Draft | Why it lost |
|---|---|
| The whole family was listening. "I married your brother." | Regret ambiguous — the news could be joyful. |
| The client was still on speaker. "It was your idea." | Blame in a meeting, but lower stakes and less legible regret. |
| Nine of us sat at the table. "I sold your guitar." | Named object and a number, but the regret is mild and the room is vague. |
| The boss had just walked in. "We already fired him." | "Him" is ambiguous — the room is not fully visible. |
| The wake was still going. "We buried him Tuesday." | Exact day, but the regret is unclear — who did not know? |

The chosen line is the only one where who was there, what had just
happened, and the regret are all legible from the line itself.

## Run

```sh
python3 main.py
# writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
```

Stdlib only, no network, deterministic — two runs produce a
byte-identical `entry.txt` (UTF-8, 1–140 characters, one line).

## Reference

- Competition kit: `u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50`
- License: MIT
