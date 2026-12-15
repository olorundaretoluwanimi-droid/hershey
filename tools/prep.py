#!/usr/bin/env python3
"""raw/ → assets/: stills as sRGB JPEG (long side ≤ 2400), pale old scans auto-contrasted; then assets/sizes.json and clips.json."""
import os, glob, json
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D); A = 'assets'; os.makedirs(A, exist_ok=True)
AUTO = {'c_olderry', 'c_hspc', 'c_park1910', 'c_park1913', 'c_lcaramel', 'c_mhapp', 'c_bread', 'c_mhtable', 'c_mhgroup', 'c_mhmother', 'c_arenain', 'c_rail1877'}
def save(src, name, maxs=2400):
    im = Image.open(src)
    if im.mode in ('RGBA', 'LA', 'P'): im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (21, 17, 13, 255)); bg.alpha_composite(im); im = bg
    im = im.convert('RGB')
    if name in AUTO: im = ImageOps.autocontrast(im, cutoff=.5)
    if max(im.size) > maxs: im.thumbnail((maxs, maxs), Image.LANCZOS)
    im.save(f'{A}/{name}.jpg', quality=88)
for f in glob.glob('raw/c_*.*'): save(f, os.path.basename(f).rsplit('.', 1)[0])
sizes = {}
for f in glob.glob(f'{A}/*.jpg'):
    with Image.open(f) as im: sizes[os.path.basename(f)[:-4]] = list(im.size)
json.dump(sizes, open(f'{A}/sizes.json', 'w'), indent=0); json.dump({}, open(f'{A}/clips.json', 'w')); print(len(sizes), 'stills')
