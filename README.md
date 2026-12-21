# USM^AI Cybersecurity Navigator — public edition

**Survived by its replacement.** 21 regulations, standards and catalogues, the MITRE ATT&CK threat library and the regulators' examination handbooks, lifted onto one semantic layer: **3,092 Protection Assurance Expressions**, which fall of their own accord into **22 security domains**. Read once; answering the call every time, the same way, for all of us.

**Open it:** https://usmai.app — no account required · English · 日本語

The Navigator runs entirely in the browser. Nothing you type leaves your machine: a project is kept in the browser's own storage and can be downloaded and loaded as a file.

## What is in this repository

| Folder | What | Licence |
|---|---|---|
| `site/` | The public edition as served: `index.html` (the whole Navigator, data included), `theory_index.js`, the figures, and the four white papers (HTML and PDF, English and Japanese) under `site/papers/` | code AGPL-3.0 · registry content CC BY-SA 4.0 |
| `docs/papers/` | The four USM white papers (PDF, EN + JA), the written account of the model, the domains, the method and the argument | CC BY-SA 4.0 |
| `toolchain/page/` | The build pipeline that produces `site/index.html`: the v665 base page, 48 checksummed patch scripts (`p666.py` … `p713.py`) applied in order by `build_page.sh`, and `expected_sha256.txt` | AGPL-3.0 |
| `toolchain/lexicon/` | The Japanese lexicon tool and its gate (`dict_tool.py check`) | AGPL-3.0 |
| `toolchain/tests/` | The page tests | AGPL-3.0 |

`p713.py` is the public edition itself: one switch, `PUB`, compiles out the course features of the original (teams, trainer, games, shared store) and adds the notices. The registry data is untouched by it.

## Run it yourself

The site is static. Any web server will do:

```bash
cd site && python3 -m http.server 8080     # then open http://localhost:8080/
```

or publish the `site/` folder with GitHub Pages (Settings → Pages → branch `main`, folder `/site`).

## Rebuild the page

```bash
cd toolchain/page
bash build_page.sh out          # v665 base + p666 … p713, each step checked against expected_sha256.txt
cd ../lexicon && python3 dict_tool.py check ../page/out/v713.html   # the Japanese gate: 0 problems
```

`out/v713.html` is the page in `site/index.html` (the hosted copy adds only the host's own `<head>` skeleton). To make a change, add `p714.py` on the same pattern — a script that asserts the exact text it replaces — and append it to `build_page.sh`; never edit the built page by hand.

## The four white papers

1. **The Unified Security Model and its Protection Assurance Expressions** — the model: four notions, five actors, three levels, and the PAE.
2. **Security Domains** — the 22 domains, each a canonical chain following one subject through the Protection System loop.
3. **Normalization of Security Frameworks** — how a source statement becomes a canonical PAE (lift, validate, match, review) and why the method is neurosymbolic.
4. **From Framework Fragments to Security Domains and PAEs** — the argument in full, and why the domains are bounded by what has been lifted.

## Licences

- **Software** (everything that is code: the page, the toolchain): [GNU Affero General Public License v3.0](LICENSE). Run it, study it, change it, pass it on; if you run a changed copy for others, give them its source.
- **Registry content** (the Protection Assurance Expressions, the security domains and chains, the Japanese lexicon, the white papers and every other text of the USM): [Creative Commons Attribution-ShareAlike 4.0 International](LICENSE-CONTENT.md). Use it, share it, build on it, name the author, share what you build under the same terms.
- **Sources**: nothing is in the registry that a source did not put there. The statements are quoted or paraphrased from the publications listed in [NOTICE.md](NOTICE.md), whose rights stay with their owners. ISO/IEC 27001, CIS Controls, PCI DSS and PCI KMO are paraphrased and traced by control or requirement number; no licensed text is reproduced.

© 2026 Jacques Remi Francoeur · contact@usmai.app

## Second door

The same Navigator is served from this repository by GitHub Pages at https://innoonenothingwetrust.github.io/usmai-navigator/ (the `site/` folder, published by `.github/workflows/pages.yml` on every push). The front door is https://usmai.app.
