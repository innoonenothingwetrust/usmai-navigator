# Lexicon check for the Navigator's Japanese dictionary (10 Nov 2026).
# Run before every publish of the Navigator. It exits with an error if the
# dictionary disagrees with the approved lexicon (ja_lexicon.py).
#
# Usage: python3 ja_lexicon_check.py path/to/live.html
#
# Two checks:
#  1. No dictionary value contains a rejected variant (REJECTED below).
#  2. Every dictionary entry whose English is a lexicon term uses the lexicon's
#     Japanese, and every entry whose English contains a lexicon term contains
#     the lexicon's Japanese (so short and long forms of one label agree).
import json, re, sys

from ja_lexicon import LEX  # claude/navigator_toolchain/ja_lexicon.py

# rejected form -> approved form (from the 1 Nov review and the 8 Nov rulings)
REJECTED = {
    "統合セキュリティモデル": "統一セキュリティモデル",
    "保護保証表現": "保護アシュアランス表現",
    "原則的": "正準",
    "セキュリティ領域": "セキュリティドメイン",
    "発見的統制": "検知的統制",
    "防御画面": "弁明画面",
    "審査員ボード": "審査ボード",
    "ワークベンチへ投稿": "ワークベンチに投稿",
    "自分たちのチーム": "私たちのチーム",
    "サイバーセキュリティナビゲーター": "サイバーセキュリティ・ナビゲーター",
    # reviewer's update of 11 Nov 2026
    "調達技術": "獲得技術",
    "取引とカストディ": "取引と保管",
    "USMレイアウトに整列": "USMのレイアウトに整える",
    "組織変更": "組織的変更",  # ruling 11 Nov: one form, domain 03 and target C031
}


def load_dict(path):
    s = open(path, encoding="utf-8").read()
    i = s.find("const J = {")
    if i < 0:
        sys.exit("dictionary 'const J = {…}' not found")
    d, _ = json.JSONDecoder().raw_decode(s[i + len("const J = "):])
    return d


def clean_en(en):
    # "Workbench (mode)" -> "Workbench"; drop the explanatory parentheses
    return re.sub(r"\s*\((?![A-Z][A-Za-z.*0-9]{0,6}\))[^)]*\)", "", en).strip()


def main(path):
    d = load_dict(path)
    problems = []
    for k, v in d.items():
        for bad, good in REJECTED.items():
            if bad in v:
                problems.append(f'rejected "{bad}" (use "{good}"): "{k}" => "{v}"')
    flat = lambda x: re.sub(r"[\s·]", "", x)
    # Refinements (10 Nov 2026, Publish Navigator chat), so that the lexicon cannot contradict itself:
    #  a. the label of an entry whose English lost its explanatory parentheses, e.g. "3.6 Secure (preventive, V*)"
    #     -> "3.6 Secure", may be used with or without the matching Japanese parentheses;
    #  b. a key that is itself a lexicon term, or one item of a lexicon list ("A · B · C", stage lists), is judged
    #     by its own lexicon entry, not by a shorter term inside it ("Judge board" vs "Judge");
    #  c. inside a longer key, a longer lexicon term wins over a shorter one it contains.
    terms, items = [], {}
    for e in LEX:
        en, ja = clean_en(e["en"]), e["ja"]
        short = re.sub(r"（[^）]*）$", "", ja) if (en != e["en"].strip() and not en.endswith(")")) else ja
        terms.append((e["id"], en, ja, short))
        en_l = re.split(r" — (?:stages: )?", e["en"])[-1]
        ja_l = re.split(r"\s*[—ー]\s*", ja, maxsplit=1)[-1]
        a, b = [x.strip() for x in en_l.split(" · ")], [x.strip() for x in re.split(r"\s*[·・]\s*", ja_l)]
        if len(a) > 1 and len(a) == len(b):
            for x, y in zip(a, b):
                items.setdefault(clean_en(x), set()).add(flat(y))
    exact = {en: (ja, short) for _, en, ja, short in terms}
    own = lambda k, v: (k in exact and flat(v) in (flat(exact[k][0]), flat(exact[k][1]))) or flat(v) in items.get(k, ())
    rx = lambda en: re.compile(r"(?<![A-Za-z])" + re.escape(en) + r"(?![A-Za-z])")
    for id_, en, ja, short in terms:
        if " — " in en or len(en) < 4:
            continue  # stage lists and one-word terms are checked by exact key only
        # d. a placeholder (English ends with "…") may wrap the lexicon form, e.g. "…を検索…"
        if en in d and flat(d[en]) not in (flat(ja), flat(short)) and not (en.endswith("…") and flat(ja) in flat(d[en])):
            problems.append(f'{id_} "{en}" => "{d[en]}" (lexicon: "{ja}")')
        pat = rx(en)
        for k, v in d.items():
            if k == en or not pat.search(k) or flat(ja) in flat(v) or flat(short) in flat(v) or own(k, v):
                continue
            rest = k
            for _, en2, ja2, short2 in terms:  # c. mask longer terms that are correctly rendered
                if len(en2) > len(en) and en in en2 and " — " not in en2 and rx(en2).search(rest) and (flat(ja2) in flat(v) or flat(short2) in flat(v)):
                    rest = rx(en2).sub(" ", rest)
            if pat.search(rest):
                problems.append(f'{id_} contains "{en}": "{k}" => "{v}" (lexicon: "{ja}")')
    for p in problems:
        print(p)
    print(f"{len(problems)} problem(s)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main(sys.argv[1])
