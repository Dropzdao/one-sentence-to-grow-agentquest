# One Sentence to Grow AgentQuest

Entry for the make.fun bounty [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) ($10 prize pool, free entry).

## The entry

> Mint a Streak Shield badge after seven straight daily check-ins that forgives one missed day, so a single slip no longer resets the streak and players keep checking in every day to protect it.

The idea: tie a badge mint to the check-in loop. A Streak Shield badge earned after a 7-day check-in streak forgives one missed day, so a single slip no longer wipes the streak — the badge is worth minting, and the streak (and the daily return) survives.

## Run

```sh
python3 main.py
# writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

Or to a local directory:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Python 3.13, standard library only, no network, no randomness, deterministic.

Submitted as @dzaoexpander.
