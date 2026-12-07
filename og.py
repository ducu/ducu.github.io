#!/usr/bin/env python3
"""Cardurile de previzualizare (WhatsApp, Facebook etc.) pentru pagina principală, Sublinieri și Trepte.

Același desen ca la Rafturi (rafturi/og.py): sus ce arată cardul de pe pagina principală, jos titlul.
Scrie og.jpg în fiecare dintre cele trei foldere; se rulează local, din când în când, apoi se face commit:

    python3 og.py

Nu pune fotografii din Momente (e pentru familie): pagina principală are doar numele celor patru pagini.
"""
import glob
import importlib.util
import os
import re

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.abspath(__file__))
LIFE = os.path.dirname(ROOT)

import build  # noqa: E402  (cifrele de pe pagina principală)

# helperii cardului Rafturi (fonturi, culori, card()), din celălalt og.py
_spec = importlib.util.spec_from_file_location('rafturi_og', os.path.join(LIFE, 'rafturi', 'og.py'))
og = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(og)

ACCENT, HIGHLIGHT = '#7a2a34', (122, 42, 52, 36)
QUOTE_WORDS = 32  # aceeași limită ca la cardul de pe pagina principală


def latest_quote():
    """Cel mai recent citat scurt din Sublinieri (nu dialog, nu notă): (text, sursă)."""
    best = None
    for path in sorted(glob.glob(os.path.join(LIFE, 'sublinieri', 'entries', '*.md'))):
        m = re.match(r'---\n(.*?)\n---\n?(.*)', open(path, encoding='utf-8').read(), re.S)
        meta = dict(line.split(': ', 1) for line in m.group(1).splitlines() if ': ' in line)
        body = ' '.join(m.group(2).replace('<!-- more -->', '').split())
        if meta.get('kind', 'quote') == 'quote' and meta.get('style') != 'dialogue' \
                and body and len(body.split()) <= QUOTE_WORDS:
            best = (body, meta['source'])  # fișierele sunt sortate după dată: rămâne ultimul
    return best


def wrap(text, font, width):
    lines, line = [], ''
    for word in text.split():
        trial = f'{line} {word}'.strip()
        if line and og.ImageDraw.Draw(Image.new('RGB', (1, 1))).textlength(trial, font=font) > width:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line]


def home(img):
    d = ImageDraw.Draw(img)
    names = [('📸', 'Momente'), ('📚', 'Rafturi'), ('✍🏻', 'Sublinieri'), ('🪜', 'Trepte')]
    w, h, gap = 240, 150, 28
    x0 = (og.W - (len(names) * w + (len(names) - 1) * gap)) // 2
    y0 = (og.SPLIT - h) // 2
    for i, (em, name) in enumerate(names):
        x = x0 + i * (w + gap)
        d.rounded_rectangle((x, y0, x + w, y0 + h), radius=18, fill=og.PAPER, outline=og.RULE, width=2)
        e = og.emoji(em, 52)
        img.paste(e, (x + (w - e.width) // 2, y0 + 26), e)
        d.text((x + w // 2, y0 + 100), name, font=og.font(og.BODONI, 34), fill=og.INK, anchor='mm')
    avatar = Image.open(os.path.join(ROOT, 'avatar.jpg')).convert('RGB').resize((120, 120), Image.LANCZOS)
    mask = Image.new('L', (120, 120), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, 119, 119), fill=255)
    img.paste(avatar, (og.W - 64 - 120, og.SPLIT + 40), mask)
    ImageDraw.Draw(img).ellipse((og.W - 64 - 120, og.SPLIT + 40, og.W - 64, og.SPLIT + 160), outline=og.RULE, width=2)


def sublinieri_top(img):
    text, source = latest_quote()
    for size in (64, 58, 52, 46, 42):  # cel mai mare corp la care încape în cel mult 4 rânduri
        f = og.font(og.BODONI, size)
        lines = wrap(text, f, 960)
        if len(lines) <= 4 or size == 42:
            break
    line_h = round(size * 1.5)
    y = (og.SPLIT - len(lines) * line_h - 50) // 2
    hl = Image.new('RGBA', img.size, (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    d = ImageDraw.Draw(img)
    for ln in lines:
        w = d.textlength(ln, font=f)
        hd.rectangle((120, y + round(size * .88), 120 + w, y + round(size * 1.2)), fill=HIGHLIGHT)  # subliniat ca în carte, ca pe card
        y += line_h
    img.paste(hl, (0, 0), hl)
    d = ImageDraw.Draw(img)
    y -= line_h * len(lines)
    for ln in lines:
        d.text((120, y), ln, font=f, fill=og.INK)
        y += line_h
    d.text((120, y + 10), source.split(',')[0], font=og.font(og.SANS, 24), fill=og.FAINT)


def trepte_top(img):
    page = open(os.path.join(LIFE, 'trepte', 'template.html'), encoding='utf-8').read()
    stages = re.findall(r'<li><span class="yr">(.*?)</span><p><b>(.*?)\.</b>', page)
    d = ImageDraw.Draw(img)
    row_h = 100
    y = (og.SPLIT - len(stages) * row_h) // 2 + 8
    for yr, name in stages:
        d.text((150, y + 62), yr, font=og.font(og.BODONI, 34), fill=ACCENT, anchor='ls')
        d.text((370, y + 66), name, font=og.font(og.BODONI, 62), fill=og.INK, anchor='ls')
        y += row_h


def main():
    _, sublinieri_meta = build.sublinieri()
    _, trepte_meta = build.trepte()
    out = {
        ROOT: og.card(home, '🌿', 'Ducu', 'Fotografiile, lecturile și citatele mele, adunate de-a lungul anilor.',
                      '', 'ducu.github.io'),
        os.path.join(LIFE, 'sublinieri'): og.card(sublinieri_top, '✍🏻', 'Sublinieri',
                      'Citate din cărți, subliniate de-a lungul anilor.', sublinieri_meta, 'ducu.github.io/sublinieri'),
        os.path.join(LIFE, 'trepte'): og.card(trepte_top, '🪜', 'Trepte',
                      'Zece ani de lecturi și recenzii: ce am citit, cum am scris și la ce a folosit totul.',
                      trepte_meta, 'ducu.github.io/trepte'),
    }
    for folder, img in out.items():
        og.save(img, os.path.join(folder, 'og.jpg'))


if __name__ == '__main__':
    main()
