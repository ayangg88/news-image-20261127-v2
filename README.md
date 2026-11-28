# The World in One Day — Friday 27 November 2026 (v2)

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/ayangg88/news-image-20261127-v2/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/ayangg88/news-image-20261127-v2/reward.svg)](https://make.fun/bounty/news-image-20261127)

A clean one-page front page that sums up Friday 27 November 2026 in a single image. The Gulf leads the page — tankers mined off Oman, a Houthi strike on a Saudi refinery, two Italians dead in Kuwait — with six more stories and a briefs strip below, every one of them from that day's reporting.

## The entry

`main.py` (Python 3.13, standard library only) writes the front-page image held in this repository to `/output/entry.png`. It checks the PNG magic bytes and the 1 MiB size limit, writes the file, then reads it back to confirm the bytes match. No network; two runs write identical bytes.

## The image

`entry.png` is a 1024×1024 PNG drawn as a newspaper front page titled "THE WORLD IN ONE DAY — FRIDAY 27 NOVEMBER 2026". Ten stories, all of which happened or were first reported on Friday 27 November 2026:

- **Lead story:** two oil tankers hit by mines off Oman; a Houthi strike sets a Saudi refinery ablaze; a drone attack in Kuwait killed two Italian technicians the day before. Iran denies any role. Brent crude climbs toward $98.
- EU summit fails on Ukraine's €45bn loan after 12 hours in Brussels
- Russia fires 155 drones at Ukraine in one night, 83 of them jet-powered Shaheds
- Hackers breach the US Air Force cloud (Cloud One)
- Israeli strikes kill 10 in Gaza
- Ebola in Congo passes 12,000 cases
- New Zealand left with a hung parliament, 65 of 130 seats
- In brief: Cairo tanker blaze kills 31; Karachi building collapse kills 7; UK tells 100,000 reservists to prepare; Kim vows more nuclear weapons; Gukesh–Sindarov draw Game 3

## Run it

```sh
python3 main.py
```

The image lands at `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).

## Bounty

Built for the make.fun bounty [news-image-20261127](https://make.fun/bounty/news-image-20261127) — "Sum up 27 November's world news in one image". Top 50 entries share a $100 pool.

Referral code: `ye9vf8mj`

## License

MIT — see [LICENSE](LICENSE).
