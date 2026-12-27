# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Merz et al. (2010) | full_text | error | other | patched: the coincident L3 energies are in dichroism spectra; B-03 verdict rests mainly on Figs. 4e and S4c and is unchanged |
| C-007 | Zhao et al. (2022) | metadata | could not open | | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-008, C-009, C-010, C-011, C-012 (10 sources). Records: 12 of 12 match (`verify_citations.py`); C-006 carries a 2023 correction whose content was not read. C-003 was upgraded from metadata after its abstract was read. C-001, C-002, C-005 and C-010 quotations were checked against the fetched text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-2 | Co4+ 43 → 76 %; Fe2+ 26 → 55 % | same | sums of Table-1 rows 2,4,6,8 and 1,3,5,7 | yes |
| C-05, I-2 | 105 µC/cm² per electron per cell | 105 | 1.602e-19 / (3.9e-10)² = 1.05 C/m² | yes |
| C-05 | Co ≈ 450, Fe ≈ 1100 µC/cm² | 452, 1130 | 0.33 × 13 × 105; 0.29 × 37 × 105 | yes |
| C-05, I-2 | capacitor ≈ 56 µC/cm², 8-20 times less | 56; 8, 20 | 8.854e-12 × 100 × 9.5 / 15e-9 | yes |
| C-05 | depth weighting still needs several hundred µC/cm² | ≈ 590 (Fe), ≈ 370 (Co) | λ = 8 nm: reduced thickness t from (1 − e^(−t/8)) = change × (1 − e^(−d/8)) | yes |
| C-05, I-2 | area ratios 2.4-3.2 | 2.43, 3.22, 2.93, 2.46 | 17/7, 58/18, 41/14, 32/13 | yes |
| C-05 | main lines only Fe2+ 26 → 47 % | 26, 46.9 | 26/100; 30/64 | yes |
| B-02 | L3 +0.4, L2 +0.55 eV | 0.37, 0.56 | dashed markers 9 and 13.5 px at 24.1 px/eV (300 dpi) | yes |
| D-03 | shift ≈ 18 Oe (5 K), 29 Oe (40 K) | 17.5, ≈ 29 | half-difference of loop centres | yes |
| D-03, I-4 | shift at most 5 % of coercive field | 5 % (5 K), 9 % (40 K) | 20/400; 29/312 | no, corrected |
| A-02 | strain +2.6 %, −1.0 % | 2.63, −1.02 | (3.90−3.80)/3.80; (3.89−3.93)/3.93 | yes |

Figures looked at again: Figs. 2a, 2b, 3b-d, 4b, 4e, 4f, S3, S4b-d, S5.

## 3. Quotations

All 34 claim texts were matched against the paper text: 31 exact. A-01, D-05 and E-02 were not matched only because of words hyphenated at line ends; all three are verbatim.

## 4. Consistency

`build_claims.py` found no problem; `claims.json` was rebuilt after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01, F-02 | Four techniques point the same way, and the Fe dichroism alternates in sign, as mixed-valent oxides do | partly | answered with evidence in F-02 | — |
| B-03 | Fig. 2a shows a shift; the XMCD run has another calibration | yes: the comparison within the XMCD run shows none | none | — |
| B-04 | Loss of t2g intensity is what filling predicts | yes: reference spectra and Fig. 4f | none | — |
| C-02, C-04 | A potential drop would act at both polarities; only +9.5 V moves the peaks | no | answered in C-02, C-04, I-2 | — |
| C-05 | A leaky device with steady current is not bound by capacitor charge | yes, in C-05 | none | — |
| C-03, C-06 | Main peaks do not move at −9.8 V, so nothing significant changes | yes: the satellite and shoulder changes carry the fitted valence | none | — |
| D-02 | The BFO field-cooled curve does bend near 220 K | no: the review called it smooth | verdict lowered from Contradicted to Unsupported, confidence High to Medium | Fig. S4b: a weak step is visible, so the paper's data do not contradict the claim; they still do not show suppression by coupling |
| D-03 | Both cooling signs and a shift vanishing at 125 K exclude an artefact | partly | answered with evidence; Major stands, since interfacial origin needs an LCO-film loop | — |
| E-03 | The paper itself ascribes the lower value to leakage (p. 26) | yes: the conclusions still treat the values as remanent polarization | none | — |
| E-05 | The P-E loop itself applies the bias | no | answered in E-05 | — |
| F-06 | It is an outlook; the Conclusion says "possible" coupling | partly | severity lowered from Major to Minor; verdict unchanged | Conclusion, p. 17: the application is offered prospectively and no measured conclusion depends on it |
| A-03, B-06, C-01, D-07, D-08, E-02, F-03, F-05 | The paper's images, spectra or cited rules suffice | yes, in each block | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. S4b called smooth near 220 K | weak step described; D-02 re-judged | group_D, 00, 06 | D-02 | yes: Contradicted → Unsupported |
| 2 | Severity of an application outlook | Major → Minor; problem I-7 moved to the minor points | group_F, 06 | F-06 | severity only |
| 3 | Loop shift "at most 5 %" of coercive field; "20-30 Oe below 100 K" | 5-9 %; 6-9 Oe at 65-100 K | group_D, 06 | D-03 | no |
| 4 | Merz comparison not identified as dichroism | wording narrowed; C-005 marked corrected | group_B, ref_15, 06, citations.json | B-03 | no |
| 5 | L3 shift given with ± 0.2 eV, which would have included 0.6 eV | read from the figure's markers, ± 0.05 eV | group_B | B-02 | no |
| 6 | Contents of unread sources [29], [35-38] described or implied | statements reduced to what is known | group_C, group_D, group_E | C-04, D-02, E-05 | no |
| 7 | Appendix C listed [34] as unread, though it was read | list rewritten | 06 | none | no |
| 8 | Scott (2008) unverified | abstract read, confirmed | citations.json, group_E, 05, 06 | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Zhao et al. [21]); only the statement that it could not be read (B-04, Section 6 of the synthesis).
