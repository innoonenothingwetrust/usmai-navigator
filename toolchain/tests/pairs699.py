"""pairs699.py DIR OUTDIR: one picture per place changed by v699, the state before (v698) above the state after (v699)."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
PLACES = [
 # (name of the composed picture, name of the raw picture, title)
 ('1_PAE_cards_on_black',              '1_pae_cards_black',          'A PAE on the black background (wide window): the four cards, the table, the headings above the diagram'),
 ('2_PAE_cards_on_white',              '2_pae_cards_white',          'The same PAE on the white background (wide window): unchanged'),
 ('3_Laptop_window_white',             '12_pae_1440_white',          'Window of 1440 px, white: the four cards beside the reading panel'),
 ('4_Laptop_window_black',             '13_pae_1440_black',          'Window of 1440 px, black: the four cards beside the reading panel'),
 ('5_Reading_panel_white',             '14_reading_panel_white',     'A PAE read in the reading panel, white'),
 ('6_Reading_panel_black',             '15_reading_panel_black',     'A PAE read in the reading panel, black'),
 ('7_Graph_page_of_a_PAE_on_black',    '9_graph_page_black',         'Graph, the page of a PAE, on black'),
 ('8_Route_Step_card_on_black',        '10_route_step_card_black',   'Graph, a route ("Connect"): the Step card of a PAE, on black'),
 ('9_Details_panel_on_black',          '11_details_panel_black',     'Graph, Network picture: the Details panel of a PAE, on black'),
 ('10_BIA_map_Optimize',               '3_bia_map_white',            'BIA map: "Optimize" in black on orange'),
 ('11_Graph_Network_JA',               '4_graph_network_japanese',   'Graph, Network picture, in Japanese'),
 ('12_ATTACK_coverage_JA',             '5_attack_coverage_japanese', 'Graph, ATT&CK coverage, in Japanese'),
 ('13_lead_lines_JA',                  '6_lead_lines_japanese',      'A lead machine in Japanese: the line under the tabs and the line "Lead"'),
 ('14_member_lines_JA',                '7_member_lines_japanese',    'A member machine in Japanese, after "Propose to team"'),
 ('15_Day4_sheet_JA',                  '8_sheet_japanese',           'Day 4 sheet in Japanese'),
]
M, TH = 20, 78
for name, part, title in PLACES:
    rows = [(('BEFORE' if w == 'before' else 'AFTER') + ' · ' + v + '   ' + title, Image.open(os.path.join(D, w + '_' + part + '.png')).convert('RGB')) for w, v in (('before', 'v698'), ('after', 'v699'))]
    W = int(max(max(im.width for _, im in rows) + 2 * M, max(F.getlength(cap) for cap, _ in rows) + 2 * M, 1500)); H = sum(TH + im.height + 2 for _, im in rows) + M   # as wide as the widest picture or caption
    out = Image.new('RGB', (W, H), 'white'); dr = ImageDraw.Draw(out); y = 0
    for cap, im in rows:
        dr.text((M, y + 24), cap, fill='black', font=F); y += TH; out.paste(im, (M, y)); dr.rectangle([M - 1, y - 1, M + im.width, y + im.height], outline=(150, 150, 150)); y += im.height + 2
    p = os.path.join(OUT, 'v699_' + name + '.png'); out.save(p); print(p, out.size)
