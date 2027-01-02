# Verification log

Done in a fresh context: yes
Web access: yes

Same model and effort as recorded in `run.json`.

## 1. Sources

No source's result was error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Records: all eight match on first author and year by identifier lookup (`verify_citations.py`); seven titles matched mechanically, and the C-003 title (MathML in the Crossref record) was compared by hand with the OpenAlex record. Supporting quotations: found in the stored text for C-001, C-002, C-005, C-006 and C-008; C-004 and C-007, broken by two-column extraction, were read by hand; C-003 was checked against the OpenAlex abstract. The statements attached to C-001 (temperature dependence, Cr-tip control, Sm cluster, transport model), C-002, C-004, C-006, C-007 and C-008 were also read in the source text. C-003 was read as abstract only; the neutron moment value stays unchecked and no verdict rests on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-1: current-driven imbalance | 26 µV, 0.3 % | 25.8 µV, 0.26 % | 1 nA × 25813 Ω = 25.8 µV; 25.8 µV / 10 mV | yes (within the stated one-ballistic-edge assumption) |
| E-03: M(Rq) = -M(q) | identity | identity | R⁻¹q = -Rq and I(-q) = I(q), so M(Rq) = I(Rq) - I(q) = -M(q) | yes |
| E-06: P from Fig. 5g, 5i | +14 %, -16 % | +13.5 %, about -17 % | (0.21-0.16)/0.37; (0.23-0.33)/0.56; values re-read from the image | yes, within reading error |
| E-06, Fig. 5l range | +18 to -8 % | +18 to -8 % | image re-read | yes |
| D-03: moment from shifts | 1.11 µB, 0.85 µB | 1.11, 0.86 | 2 µB × 7 T = 0.810 meV; 0.9/0.810; 0.694/0.810 | yes |
| D-03: mean of seven shifts | 0.69 meV | 0.69 meV | 4.86/7 | yes |
| E-02: bias-even part, tip 2 | about 6 % | 6 % | (15 + (-3))/2 | yes |
| Fig. 2h period against 2 a_Te | about 10 % short | 9 % | (3.00-0.24)/4 = 0.69 nm; 1 - 0.69/0.76 | yes |
| B-06: Fig. 2b edge spectrum at ±0.5 eV | 3-4 | about 2 (-0.5 eV), 3 (+0.5 eV) | image re-read | no; corrected |

## 3. Quotations

All 41 claim texts were matched against `paper.txt` by `build_claims.py`: 30 exact, 3 as words only (B-08, E-02, E-05), 8 not found (C-03, C-05, D-04, D-05, E-01, E-03, E-09, F-01). All eleven were found by hand in the paper's text; the differences are symbols (subscripts, µ, π), lost hyphens and page breaks. Short quotations from the paper in the synthesis ("pin down", "unambiguously", "previously overlooked") are verbatim.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Bias-odd contrast on two materials, three tips, PtIr comparison | yes, in I-1 | none (wording on dephasing corrected) | — |
| B-02 | p. 3 argues bias sets the current direction; ref. 62 has a transport model; p. 7 says apex asymmetry is needed | partly | p. 7 caveat added to the block; verdict and severity kept, since no mechanism or size is shown for this apex | — |
| B-06 | A tip spectrum is inverted in energy and convolved with Au | yes, in the block | figure reading corrected | — |
| B-09 | Fits in Extended Data Fig. 3 show Luttinger scaling | yes: unseen, and a zero-bias dip is not unique | none | — |
| B-11 | Ref. 62 showed Cr tips do not reverse; PtIr tips show no stripes | yes, in the block and I-1 | none | — |
| B-12 | The sentence is a hedged "may be"; a tilted apex gives a finite projection | yes | none: the conclusions do not carry the caveat and the axis is needed | — |
| B-13 | A tip with no magnetization cannot be re-magnetized by a field; the statement is an outlook advantage | partly | severity lowered, Major to Minor | p. 7, Discussion and Outlook: the advantage is argued from the absence of net magnetization, and no headline conclusion (Figs. 3-5) is presented as depending on it; a caveat leaves them standing |
| C-05 | Defect registry plus opposite field shifts give the checkerboard | yes, in I-5 | none | — |
| D-06 | More defects in Supplementary Note 5 | yes: unseen | none | — |
| E-03 | The claim also cites the reversal with bias, which is not an identity | yes: the reversal is judged in E-02 and E-07 | none | — |
| E-05 | p. 6: both biases come from a single measurement; three tips share the sign pattern | no; the block said the paper did not state one-pass acquisition | answered and corrected; verdict and severity kept, because an energy-dependent apex state shared by these tips is not excluded | — |
| E-07, E-08 | Band assignment matches spin-resolved ARPES and calculation; bias reversal | yes, in I-4 | none | — |
| F-01, F-02 | Several independent signatures agree with ref. 40; p. 7 states stacking is open | yes, in I-6 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the paper does not state that both biases were taken together; p. 6 says "a single measurement" | Removed; p. 6 and the three-tip agreement now answered | 03_scrutiny/group_E.md, 00_extraction.md, 06_synthesis.md, claims.json (summary) | E-05 | no |
| 2 | "Dephasing of that kind is what topological protection is meant to prevent" overstated: protection does not cover spin-relaxing dephasing | Reworded | 03_scrutiny/group_B.md | B-01 | no |
| 3 | W-tip result of C-008 given as "none"; the source reports a finite, non-reversing anisotropy | Reworded | 03_scrutiny/group_E.md | E-02 | no |
| 4 | Fig. 2b edge spectrum read as 3-4 at ±0.5 eV | About 2 and 3 | 03_scrutiny/group_B.md | B-06 | no |
| 5 | B-02 did not mention the paper's p. 7 remark on apex geometry | Added | 03_scrutiny/group_B.md | B-02 | no |
| 6 | B-13 rated Major although no conclusion rests on it | Minor; moved to the minor points | 03_scrutiny/group_B.md, 06_synthesis.md, claims.json | B-13 | no (severity yes) |
| 7 | B-03 confidence High although "the idea" can be read more narrowly | Medium; reply added | 03_scrutiny/group_B.md, 06_synthesis.md, claims.json | B-03 | no |
| 8 | Summary said "one-line argument" and "earlier work on this material", though neutron data disagree on the bulk | Wording made specific | 06_synthesis.md | — | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003 was read as abstract only: the V moment the paper takes from it is unchecked.
