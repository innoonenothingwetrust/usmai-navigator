"""pairs701.py DIR OUTDIR: the pictures of v701. Where the page changed, the state before (v700) above the state after (v701);
the steps of the fix paths exist only after (before, the lines are not in the list)."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
PLACES = [
 # (name of the composed picture, name of the raw picture, title, before and after?)
 ('1_No_Digital_System',              '1_no_ds_white',             'Workbench, Work period, my project: a value model with no Digital System', True),
 ('2_Line_opened',                    '2_line_opened',             'Click a line (or "Next issue"): what to do, and the button "+ Add a Digital System"', False),
 ('3_Digital_System_added',           '3_ds_added',                'After the button: one Digital System above the Value Processes, both composed in it; the cursor is in its name', False),
 ('4_Added_beside_a_column',          '12_column_ds_added',        'The same button when the Value Processes stand in a column (as the example projects are drawn): it stands at their left', False),
 ('5_Two_Digital_Systems',            '4_two_ds',                  'A project with two Digital Systems, one Value Process in each', True),
 ('6_Second_one_opened',              '5_second_ds_opened',        'Its line: what to do, and the button "Move its 1 Value Process into DS · Order platform"', False),
 ('7_Moved',                          '6_moved',                   'After the move: one line left, with the button "Remove this Digital System"', False),
 ('8_Removed',                        '7_removed',                 'After the removal: Issues 0 and Check Day 1 8 of 8', False),
 ('9_Black_background',               '8_no_ds_black',             'No Digital System, on the black background', True),
 ('10_Japanese',                      '9_no_ds_japanese',          'No Digital System, in Japanese', True),
 ('11_Japanese_second_one',           '10_second_ds_japanese',     'Two Digital Systems, in Japanese: the line opened', False),
 ('12_Free_Build_unchanged',          '11_free_build_no_ds',       'The same model in free Build (the Build menu): no change, a picture may have no Digital System there', True),
]
M, TH = 20, 78
for name, part, title, both in PLACES:
    rows = [(('BEFORE' if w == 'before' else 'AFTER') + ' · ' + v + '   ' + title, Image.open(os.path.join(D, w + '_' + part + '.png')).convert('RGB')) for w, v in ((('before', 'v700'), ('after', 'v701')) if both else (('after', 'v701'),))]
    W = int(max(max(im.width for _, im in rows) + 2 * M, max(F.getlength(cap) for cap, _ in rows) + 2 * M, 1500)); H = sum(TH + im.height + 2 for _, im in rows) + M
    out = Image.new('RGB', (W, H), 'white'); dr = ImageDraw.Draw(out); y = 0
    for cap, im in rows:
        dr.text((M, y + 24), cap, fill='black', font=F); y += TH; out.paste(im, (M, y)); dr.rectangle([M - 1, y - 1, M + im.width, y + im.height], outline=(150, 150, 150)); y += im.height + 2
    p = os.path.join(OUT, 'v701_' + name + '.png'); out.save(p); print(p, out.size)
