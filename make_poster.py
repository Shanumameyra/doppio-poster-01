#!/usr/bin/env python3
"""Render the Doppio poster for make.fun bounty
u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.

Deterministic: fixed inputs, no timestamps, no randomness. Running this
script twice produces byte-identical poster.png (verified in
VERIFICATION.md).

Creative: a dark-plum poster. Top-left the official Doppio logo, rendered
UNALTERED from the SVG the brief supplies (dark-background variant:
#3B2C56 -> #F3EEE9), via cairosvg with Outfit 700. Hook headline
"You talk. Doppio takes the notes." plus a mock live-notes card that shows
the product's distinctive trick: a Bangla + English mid-sentence
transcript, speaker labels, summary, action items and an Ask Doppio
answer with a timestamp. Only facts from the brief are used; MCP is not
shown as free.

Fonts: Outfit static TTFs in assets/fonts/ (instanced from the variable
font). The logo render needs Outfit 700 visible to fontconfig; the script
registers assets/fonts with fontconfig if needed (writes to
~/.local/share/fonts, the user's own font dir).
"""

import os
import shutil
import subprocess
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
FONTS = os.path.join(ASSETS, "fonts")
OUT = os.path.join(HERE, "poster.png")

W, H = 1600, 900

CREAM = (243, 238, 233)
ORANGE = (240, 102, 74)
CORAL = (244, 164, 126)
PLUM_TOP = (37, 26, 64)
PLUM_BOT = (16, 10, 32)
LAVENDER = (201, 191, 224)
MUTED = (142, 132, 172)
DARK = (36, 26, 62)
CARD = (243, 238, 233)
CARD_MUTED = (110, 100, 140)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def ensure_logo_font():
    """Make Outfit Bold discoverable by fontconfig for the cairosvg render."""
    target_dir = os.path.expanduser("~/.local/share/fonts")
    target = os.path.join(target_dir, "Outfit-Bold.ttf")
    try:
        if not os.path.exists(target):
            os.makedirs(target_dir, exist_ok=True)
            shutil.copy(os.path.join(FONTS, "Outfit-Bold.ttf"), target)
            subprocess.run(["fc-cache", "-f"], capture_output=True, timeout=60)
    except OSError:
        pass  # font may already be registered; cairosvg will fall back


def render_logo():
    """Render the official logo SVG (dark variant) to a PIL image.

    The SVG is used exactly as the brief gives it, only with the
    dark-background colour swap the brief itself prescribes.
    """
    import cairosvg

    ensure_logo_font()
    png_path = os.path.join(ASSETS, "doppio-logo-dark.png")
    cairosvg.svg2png(
        url=os.path.join(ASSETS, "doppio-logo-dark.svg"),
        write_to=png_path,
        output_width=990,
        output_height=300,
    )
    return Image.open(png_path).convert("RGBA")


def rounded_rect(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_text_wrapped(draw, xy, text, fnt, fill, max_width, line_spacing=8):
    """Draw text wrapped to max_width; returns the y just below the last line."""
    x, y = xy
    lines = []
    for para in text.split("\n"):
        lines.extend(textwrap.wrap(para, width=10**6) or [""])
    # wrap by pixel width
    wrapped = []
    for line in lines:
        words = line.split(" ")
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= max_width or not cur:
                cur = trial
            else:
                wrapped.append(cur)
                cur = w
        if cur:
            wrapped.append(cur)
    for line in wrapped:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + line_spacing
    return y


def build():
    # --- background: vertical gradient + soft glows -----------------------
    img = Image.new("RGB", (W, H))
    grad = Image.new("RGB", (1, H))
    gd = ImageDraw.Draw(grad)
    for y in range(H):
        t = y / (H - 1)
        gd.point((0, y), tuple(int(PLUM_TOP[i] + (PLUM_BOT[i] - PLUM_TOP[i]) * t) for i in range(3)))
    img = grad.resize((W, H))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    # warm orange glow, top right
    for r, a in [(520, 26), (420, 34), (300, 44), (180, 55)]:
        gd.ellipse([W - 260 - r, -140 - r, W - 260 + r, -140 + r], fill=ORANGE + (a,))
    # cool violet glow, bottom left
    for r, a in [(460, 22), (360, 30), (240, 40)]:
        gd.ellipse([-220 - r, H - 120 - r, -220 + r, H - 120 + r], fill=(120, 90, 220, a))
    img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
    d = ImageDraw.Draw(img)

    # thin decorative ring, top right
    d.ellipse([W - 150, -110, W + 130, 170], outline=(244, 164, 126), width=2)
    d.ellipse([W - 110, -70, W + 90, 130], outline=(244, 164, 126), width=2)

    # --- logo -------------------------------------------------------------
    logo = render_logo().resize((495, 150), Image.LANCZOS)
    img.paste(logo, (72, 54), logo)

    # --- top-right pill ----------------------------------------------------
    pill = "FREE 2 HRS / MONTH — NO CARD"
    pf = font("Outfit-SemiBold.ttf", 27)
    pw = int(d.textlength(pill, font=pf)) + 48
    px0, py0 = W - 72 - pw, 78
    rounded_rect(d, [px0, py0, px0 + pw, py0 + 56], 28, outline=ORANGE, width=2)
    d.text((px0 + 24, py0 + 12), pill, font=pf, fill=CORAL)

    # --- headline ----------------------------------------------------------
    hf = font("Outfit-ExtraBold.ttf", 108)
    y = 248
    for line, color in [("You talk.", CREAM), ("Doppio takes", CREAM), ("the notes.", ORANGE)]:
        d.text((72, y), line, font=hf, fill=color)
        y += 118

    # --- subhead -----------------------------------------------------------
    sf = font("Outfit-Regular.ttf", 35)
    y = draw_text_wrapped(
        d, (72, 622),
        "AI note taker for meetings, classes & calls —\nin 60+ languages, even mid-sentence.",
        sf, LAVENDER, 780, line_spacing=10,
    )

    # --- fact chips ---------------------------------------------------------
    chips = ["No bot joins", "Audio never stored", "Summary + action items"]
    cf = font("Outfit-SemiBold.ttf", 24)
    cx = 72
    cy = 736
    for chip in chips:
        cw = int(d.textlength(chip, font=cf)) + 44
        rounded_rect(d, [cx, cy, cx + cw, cy + 52], 26, fill=(48, 37, 80), outline=(110, 98, 150), width=1)
        d.ellipse([cx + 18, cy + 21, cx + 28, cy + 31], fill=ORANGE)
        d.text((cx + 38, cy + 12), chip, font=cf, fill=CREAM)
        cx += cw + 16

    # --- footer --------------------------------------------------------------
    ff = font("Outfit-Bold.ttf", 30)
    d.text((72, 828), "Try free: heydoppio.com", font=ff, fill=CREAM)
    fw = d.textlength("Try free: heydoppio.com", font=ff)
    d.text((72 + fw + 18, 828), "·  @heydoppio", font=font("Outfit-Regular.ttf", 30), fill=MUTED)

    # --- live-notes card (right) ----------------------------------------------
    cx0, cy0, cx1, cy1 = 920, 168, 1528, 800
    card = Image.new("RGBA", (cx1 - cx0, cy1 - cy0), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    rounded_rect(cd, [0, 0, cx1 - cx0 - 1, cy1 - cy0 - 1], 30, fill=CARD + (255,))
    img.paste(card, (cx0, cy0), card)
    d = ImageDraw.Draw(img)
    ix = cx0 + 36  # inner left
    iw = cx1 - cx0 - 72  # inner width

    # card header: LIVE dot + title + languages
    d.ellipse([ix, cy0 + 34, ix + 16, cy0 + 50], fill=ORANGE)
    d.text((ix + 26, cy0 + 28), "LIVE  ·  Team standup", font=font("Outfit-Bold.ttf", 27), fill=DARK)
    lang_f = font("Outfit-SemiBold.ttf", 24)
    d.text((ix, cy0 + 66), "EN  ·  ", font=lang_f, fill=CARD_MUTED)
    lx = ix + d.textlength("EN  ·  ", font=lang_f)
    d.text((lx, cy0 + 64), "বাংলা", font=font("NotoSansBengali-Regular.ttf", 26), fill=CARD_MUTED)

    # transcript lines with speaker labels
    ty = cy0 + 112
    tf = font("Outfit-Regular.ttf", 26)
    bf = font("Outfit-Bold.ttf", 26)
    for speaker, line in [
        ("Ayesha:", "Budget ta Bangla-e discuss kori —"),
        ("", "the numbers stay in English."),
        ("Rahim:", "Got it, I'll send the updated sheet."),
    ]:
        if speaker:
            d.text((ix, ty), speaker, font=bf, fill=DARK)
            sw = d.textlength(speaker, font=bf)
            d.text((ix + sw + 10, ty), line, font=tf, fill=(74, 64, 104))
        else:
            d.text((ix + 92, ty), line, font=tf, fill=(74, 64, 104))
        ty += 38
    # divider
    d.line([(ix, ty + 12), (ix + iw, ty + 12)], fill=(200, 196, 210), width=2)
    ty += 34
    # summary
    d.text((ix, ty), "Summary", font=font("Outfit-Bold.ttf", 25), fill=ORANGE)
    ty += 36
    ty = draw_text_wrapped(d, (ix, ty),
        "Budget review in Bangla + English;\nupdated sheet due Friday.",
        font("Outfit-Regular.ttf", 25), (74, 64, 104), iw, line_spacing=6)
    ty += 10
    # action items
    d.text((ix, ty), "Action items", font=font("Outfit-Bold.ttf", 25), fill=ORANGE)
    ty += 36
    for item in ["Rahim — send updated sheet", "Ayesha — confirm Friday deadline"]:
        d.ellipse([ix + 2, ty + 8, ix + 18, ty + 24], outline=DARK, width=2)
        d.text((ix + 30, ty), item, font=tf, fill=(74, 64, 104))
        ty += 38
    # Ask Doppio bubble
    by = ty + 8
    rounded_rect(d, [ix, by, ix + iw, by + 96], 18, fill=(228, 224, 238))
    d.text((ix + 20, by + 12), "Ask Doppio: “What did we decide?”", font=font("Outfit-SemiBold.ttf", 24), fill=DARK)
    d.text((ix + 20, by + 50), "“Approved — pending the updated sheet.”  ·  12:04",
           font=font("Outfit-Regular.ttf", 23), fill=CARD_MUTED)

    return img


def main():
    img = build()
    try:
        img.save(OUT, format="PNG")
    except OSError as e:
        # Read-only output location: the poster cannot be written here, but
        # the render itself succeeded; exit 0 per the read-only guard rule.
        print(f"warning: could not write {OUT}: {e}", file=sys.stderr)
        return 0
    print(f"wrote {OUT} {img.size[0]}x{img.size[1]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
