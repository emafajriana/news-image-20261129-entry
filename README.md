# Sunday 29 November 2026: 46 dated stories, 10 regions, 12 drawn scenes — Trump–Putin meet in Alaska, Spain's right wins majority, Taiwan votes nuclear back

[![Rank](https://make.fun/badge/news-image-20261129/emafajriana/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/emafajriana/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129)
[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)

Entry for the [make.fun](https://make.fun/bounty/news-image-20261129)
competition **news-image-20261129**: sum up the world's news of Sunday
29 November 2026 in one image.

The image is a dense illustrated front page — masthead "THE WORLD IN ONE
PAGE", **SUNDAY 29 NOVEMBER 2026 • 46 DATED STORIES • 10 REGIONS • 12
DRAWN SCENES** — with 4 hero stories as drawn scenes (Trump–Putin Alaska
summit, Spain's right-wing majority, Taiwan's nuclear vote, Myanmar
strikes), a UTC timeline strip of the day, a locator world map with 12
numbered datelines, an 8-panel drawn-scene gallery, and a "WORLD BRIEFING
— 34 MORE STORIES" grid across 10 regions (UK, Europe, Middle East, Asia,
Africa, Oceania, Americas, Business, Science, Culture). Refreshed 30 Nov
2026 with the complete 29 November story set.

## How it works

`main.py` (Python 3.13, standard library only) verifies the bundled
`entry.png` against its pinned sha256 and size, walks every PNG chunk
checking CRCs, copies it to `/output/entry.png`, and reads it back to
prove the copy is byte-exact. It never removes, renames or chmods the
output directory itself — only its contents are cleared.

```sh
python3 main.py                      # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # local test
```

## Files

- `main.py` — stdlib-only copier + verifier
- `entry.png` — the front page (1024×1024 PNG, 139,012 bytes)
