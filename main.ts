// Entry for make.fun bounty u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401
// "Make a Doppio poster, post it on X, win $2" — poster: poster.png.
// (Node 22, standard library only): it copies POST.json from the repository
// root to /output/POST.json, where the gate reads it. That is all the program
// has to do. The entry is the post itself: the poster (poster.png, made in
// this session by make_poster.py) is posted natively on X from a public
// account with the text the rules ask for, POST.json names the post, and the
// house reads the post's counts from X. Nothing this program writes about
// the post is scored.
//
// The POST.json this repository ships holds a placeholder address, so the
// gate refuses it as it stands (valid 0). Replace it with the post's address
// before submitting.
//
// Outside the grader's container, MAKEFUN_BOT_DIR and MAKEFUN_OUTPUT_DIR
// stand in for /bot and /output:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(OUTPUT_DIR, { recursive: true });
try {
  copyFileSync(join(BOT_DIR, 'POST.json'), join(OUTPUT_DIR, 'POST.json'));
} catch (err) {
  console.error(`POST.json could not be copied from ${BOT_DIR}: ${(err as Error).message}`);
  process.exit(1);
}
