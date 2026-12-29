# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Bhartiya et al., arXiv:2512.06262 | full_text | error | misattributed (year given as 2026; the arXiv record says 2025, v2 2026) | patched in citations table and Appendix B; argument unaffected (still predates the preprint) |
| C-005 | Huang et al. 2008 (ref. [19]) | metadata | could not open (Phase 4 search for an open copy on record) | none | stays unverified; no verdict or severity rests on it |
| C-011 | Bensch et al. 1997 (ref. [36]) | metadata | could not open (Phase 4 record of the search) | none | stays unverified; A-03 stays Cannot Evaluate |

Valid: C-001, C-002, C-004, C-006, C-007, C-008 (6 sources).

Record lookup (`verify_citations.py`): 8 records matched and 1 mismatched (C-003, year). C-002 and C-011 titles differ only in markup or in the shortened form. C-007 carries a correction notice (content not read). The quotations of C-001 to C-004 were matched mechanically against the text copies read in this run. The abstracts behind C-006 to C-008 were not fetched again. C-001 to C-004 were searched for the statements attached to them (ref. [10]: trigonal indexing, TN near 180 K, in-plane magnetization unsaturated, helical state argued against; C-003: the Cr5Te8 TC and TN taken from ref. [19], and the canting statement, which refers to ferromagnetic moments at 4 K; C-004: canting from neutron powder refinement).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-2 table | 0.69, 0.68, 0.49, 0.20; −MR 0.99, 0.50, 0.23 | same | 29.5, 28.8, 21, 8.5 over 42.5; 9.8, 4.9, 2.25 over 9.9; values checked against Fig. 3 | yes |
| E-04, I-2 | µ0M ≈ 0.28 T | 0.277 T | 1.5 × 9.274e-24 / 63e-30 = 2.21e5 A/m, × 4πe-7 | yes |
| E-04, I-2 | drop ≈ 8 against ≈ 19 units | same | Fig. 4b, 170 K: about 23 − 15; Fig. 4a: 56/3 = 18.7 | yes |
| D-03 | Cr5 3.6σ above 3 µB | 3.3σ | 0.32 / √(0.04² + (0.027 × 3.32)²) = 0.32/0.098 | no, corrected |
| D-03 | Cr6 about 1.1σ from 2.7 µB | 1.06σ | (4.5 − 2.7)/1.7 | yes |
| D-02 | 5.4°; weight 0.99 | 5.39°; 0.991 | atan[(0.526/3)/(2 × 0.927)]; 1 − sin² 5.4° | yes |
| D-04 | ±0.05 µB; combined ±0.06 | 0.049; 0.058 | 1.8 × 5.5%/2; √(0.03² + 0.049²) | yes |
| G-01 | 2.705 and 2.734 Å, 0.029 Å | same | Cr6–Te distances from Table S1 coordinates and cell | yes |
| F-05 | 13–19% | 14–20% | 0.49/0.41, 0.565/0.50, 0.605/0.525, 0.64/0.56 (figure readings, ±0.015 mΩ) | yes, within reading error |

Period of the modulation (synthesis, D-03): the text's "three unit cells" refers to the 11.94 Å cell, which holds two CrTe2 layers (p. 2), and Fig. 2c shows six layers in the magnetic cell. The synthesis had said "every three layers"; corrected.

## 3. Quotations

All 35 claim texts were matched with `build_claims.py --paper`: 29 exact, 4 as words only (B-05, C-01, D-02, F-05), 2 not found (A-03, split by a figure caption; G-04, subscript spacing). A-03 and G-04 were checked by hand against the text and are verbatim. None of the six belongs to a Critical or Major finding. Quotations in the synthesis and scrutiny blocks were also matched; one inexact quotation of p. 5 in the F-03 block ("could not be aligned") was corrected.

## 4. Consistency

The synthesis table agrees with `claims.json` (built from the blocks) on tier, verdict, severity and confidence for all 35 claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | Model 6 is rejected for unphysical moments, constraints were relaxed stepwise, and lower symmetries agree (SI p. 6–7) | yes (D-03, D-06, I-3) | none; Major on the rubric test, as the headline geometry must be narrowed | — |
| E-01 | Both appear and vanish in the same window, on two crystals (Fig. 3, Fig. S10b) | yes (strongest reading) | none; Major, as "essentially identical" must be narrowed to a shared window | — |
| E-04 | Transition fields track, including the temperature shift (Fig. 4b) | yes | none; Major, as removal of canting is not measured and the scaling is unstated | — |
| F-01 | Fig. 2b shows in-plane components, so the state is not the collinear one of ref. [10], and field removes it with the MR (Figs. 2b, 4) | yes (F-01, I-1) | none; Major | — |
| F-02 | No step in R at 180 K and MR only where the phase exists (p. 4, Fig. 3) | yes (F-02, F-04) | none; Major | — |
| F-03 | A paramagnet would not switch at these fields (p. 5) | yes (F-03) | none; Major, as it is the argument offered for necessity | — |
| G-03 | "Such canted magnetic phases" means canted AFM phases like the modulated one above TC (Introduction, p. 1) | yes (G-03 alternatives, I-4) | none; the sentence as written also covers FM phases with canted moments; Major | — |
| G-04 | The priority is for a canted modulated phase (Abstract) | yes (G-04) | none; the abstract says "ordered canted magnetic moments" without that restriction; Major | — |

No severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Plain-language summary said the pattern repeats every three layers | every six layers (three crystal unit cells) | 06_synthesis.md; 03_scrutiny/group_D.md (wording made explicit) | D-03, C-01 | no |
| 2 | Cr5 moment excess given as 3.6σ | 3.3σ | 03_scrutiny/group_D.md | D-03 | no |
| 3 | C-003 year | 2025 (v2 2026); status corrected | citations.json, 06_synthesis.md | G-03, G-04 | no |
| 4 | Inexact quotation of p. 5 | verbatim wording | 03_scrutiny/group_F.md | F-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-003 is now corrected) and no remaining "three layers" or "3.6σ".

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-005 (ref. [19]): the search-summary description of a canted structure below 70 K (G-03 block, I-4), marked there as unverified. The TC and TN statement rests on C-003.
- C-011 (ref. [36]): nothing is asserted from it; A-03 is Cannot Evaluate, and A-01 notes that it was not opened.
