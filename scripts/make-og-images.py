"""Builds the 1200x630 link-preview cards in assets/og/ (run: python3 scripts/make-og-images.py)."""
from PIL import Image, ImageDraw
import numpy as np

W, H = 1200, 630
DARK = (38, 34, 27)
logo = Image.open('assets/kalki-wordmark.png').convert('RGBA')

def cover(im, w, h, fx=0.5, fy=0.5):
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s) + 1, round(im.height * s) + 1), Image.LANCZOS)
    x = round((im.width - w) * fx); y = round((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))

def shade(im):
    a = np.array(im.convert('RGB')).astype(float)
    yy = np.linspace(0, 1, H)[:, None]
    xx = np.linspace(0, 1, W)[None, :]
    k = np.clip(0.50 * (yy ** 1.6) + 0.30 * (1 - xx) * yy + 0.08, 0, 0.82)
    a = a * (1 - k[..., None]) + np.array(DARK) * k[..., None]
    return Image.fromarray(a.astype('uint8'))

def stamp(im, width=400):
    lg = logo.resize((width, round(width * logo.height / logo.width)), Image.LANCZOS)
    im = im.convert('RGBA')
    im.alpha_composite(lg, (64, H - 64 - lg.height))
    return im.convert('RGB')

def photo_card(src, out, fx=0.5, fy=0.5):
    im = cover(Image.open('assets/' + src).convert('RGB'), W, H, fx, fy)
    stamp(shade(im)).save(f'assets/og/{out}.jpg', quality=84, optimize=True, progressive=True)

photo_card('tt-pergola-dusk.jpg', 'default', fy=0.55)
photo_card('mm-hero.jpg', 'mas-maya', fx=0.45)
photo_card('tarimatec-hero-castano.jpg', 'tarimatec', fx=0.6)
photo_card('wow-hero-wide.jpg', 'wow-design', fy=0.55)
photo_card('fb-hout-grain.jpg', 'fb-hout', fy=0.5)

# Material Drop: dark card, photo on the right
card = Image.new('RGB', (W, H), DARK)
ph = Image.open('assets/materialdrop-hero.webp').convert('RGB').resize((H, H), Image.LANCZOS)
cream = Image.new('RGB', (H, H), (246, 241, 230))
from PIL import ImageChops
ph = ImageChops.multiply(ph, cream)
card.paste(ph, (W - H, 0))
d = ImageDraw.Draw(card)
card = stamp(card)
card.save('assets/og/materialdrop.jpg', quality=84, optimize=True, progressive=True)
