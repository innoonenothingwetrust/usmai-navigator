"""pairs700.py DIR OUTDIR: the pictures of v700. Where the page changed, the state before (v699) above the state after (v700);
the steps of the fix path exist only after (before, the list is empty)."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
PLACES = [
 # (name of the composed picture, name of the raw picture, title, before and after?)
 ('1_Project_as_on_your_screenshot',  '1_his_case_white',          'Workbench, Work period, my project: three Value Assets with no component, a person on each', True),
 ('2_First_line_opened',              '2_first_line_opened',       'Click a line (or "Next issue"): what to do, and the three Add buttons; the three assets are ringed', False),
 ('3_Three_components_added',         '3_components_added',        'After the three Add buttons: the components stand under their asset; the list asks who controls them', False),
 ('4_Control_moved',                  '4_control_moved',           'After "Move the control to the components": the first asset is done', False),
 ('5_Three_assets_done',              '5_three_assets_done',       'The same for the two other assets: Issues 0 and Check Day 1 8 of 8 (canvas shown with "See everything")', False),
 ('6_Black_background',               '6_his_case_black',          'The same project on the black background', True),
 ('7_Japanese',                       '7_his_case_japanese',       'The same project in Japanese', True),
 ('8_Free_Build_unchanged',           '8_free_build_same_model',   'The same model in free Build (the Build menu): no change, an asset may be drawn whole there', True),
]
M, TH = 20, 78
for name, part, title, both in PLACES:
    rows = [(('BEFORE' if w == 'before' else 'AFTER') + ' · ' + v + '   ' + title, Image.open(os.path.join(D, w + '_' + part + '.png')).convert('RGB')) for w, v in ((('before', 'v699'), ('after', 'v700')) if both else (('after', 'v700'),))]
    W = int(max(max(im.width for _, im in rows) + 2 * M, max(F.getlength(cap) for cap, _ in rows) + 2 * M, 1500)); H = sum(TH + im.height + 2 for _, im in rows) + M
    out = Image.new('RGB', (W, H), 'white'); dr = ImageDraw.Draw(out); y = 0
    for cap, im in rows:
        dr.text((M, y + 24), cap, fill='black', font=F); y += TH; out.paste(im, (M, y)); dr.rectangle([M - 1, y - 1, M + im.width, y + im.height], outline=(150, 150, 150)); y += im.height + 2
    p = os.path.join(OUT, 'v700_' + name + '.png'); out.save(p); print(p, out.size)
