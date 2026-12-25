# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Sources with an error. None was nonexistent or misattributed; in each case the review's own wording went beyond the source.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Bai et al., arXiv:2510.08933 | full text | error | other | patched: it is a research preprint, not "a later review of the field" (E-05) |
| C-006 | Roshko et al. 2020 | full text (copy held in this run) | error | unsupported | patched: inversion is shown on switching to stoichiometric or N-rich flux, not for a steady near-stoichiometric ratio (C-05, I-1) |
| C-015 | Cordier et al. 2018 | abstract | error | unsupported | patched: no quality penalty and no polarity is stated in the abstract (D-01, E-03) |

Valid: C-001, C-002, C-004, C-005, C-007 to C-014, C-016 to C-018 (15 sources). Each recorded quotation was found mechanically in the re-fetched abstract or full text (C-006: in the text held from the run, as the repository service returned an error).

Not opened (record only, status unverified): C-019 to C-029, paper refs 1, 4, 5, 9, 11 to 14, 23, 25 and 26. They were cited in Phase 1 and Phase 3 (A-02, ref 12) without an entry in the table; entries were added. No finding rests on them.

Record lookup: all records matched in the first run over C-001 to C-018; in the run after adding C-019 to C-029, one lookup (C-002) failed and the other 28 matched.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-1 | fAl/fN = 1.11; FWHM 1.22°, 1.80° | same | 5/4.5; Fig. 3 image | yes |
| C-05 | 276 kΩ/sq | about 276 | log-axis reading of Fig. 2 | yes |
| C-06 | 0.45, 1.3; 18 to 43 | 0.445, 1.27; 18.4 to 43 | 276/620, 276/218, 276/15, 276/6.4 | yes |
| C-09 | excess Al 8, 25, 67 nm | 8.3, 25, 66.7 | (fAl - 4.5) x 75/4.5 | yes |
| C-09 | 5e13; 7.5e10; 3e12 cm-2 | 5.6e13; 7.5e10; 3.3e12 | 0.09/q; 1/(q x 300 x Rsh) | yes |
| Topic 3 | about 4 Ω/sq | 4.0 | 2.65e-8 / 6.6e-9 | yes |
| C-02 | 3.1 decades | 3.09 | log10(7800/6.4) | yes |
| A-07 | 37 %, 23 %, 49 % | 37, 23.5, 49 | 4.27/3.11, 3.84/3.11, 4.27/2.86 | yes |
| E-02 | factors 25, 5, 7 | 25, 4.8, 7.2 | 276/11, 72/15, 46/6.4 | yes |

Lattice constants, polarization and resistivity used in these estimates remain recalled.

## 3. Quotations

All 44 claim texts were compared with the paper's text: 32 exact, 5 matching as words only (A-04, B-07, C-03, C-11, C-12) and 7 not found (A-01, A-06, B-01, C-01, C-02, D-08, E-06). The 12 were checked by hand and are verbatim; the misses come from hyphenation, symbols, footnote numbers and column or page breaks.

## 4. Consistency

claims.json was built from the registry and the scrutiny blocks by build_claims.py. After the changes below, the blocks, the synthesis and claims.json agree; the validator checks this.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | p. 2 states that N-polarity is obtained when nucleation is Al-rich (fAl > fN), which includes 575 °C, 5 nm/min; Fig. 2 labels it so | partly | answered with evidence (I-1: the rule rests on representative samples; Fig. 1 is at 775 °C); Major kept | — |
| B-04 | The preceding sentence already says 575 °C samples were spotty, so "the samples grown under Al-rich conditions" means the others | yes | none; Major kept, because the polarity of the headline 575 °C sample then has no reconstruction behind it, which the conclusions ignore | — |
| C-09 | The statement is hedged ("expected to dominate"), and the headline says only "consistent with" Al doping | no | severity lowered Major to Minor | Abstract and p. 4 ("consistent with"), p. 3 ("expected to dominate"). C-08 and E-03 stand as written: the trade-off is measured stack resistance and does not depend on where the current flows. The gap calls for a caveat on the path |
| D-08 | The reactions are a few localized regions under highly Al-rich growth and are reported openly | partly | severity lowered Major to Minor | pp. 3-4 ("a few localized regions"). The resistance contrast with N-rich growth is already present at fAl = 5 nm/min (Fig. 2, 675 and 775 °C), so no conclusion rests on the reacted samples; D-07 and C-08 stand |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-09 rated Major although every conclusion stands | Minor; issue I-2 moved to section 4 | group_C.md, 06_synthesis.md | C-09 | no (severity) |
| 2 | D-08 rated Major on the same test | Minor | group_D.md, 06_synthesis.md | D-08 | no (severity) |
| 3 | C-006 stretched to a steady near-stoichiometric flux | narrowed; status corrected | group_C.md, 06_synthesis.md, citations.json | C-05 | no |
| 4 | I-2 listed a surface Al-Si eutectic as a published conduction path | formation is published; conduction by it is marked as this review's inference | 06_synthesis.md | C-09 | no |
| 5 | C-015 described as a quality-resistivity trade-off for Al-polar stacks | reworded; status corrected | group_D.md, group_E.md, citations.json | D-01, E-03 | no |
| 6 | C-003 called a review | reworded; status corrected | group_E.md, citations.json | E-05 | no |
| 7 | "KOH recipe" listed as missing, though the paper gives 30% KOH | "KOH temperature and time" | 06_synthesis.md | B-05 | no |
| 8 | 11 cited references had no table entry; limits line listed ref 18, which was read as an abstract, among unread ones | entries added as unverified; line corrected | citations.json, 06_synthesis.md | A-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-019 to C-029, record only. They support no finding; ref 12 is mentioned in A-02, whose verdict rests on the paper's description and recalled practice. Full texts of paper refs 6, 20, 21 and 24 were not reached; C-13 (Cannot Evaluate) and D-09 say so.
