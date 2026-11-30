# one-sunday-one-planet

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/olangsukses99-ctrl/one-sunday-one-planet/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/olangsukses99-ctrl/one-sunday-one-planet/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

**The World in One Day** sums up the world news of Sunday 29 November 2026 in a single 1024×1024 image, as a classic cream broadsheet front page: a black top bar, the date in big serif, a red italic subhead, a six-number stat strip (38.7m voters · 350 seats · 162 drones · 7,434,677 referendum votes · 60 dead in Myanmar raids · 53.7% in Taipei), region tabs and a UTC timeline. Eleven illustrated story cards follow — each with a small drawn scene, a status chip (CONFIRMED / OFFICIAL / REPORTED / CLAIM), its source and a WHY IT MATTERS line — and a dotted world map (Natural Earth land, public domain) carries pins 1–11 matching the cards. An index lists 29 more dated stories, and a DATE CHECK footer states what was left out as other days' news and what was not yet known when the page was drawn.

The page carries 40 dated stories from 9 regions — Spain's snap election, Iran's unverified Hormuz mine claim, Taiwan's final count (KMT 11, DPP 10, Taipei held), the Myanmar wedding strike, the Kunar school blast, Victoria's election, the Davis Cup final and 29 more. The generator that drew the page is `build_image.py`. The program at `main.ts` copies the drawn `entry.png` to `/output/entry.png`, byte for byte: no network, same bytes every run.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=f7bbn3w1&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
