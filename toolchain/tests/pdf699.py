"""pdf699.py DIR OUT.pdf: the before/after pictures v699_1 … v699_11 as one PDF, one picture per page, in the order of their numbers."""
import sys, glob, os, re
from PIL import Image
D, OUT = sys.argv[1], sys.argv[2]
fs = sorted(glob.glob(os.path.join(D, 'v699_[0-9]*_*.png')), key=lambda f: int(re.match(r'v699_(\d+)_', os.path.basename(f)).group(1)))
pages = []
for f in fs:   # each page as large as its picture, with a margin: a narrow picture is not lost on a wide page
    im = Image.open(f).convert('RGB'); pg = Image.new('RGB', (im.width + 40, im.height + 40), 'white'); pg.paste(im, (20, 20)); pages.append(pg); print(os.path.basename(f), im.size)
pages[0].save(OUT, save_all=True, append_images=pages[1:], resolution=200); print(OUT, len(pages), 'pages', os.path.getsize(OUT), 'bytes')
