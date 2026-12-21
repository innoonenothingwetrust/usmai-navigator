# BUILD · how the published master (v712) is made

USM^AI Cybersecurity Navigator · master artifact `a608f183-65ba-4dcd-ab0d-ede35fd97a7b` · version `1796719134-0db1` · written 19 December 2026

## Bottom line

- **The page was rebuilt on 19 December from this folder, byte for byte.** `bash toolchain/page/build_page.sh` gives `v712.html`: 9,497,178 bytes, sha256 `8e48da77f2e5dec5264622f63a716a2bdb73314c572d9a26e25d67db3d628af4`. 11 seconds, Python 3 only.
- **The Manual was rebuilt on 19 December.** Its two pages come out byte for byte. Its two PDFs come out with the same 170 pages and the same text, not the same bytes.
- **Not rebuilt:** the module files, `theory_index.js`, the icon posters. **No generator in my workshop:** the registry data inside the page, the four white papers, one figure.

## What to run, in this order

| # | Run | It makes | Run on 19 Dec? |
|---|---|---|---|
| 1 | `toolchain/page/build_page.sh` | `v712.html`, the built page. 47 steps from `v665_page_base_for_p667.html` through `p667.py` … `p712.py`; each step is compared with `EXPECTED_SHA256.txt`. | Yes. Equal to the published build. |
| 2 | `python3 toolchain/lexicon/dict_tool.py check PAGE` | The gate for the Japanese: it must print `0 problems`. | Yes. 0 problems. |
| 3 | `toolchain/manual/build_manual.sh` | The Manual in English and Japanese: 2 pages, 2 PDFs, 222 pictures, and `MN_OUTLINE.json`, which step `p701m.py` of the page reads. | Yes. |
| 4 | `toolchain/modules/import_deck.py ID LANG DECK.pptx`, then `thindex_update.py` | `modules/ID.LANG.js`, `modules/ID.LANG-NN.webp`, `theory_index.js`. Needs LibreOffice and python-pptx. | No. |
| 5 | `toolchain/figures/iconposter.py en` and `ja` | `figures/USM_icon_reference.png` and `_JA.png`. | No. |
| 6 | The full test run, `toolchain/tests/_full_run_2026-12-08/go.sh` | 69 test files, 1,492 checks. The launcher is kept as it ran: its paths are those of my workshop. | No. Last run 8 Dec: 0 failed. |
| 7 | Publish | Give the publishing tool the **built** page (not the stored one: the tool adds the skeleton itself) and every other file at its path, with the capabilities db, downloads, user. | Nothing was published. |

## Which file comes from which

| Served file | Made from | By | Checked on 19 Dec |
|---|---|---|---|
| `index.html` | `v665_page_base_for_p667.html` + 47 patch scripts + `toolchain/page/inputs/` | `build_page.sh` | Built page identical. The stored page is the built page inside the publishing tool's skeleton: 531 bytes before it, 15 after it (`stored_page_check.py`). |
| Inside the page, line 2137: the registry (5.6 MB: 3,092 PAEs, 22 security domains, 3,609 framework statements, 637 ATT&CK techniques) | It is already inside the v665 base page. | No generator in my workshop. | Its keys are listed in `toolchain/page/DATA_BLOCK_keys.txt`. |
| Inside the page, lines 8460–8461: the Japanese dictionary (17,204 entries, 481 patterns) | The base page + the patch scripts; `p685.py` and `p686.py` read `inputs/ja683/`. | `dict_tool.py extract` and `embed` | Extract, then embed: the page comes back byte for byte. |
| `papers/USM_Navigator_User_Guide.html`, `.pdf`, `_JA.html`, `_JA.pdf`, `papers/guide/`, `papers/guide_ja/` | `guide_source.md`, `guide_source_ja.md`, `html_template.html`, `pdf_template.html`, 111 pictures per language | `mkhtml.py`, `mkpdf.py` | Pages identical. PDFs: 170 pages each, same text. |
| `modules/*.js`, `modules/*.webp` (150 files) | The 15 training decks (.pptx), English and Japanese | `import_deck.py` | No. The decks are not in my workshop, except the Games deck cut at slide 87 (`toolchain/modules/decks_cut_2026-12-04/`). |
| `theory_index.js` | The decks and the four papers | `thindex_update.py` refreshes the module entries | No. |
| `papers/USM_1` … `USM_4` (html, pdf) and `papers/m1` … `m4/media/` | Made in the White Papers chat | No generator in my workshop. | — |
| `figures/USM_icon_reference.png`, `_JA.png` | `iconposter.py` | | No. |
| `figures/USM_neurosymbolic_lift.png` | A picture received as a file | No generator in my workshop. | — |

## To know

- **The page is one file, not a project of source files.** 8,529 lines, changed by one patch script per version; each script quotes Jacques's words for it. The story of every step: `toolchain/README_history_v665_to_v712.txt`. The scripts older than v665 are not in my workshop.
- **Manual pictures.** The screen captures of 5 December (PNG) are no longer in my workshop. `pictures_from_site.py` hands the build the published pictures under their source names. To take them again: `toolchain/manual/history_2026-12-05/retake_701.sh` (not run on 19 Dec).
- **Mini manuals.** They are not files of the artifact. The 8 PDFs of 8 December, their scripts and pictures are in `not_in_the_artifact/mini_manuals/`.
- **Tests.** Not asked for; included because no build of mine went out without them. They expect the folders of my workshop (`/home/claude/site`, `tests`, `proj`, `nav`, `guide`, `tools`).
- **Changes in this copy of the tests.** `shot689.py` is left out (a picture script with names from a rehearsal). In `t_names.py` one typed test value is replaced by `0000`. In `t_k698.py` two names quoted in a comment are replaced. On Jacques's word of 19 December ("remove"), a first name used for test seats is replaced in 19 files: the judge seat is `u_ypsilon` (label Ypsilon), the test member of Team 8 is Taro. The six affected tests gave the same results before and after (14, 16, 22, 23, 4 and 6 checks passed, 0 failed).
- **An old check, not a gate:** `toolchain/lexicon/ja_lexicon_check_OLD_2026-11-10_superseded.py`. Its table is older than the rulings of 17 November.
- **Not in this folder:** my records, the pictures made for Jacques, the course-copy update prompts, the older test runs. They are in `USM_Navigator_v712_Manual_2026-12-08_complete.zip`.
