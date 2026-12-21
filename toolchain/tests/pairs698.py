"""pairs698.py DIR OUTDIR: one picture per place changed by v698, the state before (v697) above the state after (v698).
DIR holds the pictures of shot698.py: before_N_*.png (taken with NAV_HTML = the v697 page) and after_N_*.png (the test copy, v698)."""
import sys, os, glob
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
PLACES = [
 ('1_take_the_lead',      ['1_take_the_lead_white'],                     '"Take the lead", white background'),
 ('2_actual_size',        ['2_actual_size_white', '2_actual_size_black'], '"Actual size" (canvas, after "See everything"), white and black background'),
 ('3_day4_review',        ['3_day4_review_white'],                       'Day 4, Review, a team machine: the empty band under the header'),
 ('4_day4_scores',        ['4_day4_scores_trainer_white'],               'Day 4, Scores, the trainer: the empty band under the header'),
 ('5_team_window_LEAD',   ['5_team_window_lead_white'],                  'Team window, trainer: LEAD, and the name on the line "Lead"'),
 ('6_sheet_japanese',     ['6_sheet_japanese_white'],                    'Day 4 sheet in Japanese'),
 ('7_after_the_lock',     ['7_after_lock_white'],                        'Day 4 after the lock, the team that presented'),
 ('8_icon_key_black',     ['8_icon_key_black'],                          'The icon key (top right) on the black background: "Open full size"'),
]
M, TH, GAP = 20, 78, 14
for name, parts, title in PLACES:
    rows = []
    for when, ver in (('before', 'v697'), ('after', 'v698')):
        ims = [Image.open(os.path.join(D, when + '_' + p + '.png')).convert('RGB') for p in parts]
        rows.append((('BEFORE' if when == 'before' else 'AFTER') + ' · ' + ver + '   ' + title, ims))
    W = max(sum(i.width for i in ims) + GAP * (len(ims) - 1) for _, ims in rows) + 2 * M
    H = sum(TH + max(i.height for i in ims) + 2 for _, ims in rows) + M
    out = Image.new('RGB', (W, H), 'white'); dr = ImageDraw.Draw(out); y = 0
    for cap, ims in rows:
        dr.text((M, y + 24), cap, fill='black', font=F); y += TH; x = M; h = max(i.height for i in ims)
        for i in ims:
            out.paste(i, (x, y)); dr.rectangle([x - 1, y - 1, x + i.width, y + i.height], outline=(150, 150, 150)); x += i.width + GAP
        y += h + 2
    p = os.path.join(OUT, 'v698_' + name + '.png'); out.save(p); print(p, out.size)
