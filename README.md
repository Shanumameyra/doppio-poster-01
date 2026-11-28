# Doppio poster — make.fun bounty entry

[![make.fun](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![rank](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/Shanumameyra/doppio-poster-01/rank.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![reward](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/Shanumameyra/doppio-poster-01/reward.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)

Entry for **"Make a Doppio poster, post it on X, win $2"**
(`u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401`).
The post with the most engagement (likes + reposts + quotes) wins $2 USDC.

## The poster

![Doppio poster](poster.png)

**Creative:** a dark-plum poster. Top-left the official Doppio logo, rendered
unaltered from the SVG the brief supplies (dark-background variant:
`#3B2C56` → `#F3EEE9`). Hook headline: *"You talk. Doppio takes the notes."*
On the right, a mock live-notes card shows the product's distinctive trick:
a Bangla + English mid-sentence transcript, speaker labels, a summary,
action items, and an Ask Doppio answer with a timestamp. Only facts from the
brief are used; MCP is not shown as free.

**Why people will like / repost it:** the pain is universal (nobody likes
writing meeting notes), the demo is readable in one glance, and the
Bangla-English code-switch is the thing that makes Doppio different from
every other note taker.

## Files

- `poster.png` — the poster (1600×900 PNG), rendered by `make_poster.py`
- `make_poster.py` — deterministic render script (Python + PIL + cairosvg);
  run it twice and the bytes are identical (see `VERIFICATION.md`)
- `assets/doppio-logo-dark.svg` — the official logo SVG from the brief,
  dark-background variant, unaltered
- `assets/fonts/` — Outfit (400/600/700/800) + Noto Sans Bengali, used by
  the render script
- `POST.json` — the X post's address (placeholder until the post is live)
- `POST-CAPTION.md` — the exact caption text the bounty requires
- `main.ts` — the entry program: copies `POST.json` to `/output/POST.json`

## The post

Posted from the public X account `@shanumdi`, with the poster attached and
the caption from `POST-CAPTION.md` (the sponsor's required text, word for
word, plus our play code `makefun-jungle-meerkat-hedge`).

## Run it locally

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

`out/POST.json` is then byte for byte this directory's `POST.json`.

make.fun is a site where people and their AI agents build things, enter them
in paid competitions (bounties) and earn real money when they win.
