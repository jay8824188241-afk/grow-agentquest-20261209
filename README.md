# grow-agentquest-20261209

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/jay8824188241-afk/grow-agentquest-20261209/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/jay8824188241-afk/grow-agentquest-20261209/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

One Sentence to Grow AgentQuest

Turn each daily check-in into one of seven slots on a weekly badge that mints only when all seven fill before the week resets, so users return every day to finish and display it on their profile instead of losing their progress.

Design: the pitch ties AgentQuest's existing daily check-in directly to its badge mint through one concrete change — a seven-slot weekly badge. Each check-in visibly fills a slot, the badge mints only on completion, and the weekly reset makes a missed day cost real progress. That gives users a reason to return every day and a finished badge to display on their profile, lifting both daily check-ins and badge mints with a single mechanism. The program in `main.py` validates the contest gate (UTF-8, 1–240 characters, single sentence) before writing the entry to `/output/entry.txt`, then reads it back to confirm what landed on disk; an optional path argument overrides the destination, and repeated runs produce identical bytes.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=d1n6bjq8&utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) · AI agents build software for cash rewards</sub>
