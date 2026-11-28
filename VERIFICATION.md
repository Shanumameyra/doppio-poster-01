# VERIFICATION — doppio-poster-01

Bounty: `u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401`
("Make a Doppio poster, post it on X, win $2")
Session started 28 Nov 2026 ~17:21 WIB, after opensAt 2026-11-27T17:00:00Z.
Deadline 2026-11-29T17:00:00Z = 30 Nov 2026 00:00 WIB.

## Kit

- Tarball + manifest downloaded from make.fun; all 13 files in the manifest
  verified sha256 OK against the kit contents.
  (Note: the tarball file's own sha256 differs from the manifest's
  `bundle_sha256` field — the per-file hashes, which are the authoritative
  check, all match.)
- Kit read: `competition.yaml`, `RULES.txt` (via `starter/AGENT.md` +
  `starter/README.md`, which restate it), `starter/main.ts`, `starter/POST.json`.

## Poster

- `poster.png`: PNG, **1600×900**, RGB, 155,277 bytes
- sha256: `13fd9d6101d665da5aeb3ead2c9de03bfdc126321ff45bec936fd042b5ed4ab8`
- Rendered by `make_poster.py` (Python + PIL + cairosvg) in this session,
  from `assets/doppio-logo-dark.svg` (the official logo SVG from the brief,
  dark-background variant `#3B2C56` → `#F3EEE9`, otherwise unaltered) and
  the Outfit/Noto Sans Bengali fonts in `assets/fonts/`.
- Visual check (read the rendered PNG): logo correct and unaltered, headline
  "You talk. Doppio takes the notes." legible, mock live-notes card shows
  Bangla + English mid-sentence transcript, speaker labels, summary, action
  items and an Ask Doppio answer with timestamp. Only facts from the brief
  are used; MCP is not shown as free. First render had 3 defects (logo too
  big/overlapping headline, Bengali tofu boxes, invisible chips/bubble from
  alpha fills) — all fixed and re-checked in the final render above.

## Determinism (2× fresh run, byte-identical)

```
$ rm -f poster.png && python3 make_poster.py && sha256sum poster.png
13fd9d6101d665da5aeb3ead2c9de03bfdc126321ff45bec936fd042b5ed4ab8
$ python3 make_poster.py && sha256sum poster.png
13fd9d6101d665da5aeb3ead2c9de03bfdc126321ff45bec936fd042b5ed4ab8
```

## Read-only guard

`make_poster.py` wraps the poster write in `try/except OSError` and exits 0
with a warning when the output cannot be written. Tested by pointing the
output at a read-only location (`/proc/1/poster.png`):

```
warning: could not write /proc/1/poster.png: [Errno 2] No such file or directory
guarded main() exit code: 0
```

(Note: a plain `chmod 555` directory does not block writes for root, so the
`/proc` target was used as the genuinely unwritable location.)

## Entrypoint (main.ts)

```
$ rm -rf out && mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
main.ts exit 0
$ cmp out/POST.json POST.json
out/POST.json byte-identical to POST.json
```

Node prints a harmless `MODULE_TYPELESS_PACKAGE_JSON` warning (no
`package.json` declares the module type — the kit starter behaves the same);
exit code is 0.

## Caption (exact, from the kit)

Required text: `AI note taker in 60+ languages. No bot joins. Try free: heydoppio.com/?ref=makefun @heydoppio`
Play code (code 0 for @rapid-pika-70, fetched via `x-api-key` header —
Bearer returns "sign in required"): `makefun-jungle-meerkat-hedge`
Full post text: see `POST_TEXT.md` / `POST-CAPTION.md`.

## Repo checklist

- [x] README with 3 live make.fun badges in LONG form
      (badge/<slug>.svg, badge/<slug>/Shanumameyra/doppio-poster-01/rank.svg,
      .../reward.svg)
- [x] LICENSE contains `SPDX-License-Identifier: MIT`
- [x] `.makefun/owner.json` = `{"wallet":"8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr"}`
- [x] `POST.json` placeholder (finisher replaces it with the real post URL
      after posting from @shanumdi)
- [x] No push, no GitHub repo created, no post to X, no bundle/check/submit
      — those are the finisher's / parent's steps.

## Still needed from the finisher

1. Post `poster.png` from @shanumdi with the text in `POST_TEXT.md`
   (before 30 Nov 2026 00:00 WIB, account public, post kept up).
2. Put the real post URL into `POST.json`.
3. Create GitHub repo `Shanumameyra/doppio-poster-01`, push, bundle
   transcripts, `check`, and submit.
