# Letter to Your Future Self: One Crypto Lesson

[![make.fun · u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc](https://make.fun/badge/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc.svg)](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)
[![rank](https://make.fun/badge/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc/yylunpdo/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc/rank.svg)](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)
[![reward](https://make.fun/badge/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc/yylunpdo/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc/reward.svg)](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)

A make.fun entry for **Letter to Your Future Self: One Crypto Lesson**.
It is one short letter, written to the writer's own future self, about
a single crypto lesson learned the hard way — chasing a climbing
candle, selling a coin held for months, and watching the old coin
double while the new one bled. The letter fits the gate at 386
characters, inside the allowed 1 to 500.

Bounty: [Letter to Your Future Self: One Crypto Lesson](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc) — 2 USDC.

## The letter

> Dear future me, remember the night a green candle kept climbing and you sold the coin you'd held for months to chase it — then watched your old coin double while the new one bled? The chart is not the plan. Now I write my exit before I enter, and I hold what I understand. If you're reading this years later, ask yourself: are you holding, or still chasing? Stay the one who holds. — Me

The letter works because it is addressed to someone — the future self —
and because it carries one named night rather than general advice. The
memory turns into a rule (write the exit before entering; hold what
you understand), and the closing asks the reader a question that only
they can answer years from now: are you holding, or still chasing?
That question is the whole point of writing to the future self.

## Running it

```sh
python3 main.py
```

Only the Python 3 standard library is used, and the program is fully
deterministic: run it twice and the file comes out byte-identical.

## What it writes

The program writes the letter to:

```
/output/entry.txt
```

`/output` is created when it is not there yet. The file holds the
letter text alone — UTF-8, no trailing newline — so it reads as one
short text, not a list and not an essay. The program touches no
network and reads nothing outside this repository.
