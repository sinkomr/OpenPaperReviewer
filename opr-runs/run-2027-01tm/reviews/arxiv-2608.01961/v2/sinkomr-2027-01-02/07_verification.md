# Verification log

Done in a fresh context: yes
Web access: yes (publisher and repository hosts for some sources refused or did not resolve)

Model and effort: the same as for the other phases (see `run.json`).

## 1. Sources

`verify_citations.py` on the seven relied-on sources: 7 records match. Quotations and the statements attached to them were compared with the opened preprint texts (C-001, C-005, C-006, C-007) and with abstracts fetched from OpenAlex (C-002, C-003, C-004).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Mamiyev et al. 2025 [34] | abstract | could not open (no 2D width in abstract; publisher HTTP 403) | — | added as unverified; C-02 narrowed |
| C-009 | Shtepliuk et al. 2019 [35] | metadata | could not open (hosts did not resolve) | — | added as unverified; C-02 narrowed |
| C-010 to C-015 | [44], [46]–[50] | metadata | not opened; no finding rests on them | — | added as unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). C-004 note updated: the "bronze" publisher PDF link returns the landing page, so the access level stays abstract.

## 2. Numbers

The Fig. 3a raster was digitised again with an independent script (own axis calibration from the tick marks, own colour masks) and fitted with Lorentzian, Gaussian and pseudo-Voigt shapes, and also measured without a fit.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-1: B/SiC area at 1.58 eV | 0.82 | 0.82 (L), 1.56 (G), 1.64 (pV); 0.38 with the S7 excess counted as SiC | B area / SiC 203 area | value depends on line shape |
| E-01, I-1: B/SiC area at 2.33 eV | 1.47 | 1.29 (L), 1.77 (G), 1.96 (pV) | same | value depends on line shape |
| E-01: heights at 1.58 / 2.33 eV | 1.00 / 1.61 | 1.00 / 1.53 (L), 1.27 / 1.69 (G), 1.28 / 1.74 (pV), 0.87–1.08 / 1.79–1.94 (no fit) | B height / SiC height | direction yes |
| E-01: "about 40% lower" | 40% | area 12–44%, height 25–51% lower | ratio(1.58)/ratio(2.33) per variant | partly; restated as 10–50% |
| E-01 against the SiC 196 cm−1 line | not stated | 9.4 (1.58), 15 (2.33) | height ratio, pV | same direction |
| E-01, E-05, E-13: B/SiC at 1.16 eV | about 0.05 | 0.13 (L), 0.22 (G) by area; about 0.1–0.15 by height | excess over reference at 122.5 cm−1 / SiC 203 | no; corrected to about 0.1 |
| E-01: B/SiC at 2.71 eV | 0.21 | 0.22 (L), 0.31 (G); height 0.19–0.35 | as above | yes, roughly |
| E-02: S1/SiC at 1.58 eV | 0.57 | 0.57 | 309 / 542 | yes |
| E-07: S1, S2, S3, S4 positions | 77.7, 83.0, 103.3, 143.0 | 77.7, 83.0, 103.3, 143.0 | Lorentzian fits | yes |
| E-07: model strain | 7.7% | 7.7% | 1 − 2×6/13 = 0.077 | yes |
| E-06: ω^4 factor | 0.061, about 16 | 0.0614, 16.3 | (1.16/2.33)^4 | yes |
| E-13: Im ε at 2.33 eV against its 1.58 eV peak; peak positions | about half; 1.18, 1.59 | about 0.53; 1.19, 1.58 | read from a page render of Fig. 3c | yes |

The Contradicted verdict on E-01 rests only on the order of the ratios at 1.58 and 2.33 eV, which is the same in every variant. It is also visible in the figure: at 1.58 eV the B and SiC peaks are similar in height, at 2.33 eV B is clearly taller.

## 3. Quotations

`build_claims.py` on all 38 claim texts: 28 exact, 5 as words only (B-04, C-01, C-06, E-07, E-09), 5 not found (D-03, E-11, E-14, F-02, F-03). All ten were compared by hand with the extracted text: the differences are line breaks, hyphenation, a footnote inside the abstract, symbols and the ellipsis in D-03. None is misquoted. Page locations of the main E-group claims were spot-checked page by page.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found beyond the change to C-02 made here; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | "Increases" is meant against off-resonance 1.16 and 2.71 eV; p. 6 says B behaves differently from S1–S7 | partly | answered with evidence | — (p. 6 calls the 2.71 eV analysis unreliable and claims no B mode at 1.16 eV) |
| E-02 | The enhanced "Raman response" is the set of extra features; p. 6 notes B differs | partly | answered in the block; kept Major (headline, narrowed) | — (abstract and conclusion carry no restriction) |
| E-07 | The model is declared simplified, S1 "tentatively" assigned, and 84 cm−1 lies in the 2.33 eV hump | partly | answered in the block; kept | — (p. 4 "good agreement" and the abstract ignore the tentativeness) |
| E-08 | S4–S6 lie above the one-phonon range; body text hedges "most likely" | yes, in the block | none | — (abstract is unhedged) |
| E-09 | S4–S7 lie above the Bi modes; S1 already takes the interlayer mode near S2 | yes | none | — |
| E-10 | S3 is only "suggested" and matches a mode near 100 cm−1 | yes | none | — (abstract says interfacial modes become visible) |
| E-13 | Absence of extra modes at 2.71 eV does argue against jDOS scaling; p. 6 adds caveats | partly | answered in the block; kept | — (the caveats concern exciton against interband, not "demonstrates") |
| F-03 | The E mode through graphene already gives lattice dynamics | yes | none | — (interlayer coupling remains tentative) |

No severity of an existing finding was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "About 40% lower" and single fitted ratios presented as robust to about ±15% | Range 10–50% and dependence on line shape and baseline stated | group_E, 05_methods, 06_synthesis | E-01, E-13 | no |
| 2 | B/SiC at 1.16 eV given as about 0.05 | About 0.1 | group_E, 06_synthesis | E-01, E-05, E-13 | no |
| 3 | C-02 judged Supported although "other intercalation systems" rests on sources not opened | Narrowed to graphene on SiC | group_C, 06_synthesis | C-02 | yes: Supported to Partially Supported (Minor, Medium) |
| 4 | Sources named in the review had no entry in the citations table | C-008 to C-015 added as unverified | citations.json, 06_synthesis | C-02, E-06, E-11, E-14 | no |
| 5 | Replies from the paper to E-01, E-02, E-07, E-13 not addressed | Added to the blocks | group_E | E-01, E-02, E-07, E-13 | no |
| 6 | Access note on [22] incomplete | Bronze link recorded | citations.json, ref_22 | B-07 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [34], [35] (C-008, C-009): the paper's comparison with other intercalation systems (C-02). [44] (C-010): the paper's ω^4 citation (E-06; the finding rests on the paper's own spectra). [46], [47] (C-011, C-012): the double-resonance analogy (E-11, Cannot Evaluate). [48]–[50] (C-013 to C-015): screening of excitons by graphene (E-14). Background statements on Bi metal modes, force constants and selection rules remain the reviewer's judgement.
