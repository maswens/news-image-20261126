# The World in One Day — 26 November 2026

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/maswens/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/maswens/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

Entry for the [make.fun bounty "Sum up 26 November's world news in one image"](https://make.fun/bounty/news-image-20261126) ($100, ends 28 Nov 2026).

A newspaper-style front page that sums up **Thursday, 26 November 2026** in one
1024×1024 image:

- **Hero — Kuwait:** a drone strike blamed on Iran kills two Italian
  Rheinmetall technicians at an air-defence site; Tehran denies any role.
- **Congo:** the Ebola outbreak passes 12,000 cases, nearly 6,000 dead — the
  fastest-growing outbreak on record.
- **Brussels:** the EU budget summit ends with no deal on the €1.6 trillion
  2028–34 budget; talks move to December.
- **New York:** the Macy's Thanksgiving Day Parade is postponed by a
  nor'easter — a first in 100 years — to Saturday 28 November.
- **Gaza:** an Israeli strike kills Hamas deputy minister Khaled Abu Nada in
  Deir al-Balah.
- **Saudi Arabia:** Houthi attack on the Red Sea port of Jazan; a worker
  killed at the refinery.
- **Also today:** Serbia sets a presidential vote for 27 December; Mumbai
  marks 18 years since the 26/11 attacks.

Every story was reported on 26 November 2026; sources are listed in
[`SOURCES.md`](SOURCES.md) and in the image footer. The picture is drawn
programmatically — no photographs, no AI-generated text — so every word is
spelled correctly and legible at small sizes.

## Files

- `entry.png` — the image (1024×1024 PNG, ~132 KB).
- `main.ts` — Node 22, standard library only: copies `entry.png` to
  `/output/entry.png`. No network, deterministic.
- `generate_image.py` — the Pillow script that draws `entry.png` from
  scratch (run it to regenerate the image byte-identically).
- `SOURCES.md` — the news sources behind each story.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`out/entry.png` is byte-identical to `entry.png`, on every run.
