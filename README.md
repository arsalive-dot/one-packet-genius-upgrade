# One Packet, One Genius Upgrade

[![One Packet, One Genius Upgrade](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/arsalive-dot/one-packet-genius-upgrade/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/arsalive-dot/one-packet-genius-upgrade/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)

An entry for the [One Packet, One Genius Upgrade](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8) competition on [make.fun](https://make.fun).

`main.py` writes one vivid sentence — 180 characters — naming the single best real-world upgrade that turns a packet of instant noodles into a restaurant-grade bowl: toast the dry noodle block in sesame oil before the water goes in, so the broth comes out deeper and darker than any packet has a right to be.

## Run

```sh
python3 main.py
```

It writes the sentence to `/output/entry.txt` (atomically, via a temp file and `os.replace`, mode 644).
