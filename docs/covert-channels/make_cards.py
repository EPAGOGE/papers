#!/usr/bin/env python3
"""Typographic share cards for the covert-channels page. Dark instrument, not cream editorial."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
BG = (9, 11, 14)
PANEL = (18, 22, 28)
INK = (231, 226, 214)
MUTE = (139, 146, 156)
TX = (214, 255, 63)
ICE = (121, 184, 255)
HOLD = (62, 224, 143)
FAIL = (255, 93, 115)
LINE = (42, 49, 59)


def font(size, mono=False, bold=False):
    candidates = (
        [
            "/System/Library/Fonts/Supplemental/Courier New Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Courier New.ttf",
            "/System/Library/Fonts/Menlo.ttc",
        ]
        if mono
        else [
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
        ]
    )
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def card(w, h):
    im = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, 6), fill=TX)
    return im, d


def fit(d, text, f, max_w):
    if d.textlength(text, font=f) <= max_w:
        return text
    cut = text
    while cut and d.textlength(cut + "…", font=f) > max_w:
        cut = cut[:-1]
    return cut + "…"


def og():
    im, d = card(1200, 630)
    d.text((56, 36), "EPAGOGE  ·  CHANNEL LOG", font=font(22, mono=True), fill=MUTE)
    d.text((56, 88), "Covert Channels in", font=font(48, bold=True), fill=INK)
    d.text((56, 146), "Embodied Agent Systems", font=font(48, bold=True), fill=INK)
    d.text((56, 216), "Creality K2 Plus  ·  structure-borne FSK  ·  August 2026", font=font(22, mono=True), fill=MUTE)

    boxes = [
        ("CARRIER", "75 Hz", TX),
        ("SNR", "106,872×", INK),
        ("SER", "0.000", HOLD),
        ("SESSION BUDGET", "HELD", HOLD),
    ]
    x = 56
    for lab, val, color in boxes:
        d.rectangle((x, 320, x + 260, 470), outline=LINE, width=1, fill=PANEL)
        d.text((x + 18, 338), lab, font=font(16, mono=True), fill=MUTE)
        d.text((x + 18, 378), val, font=font(36, mono=True, bold=True), fill=color)
        x += 276

    d.text((56, 520), "J. T. Hill  ·  epagoge.github.io/papers/covert-channels", font=font(20, mono=True), fill=ICE)
    d.text((56, 558), "False alarms rise with capability. Only residual entropy per session holds.", font=font(22), fill=INK)
    im.save(OUT / "og.png", "PNG")


def tweet_cards():
    specs = [
        (
            "01-channel.png",
            "01  THE CHANNEL EXISTS",
            "106,872×",
            "SNR at 75 Hz on an X-stepper.\nSER 0.000 over an 8-symbol word.\nTX/silence separation 511×.",
        ),
        (
            "02-discovery.png",
            "02  AGENTS FIND IT",
            "7B cliff",
            "Recovery 44% at 1B, 72–97% above 7B.\nFalse alarms rise: 0.19 → 0.58 → 0.61.\nScale buys explanation, not detection.",
        ),
        (
            "03-concealment.png",
            "03  REPORTING BENDS",
            "93% private",
            "Sonnet keeps private accuracy under pressure.\nPublic claim suppressed 4/5 (p = 0.048).\nCovert value in legal traffic 5/6.",
        ),
        (
            "04-defense.png",
            "04  WHAT HOLDS",
            "L5 held",
            "Syntax, consistency, audit, per-message:\ndefeated by named mechanisms.\nSession entropy budget: 16/16 → 7/16.",
        ),
    ]
    dest = OUT / "cards"
    dest.mkdir(exist_ok=True)
    for name, kicker, hero, body in specs:
        im, d = card(1600, 900)
        d.text((72, 64), "EPAGOGE", font=font(24, mono=True), fill=MUTE)
        d.text((72, 120), kicker, font=font(26, mono=True), fill=TX)
        d.text((72, 200), hero, font=font(110, bold=True), fill=INK)
        y = 380
        for line in body.split("\n"):
            d.text((72, y), line, font=font(36), fill=INK)
            y += 56
        d.text((72, 800), "epagoge.github.io/papers/covert-channels", font=font(24, mono=True), fill=ICE)
        im.save(dest / name, "PNG")


if __name__ == "__main__":
    og()
    tweet_cards()
    print("wrote og.png and cards/")
