# Verification log

Done in a fresh context: no (this run had no sub-agent tool, so the whole method, including Phase 7, was run by one agent that had written the earlier phases; the checks below were done by re-reading the files and re-opening the sources, and are weaker than a fresh checker would give)
Web access: yes

## 1. Sources

All 18 sources in `citations.json` were looked up. Sources whose result is error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Hamidian et al., Nature 532, 343 (2016) | metadata | could not open (no abstract or text reached; record confirmed by Crossref) | none | kept as unverified; it appears in E-03 (record only) and the "flake tip" detail in E-07 rests on the description in C-001 |
| C-018 | Cho et al., Nature 571, 541 (2019) | metadata | could not open (record confirmed by Crossref) | none | kept as unverified; used only as a suggestion of uncited related work in Phase 1 |
| C-008 | Kimura et al., PRL 101, 037002 (2008) | abstract | full text blocked by the network proxy | none | abstract only; E-07 rests on the abstract plus C-001 |

Valid: C-001 to C-007, C-009, C-011 to C-017 (15 sources). No source was misattributed, unsupported or nonexistent. In Phase 7 the reference strings of all cited DOIs were compared with the Crossref record titles; the C-015 title did not match the record and was corrected (see Corrections). The record of each cited DOI resolved to the stated first author, year, journal, volume and page; the script `verify_citations.py` was run on the paper's 40 identifiable references in Phase 1 and reported 40 matches and no correction or retraction notice.

## 2. Numbers

Symbols and Greek letters in quotations are transliterated in the review (for example "±140µV" as "+-140 microvolt"); this is a notational change, not a change of wording.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, Topic 7 | R_J from 0.20 to 3.00 MOhm | 0.200 and 3.00 MOhm | 30 mV / 150 nA = 2.0e5 Ohm; 30 mV / 10 nA = 3.0e6 Ohm | yes |
| Topic 7 | 1/R_J from 0.33 to 5.0 uS; 1/R_J^2 up to 25 uS^2 | 0.333 to 5.0 uS; 0.111 to 25 uS^2 | 1/2.0e5 = 5.0e-6 S; 1/3.0e6 = 0.333e-6 S; squares 25 and 0.111 | yes |
| B-02, C-01 | at 85 nA, R_J = 0.353 MOhm, 1/R_J^2 about 8.0 | 0.353 MOhm; 2.83 uS; 8.03 uS^2 | 30 mV / 85 nA = 3.53e5 Ohm | yes |
| B-02 | slope about 1.55 nS per uS^2; exponent in 1/R_J about 1.8; residuals -0.9 to +2.5 nS | slope 1.55; exponent 1.76; residuals -0.9 to +2.5 | least squares through the origin and a log-log fit on the 13 points read off Fig. 1(d) (x: 2.8 to 25; y: 5.4 to 38.2) | yes, but these are my readings of the plot, accurate to about 1 nS |
| B-02 | value at the Fig. 2 setpoint about 14 nS (1.55 x 8.03 = 12.5 from the line; the plotted points at 1/R_J^2 of 7 to 9 are 13.5 to 16) | 12.5 (line) to 16 (points) | 1.55 nS/uS^2 x 8.03 uS^2 | yes within the reading error; map maximum 12.5 nS |
| B-03 | exp(-1.4 meV / k_B T) about 4e-5 at 1.6 K | 3.9e-5 | k_B T = 0.0862 meV/K x 1.6 K = 0.138 meV; 1.4/0.138 = 10.15; e^-10.15 | yes |
| B-03, B-06 | E_J/k_B T of 0.01 to 0.04 at 3 MOhm and 0.16 to 0.66 at 0.2 MOhm | 0.01 and 0.16 (equal gap 1.4 meV, T = 0); 0.04 and 0.66 (unequal gaps 1.4 and 20 meV) | E_J = pi hbar Delta / (4 e^2 R_N) with hbar/e^2 = 4108 Ohm: 3.14 x 1400 ueV x 4108 / (4 x 2e5) = 22.6 ueV at 0.2 MOhm, k_B T = 138 ueV, ratio 0.16; unequal-gap Ambegaokar-Baratoff: I_c R_N = pi D1 D2 / (e (D1 + D2)) K(k), k = (D2 - D1)/(D1 + D2) = 0.869, K = 2.17, I_c R_N = 8.9 mV, I_c = 44.5 nA at 0.2 MOhm, E_J = (hbar/2e) I_c = 91 ueV, ratio 0.66; at 3 MOhm 1.5 ueV (0.01) and 6.1 ueV (0.04) | yes |
| B-06 check against [31] | [31] states E_J/k_B about 1 K at 50 kOhm, 1.33 meV | 0.99 K | same formula, hbar/e^2 = 4108 Ohm, Delta = 1.33 meV, R = 50.3 kOhm: 0.99 K (x 0.788 for Pb strong coupling, 0.78 K) | yes |
| C-01 | pairwise O-to-Cu contrast about 2.4 to 5.6, mean ratio about 3.6 | 2.43 to 5.56; 3.64 | O maxima 7, 8, 5.6, 10 nS over Cu minima 2.3, 1.8, 2.2 nS (read from Fig. 2(c)); mean O 7.65 / mean Cu 2.1 | yes (readings accurate to about 0.5 nS) |
| C-01 | factor 2.5 in LDOS moves g0 by about 6 | 6.25 | g0 proportional to G^2: 2.5^2 | yes |
| C-01, Topic 7 | map about 1.4 nm, about 3.5 Cu-Cu spacings; a0 about 0.38 nm | 1.4 nm / 0.383 nm = 3.7; O-marker spacing in Fig. 2(c) 0.45 - 0.07 = 0.38 nm | a = 3.83 Angstrom from the Fig. 4 caption | yes |
| C-04 | O maxima 5.6 to 10 nS (A), 4.4 to 6.4 nS (B), diagonals up to 4.7 nS | read from Fig. 2(c,d) | not a computation; compared by eye on a zoomed figure | yes within the reading error |

## 3. Quotations

All 38 claim texts in the registry (and `claims.json`) were compared programmatically, after normalization of line breaks, hyphenation at line and page ends and case, with the PDF text layer: all found verbatim. Three differences of form remain by design: C-01 ("intra-unit-cell" is split by a page break in the text layer), E-05 ("Cooper-pair": the text layer shows "Cooperpair") and the superscripts and Greek letters of D-06, A-04 and similar claims are given as the text layer renders them. Every other quotation from the paper in the scrutiny, reference and methods files was checked by the same procedure against the paper and the opened sources: the ones not matching automatically were differences of notation (transliterated symbols such as delta for the Greek letter, "+-" for the plus-minus sign, microvolt for the micro sign), of the editorial bracket in "investigate[s]" and "reproduce[s]", and of elided words marked with an ellipsis. Four quotations were corrected after this check (see Corrections).

## 4. Consistency

Verdict, severity and confidence for all 38 claims were compared programmatically between the scrutiny blocks, the verdict table of the synthesis (Appendix A) and `claims.json`: no remaining differences. The D-05 verdict changed during this phase (see Defence pass and Corrections) and was changed in all three places.

## 5. Defence pass

No Critical finding exists. D-05 was written as Major in Phase 3 and is included, together with the open Minor findings, to test the verdicts.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-05 (written as Partially Supported, Major) | The abstract and the text mean "reproduce" in the sense of the principal spatial features (the text of p. 5 says "reproduces the principal spatial features"); the calculation does incorporate the bilayer and Wannier functions as claimed; the zeros on Cu sites and diagonals follow from symmetry, not from fitting; a quantitative overlay is not promised. | no (the Phase 3 block held the claim to a standard it does not state) | verdict raised to Supported, Medium, severity none; the missing like-for-like comparison, bilayer test and s-wave variant are kept as optional strengthening in D-05 and in the synthesis; changed on the merits, not to satisfy the validator |
| C-06 (Unsupported, Minor) | The text only says the residual "may be attributed" to a quasiparticle background, and the same level appears at Cu sites and on the diagonals, which fits a common floor. | yes (C-06 acknowledges the hedge; nothing in the paper tests the attribution, and [46] handles it by subtracting the conductance at +-140 microvolt) | none |
| A-06 (Partially Supported, Minor) | The background (about 2 nS) is small against the O-site peaks (5.6 to 10 nS), so g0 is the Josephson response to good approximation. | yes (A-06 "Strongest reading" says the site contrast survives because it is much larger than the background) | none |
| C-07 (Partially Supported, Minor) | The sentence says "selected O sites" and the insets are representative. | yes (C-07 is held to the spectra shown; only one of four O spectra is strongly peaked, and C-01 credits the map) | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 was judged in Phase 3 against a standard (quantitative reproduction) that the claim and the paper's p. 5 text do not state ("principal spatial features") | verdict changed from Partially Supported / Major to Supported / none, Medium confidence; the missing quantitative comparison is kept as optional strengthening | 03_scrutiny/group_D.md, claims.json, 06_synthesis.md, 04_references/ref_38.md | D-05 | yes (on the merits) |
| 2 | The title of the tricrystal paper (C-015) did not match the Crossref record | replaced with "Pairing symmetry and flux quantization in a tricrystal superconducting ring of YBa2Cu3O7-delta" | citations.json | E-01 | no |
| 3 | The literature quotation of [38] in C-04 was not verbatim | replaced with "remains finite everywhere except along Cu-Cu directions" | 03_scrutiny/group_C.md | C-04 | no |
| 4 | The quotation of [38] in D-04 was not verbatim | restated as "Greens function Fs(r, r; omega)" wording of the source | 03_scrutiny/group_D.md | D-04 | no |
| 5 | Other quotations not verbatim: "the Fe-Se directions"; the [14] quotation lacked an ellipsis | restated verbatim / ellipsis added | phase files and citations.json | as marked in the files | no |
| 6 | Citation ids slipped in Phase 1 (Wei et al. and Choubey 2017 given the wrong ids) | corrected to C-006 and C-004 | 01_checklist_and_references.md | none | no |
| 7 | Claim texts B-01, D-06, E-07 were not verbatim | restored to the paper's wording | 02_claims_registry.md and downstream blocks | B-01, D-06, E-07 | no |
| 8 | The O-to-Cu contrast was stated more narrowly than the readings | restated as "roughly 2.5 to 5.5" (pairwise 2.4 to 5.6, mean about 3.6) | 03_scrutiny/group_C.md, 06_synthesis.md, claims.json | C-01 | no |
| 9 | A garbled sentence in the synthesis introduction and a Consequence line in ref_38.md with outdated verdict wording | rewritten ("Two of the 18 outside sources (C-010 and C-018, records only) remain unverified"; wording of ref_38.md aligned with the new D-05 verdict) | 06_synthesis.md, 04_references/ref_38.md | none | no |

Final sweep: after corrections, the files were searched again for the old D-05 wording, for citation ids absent from `citations.json` and for the old contrast wording; none remained. The synthesis was regenerated from claims.json and citations.json.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Hamidian et al., record only; it is cited in E-03 as record only, and the flake-tip statement in E-07 rests on the description in C-001); C-018 (Cho et al.; a Phase 1 suggestion of uncited related work only). Eleven sources were confirmed from abstracts alone (C-004, C-007 to C-009, C-011 to C-017 as recorded in `citations.json`); this limits the statements that rely on them to what the abstracts say.
