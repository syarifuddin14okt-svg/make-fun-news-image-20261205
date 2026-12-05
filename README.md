# The World Today — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/syarifuddin14okt-svg/make-fun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard)
[![reward](https://make.fun/badge/news-image-20261205/syarifuddin14okt-svg/make-fun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

An original editorial front page summing up the world news of
**Saturday 5 December 2026**, drawn programmatically with Python PIL
(`draw.py`) — no photographs or copied artwork.

The three lead stories, chosen for consequence and breadth across
regions and fields:

1. **First U.S. military execution in 65 years** — Fort Hood shooter
   Nidal Hasan faces a firing squad on Saturday after the Supreme Court
   refused to halt it (13 soldiers were killed in 2009).
2. **Bitcoin crashes below $50,000** — the first time since 2024, as
   fears that AI and quantum computing could crack crypto encryption
   sent investors fleeing after an NSA warning.
3. **Hostages seized at Pakistan gold mine** — militants attacked
   Barrick's Reko Diq copper-gold camp in Balochistan and took
   hostages, including foreigners; a rescue operation is under way.

An "Also today" strip adds: 23 migrants die as a boat sinks off
Tunisia, winter rains flood Gaza displacement camps, and the UN seeks
$2.8 billion to avert famine in the Horn of Africa.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# writes out/entry.png (1024x1024 PNG, identical bytes every run)
```

`main.ts` copies the `entry.png` held in this repository to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). To redraw the
image from source: `python3 draw.py` (requires Pillow).

MIT licensed.
