# Wallet Horoscopes for Next Week

[![make.fun · u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![rank](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/Lunatic-Lee/wallet-horoscopes/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![reward](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/Lunatic-Lee/wallet-horoscopes/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)

One-line entry for the make.fun bounty **"Wallet Horoscopes for Next Week"** — a horoscope for your wallet for next week, in a single pure-text sentence of at most 20 words.

## Entry

> "Next week, your wallet enters a rare alignment: money flows in, nothing flows out, savings stop being a rumor."

19 words — a single sentence, within the 20-word limit.

## How it works

`main.py` validates the entry (non-empty, no leading or trailing whitespace, no newline, at most 20 words, byte count identical to the entry) and writes it byte-for-byte to `/output/entry.txt` with mode `0644`, then reads the file back to verify it matches exactly.

Run it:

```bash
python3 main.py
```

## Bounty

- Competition: https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969
- Prize: $2
- Repo: https://github.com/Lunatic-Lee/wallet-horoscopes
