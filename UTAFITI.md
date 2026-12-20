# Research and design decisions (December 2026)

This note records what was checked before the 0.2.0 changes and why each decision was made.
The rest of the repository is in Swahili; this file is in English because it is for maintainers.

## What was checked

| Source | What it showed |
| --- | --- |
| Nuru (Swahili language, Go) `token/token.go` | Keywords: `kama`, `sivyo`/`au`, `wakati`, `kwa`, `ktk`, `rudisha`, `vunja`, `endelea`, `unda` (function), `fanya` (let), `tumia` (import), `ikiwa` (case), `kweli`/`sikweli`, `tupu`. |
| Kwenda (Swahili language) README | `kazi` (function), `andika` (print), `ingiza`, `kama`/`sivyo`, `wakati`, `kwa`, `vunja`, `endelea`, `rudisha`, `leta` (import), `jaribu`/`shika`/`hatimaye`/`tupa`, `darasa`, `ikiwa` (case), `kweli`/`uwongo`. |
| pyswahili README | `andika` (print), `ingiza`, `kama`, `wakati`, `njia` (def). |
| Hedy `sw.yaml` keyword file | Exists but is empty (`{}`): Hedy has no Swahili keywords yet. |
| Swidan and Hermans, "A Framework for the Localization of Programming Languages" (2023) | Keywords are only one of 12 things to localize; error messages are the part learners struggle with most. |
| arXiv 2510.09591, "A Multilingual Python Programming Language" | Cites Scratch studies (15,000+ users, five countries): novices learn concepts faster with localized keywords and environment. |
| PagerDuty engineering blog; discuss.python.org thread | Known adoption problems: ambiguous translations, code that cannot move between English and localized projects, and missing tooling. |
| Kilinux (University of Dar es Salaam) | Released a 1,500-term Swahili IT glossary in 2004. The glossary itself could not be retrieved, so no term here is claimed to be BAKITA- or Kilinux-approved. |
| VS Code documentation (syntax highlight, language configuration) | A TextMate grammar is the base layer; hover, completion and diagnostics need an extension with code. |

## Findings that shaped the work

1. **Every prior Swahili language agrees on a small core** (`kama`, `kwa`, `wakati`, `rudisha`, `vunja`, `endelea`, `andika`). Chatu already matched it; where it did not, it was changed to match.
2. **Keywords are not enough.** The research is clear that error messages, documentation and tools decide whether a learner stays. That is why this release adds definitions for every word, an error guide, an editor extension and a one-line installer.
3. **A keyword is taken from the user forever.** Chatu replaces keywords wherever they appear, so a keyword that is also an everyday noun or verb hurts later work on websites, data and AI. Keywords were re-checked against that.
4. **No authoritative Swahili programming glossary could be obtained.** All word choices remain proposals that need review by Swahili speakers.

## Keyword changes in 0.2.0

| Python | Before | Now | Reason |
| --- | --- | --- | --- |
| `def` | `fafanua` | `unda` | Says what it does: creates a function and names it. Nuru uses it. |
| `print` | `chapa` | `andika` | Owner's choice; also what Nuru, Kwenda and pyswahili use. |
| `else` | `vinginevyo` | `sivyo` | Shorter; used by Nuru and Kwenda. |
| `except` | `isipokuwa` | `shika` | `isipokuwa` means "unless", which misdescribes it. `jaribu`/`shika` (try/catch) is what Kwenda uses. |
| `raise` | `inua` | `rusha` | Pairs with `shika`: throw and catch. |
| `with` | `pamoja` | `tumia` | `tumia fungua("a.txt") iwe faili:` reads as a sentence. `pamoja` is a common word that should stay free. |
| `yield` | `toa` | `zalisha` | A function that yields is a `kizalishi`. `toa` (subtract, give, remove) is needed everywhere else. |
| `case` | `hali` | `ikiwa` | `hali` means state or status, a very common name in web code (`hali=200`). Nuru and Kwenda use `ikiwa`. |
| `global` | `kimataifa` | `kiulimwengu` | `kimataifa` means international. |
| `nonlocal` | `si_ndani` | `ya_nje` | Says what it is (the outer function's variable) instead of what it is not. |

**`def` is `unda` (owner's decision, 20 Dec 2026), replacing `fafanua`.** `fafanua` means "explain or clarify", which translates the English word "define" but not what `def` does: it creates a function object and binds a name to it. `unda` ("create") says that, and Nuru uses the same word. The cost is that `unda` can no longer be a user's variable name, and the Django pack's `create` became `tengeneza` (`Kitabu.vitu.tengeneza(...)`, `pata_au_tengeneza`, `sasisha_au_tengeneza`).

Library names were also reviewed while their definitions were written; 34 misleading ones were renamed (for example `ni_tupu` to `ni_hakuna` for `isnull`, `nukuu` to `simba_anwani` for URL quoting, `NjiaTupu` to `NjiaYaJina` for `PurePath`).

## The 360 checklist

| Area | State in 0.2.0 |
| --- | --- |
| Keywords, built-ins, exceptions, built-in methods | Complete and enforced by tests. |
| Definition of every word | 1,800+ definitions in `chatu/maelezo/`; tests fail if a word has none; keyword and built-in examples are executed by the tests. |
| Help inside the language | `msaada(kitu)`, `msaada("neno")`, `chatu eleza neno`. |
| Exceptions | Swahili names, Swahili messages, a guide (read, catch, raise, define your own, chaining, family tree) and a definition per exception. |
| Editor | VS Code extension: generated grammar, hover, completion, snippets, run, syntax diagnostics, outline, template colouring. |
| Installation | One line on macOS/Linux and on Windows; brings Python if missing; installs the editor extension. |
| Documentation site | Simple examples on the home page, lessons, reference pages for every term, search, install and editor guides. |
| Websites | Django pack with Swahili names, templates, error pages and page components. |
| Not done | Native-speaker review; standard-library modules outside the 34 packs; third-party libraries (data and AI packs such as NumPy or an AI client are the next candidates); a marketplace listing for the extension; `turtle`; a Windows test of the installer. |
