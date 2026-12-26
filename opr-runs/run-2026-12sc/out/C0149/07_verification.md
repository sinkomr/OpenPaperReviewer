# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources).

Record lookup (`verify_citations.py`): 11 of 11 match. For C-003 and C-005 the registry title carries MathML, so the titles were compared by hand. Texts were checked in the copies downloaded in earlier phases; C-007 was read as an abstract (OpenAlex), re-fetched here. One recorded quotation (C-003) joined two passages; it was trimmed to the verbatim part, and the source supports it. Phase 4 recorded no quotation for C-009, C-010 and C-011; quotations were taken from the sources here. Passages were read selectively, around the statements the review attaches to each source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, synthesis 3.2: s-like part | 0.14–0.19 (synthesis: 15–20%) | 0.14–0.18, central 0.17 | Δx/Δy = √R for R = 1.75, 2, 2.1: 1.32, 1.41, 1.45; (r−1)/(r+1) = 0.14, 0.17, 0.18 | yes within rounding; synthesis now "about 14–19%" |
| D-02: g0 on Fe sites in the toy model | 4–7 nS | 4–7 nS | 70 nS × (1−1/r)² = 4.2, 6.0, 6.7 | yes; but the comparison with the data was too generous (correction 3) |
| D-02: bond alternation (Fig. 2f) | about 70 and 35 nS | about 70, 33–40 nS | read from Fig. 2f | yes |
| B-06, D-01: Fe and Se values (Fig. 2e) | g0 0–2 nS; outer peaks 10–41 nS | same | read from Fig. 2e | yes |
| B-06: 43 against 84 pm | 43, 84 pm | 42.8, 84.0 pm | colour-bar ranges of Fig. 2g and 2a; 20.2 + 22.6 | yes; now called colour range |
| A-06: setpoint conductances | 2.67, 2 µS | same | 80 nA / 30 mV; 10 nA / 5 mV | yes |
| A-06: predicted g0 at 2.67 µS | about 0.13 µS, "within a factor of about two of the bond values" | 0.126 µS; bond values 25–70 nS are 1.8–5 times lower | 0.95/53.7 × 2.67² = 0.126 | value yes; comparison corrected |
| A-06: IC·RN, IC | 4.7 mV, 34 nA | 4.72 mV, 34.6 nA | 2Δ1Δ2/(Δ1+Δ2) = 2.46; K(k = 0.754) = 1.92; × 7.33 µS | yes |
| A-06: current peak and IC from kT = 0.1 meV | 0.1 nA, 4 nA | 0.099 nA, 4.4 nA | g0·Vp/2; IC² = 4e·kT·g0·Vp/ħ | yes |
| C-03: NbSe2 modulation | about 15%, ±13% | 15%, ±13% | 1 − 0.92²; (47−36)/(47+36) | yes |

## 3. Quotations

All 23 claim texts were matched against the paper's text: 21 exactly. A-06 and D-01 were not matched by the script and were checked by hand; both are verbatim (line breaks and hyphenation in the extraction). The 11 source quotations in `citations.json` were matched against the source texts (C-007 against the fetched abstract); all are verbatim.

## 4. Consistency

`claims.json` was built from the registry and the blocks by `build_claims.py`; no problems reported. Verdict, severity and confidence in the synthesis table agree with the blocks; the only change (D-03 confidence) was made in both.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 (Major) | Zeros locked to FeSe mirror lines, absent on NbSe2 with the same tip, cannot come from the tip or vacuum geometry; the outer peaks show tunnelling persists where g0 vanishes. | yes (B-06, synthesis I-1) | none; still Major: the FeSe maps shown are at one setpoint and "intrinsic" needs evidence not shown | — |
| D-01 (Major) | Fig. 4 and the mirror argument give zeros without any accidental cancellation of matrix elements. | yes: the argument is accepted (C-04); it does not test tunnelling effects by measurement | none; still Major | — |
| D-02 (Major) | Full gap plus mirror-enforced zeros selects B1g among the listed candidates, since A1g states transform trivially (main text, "Real-space Josephson interference"); Supplementary Fig. 4 reports robust nodal positions. | partly: the review said the exclusion of s states rests on Supplementary Fig. 5 alone | answered: D-02 block and synthesis now credit the symmetry argument; verdict and severity unchanged, because it does not address zeros of other origin, mixed states or the contrary published results | — |
| D-05 (Major) | The principle is established theory, and the calculations and NbSe2 control agree with the data. | yes (D-05, I-3) | none; still Major: headline claim of an established probe with no known-answer benchmark | — |
| D-03 (Contradicted, Minor; verdict checked) | "These probes" follows a sentence saying they are primarily sensitive to gap magnitude, so it means gap spectroscopy. | partly | verdict kept, because the sentence as written covers STM/S and phase-referenced QPI is an STM probe [C-006]; confidence lowered to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-003 quotation was not verbatim ("we show that" joined to a later clause) | trimmed to the verbatim passage | 04_references/ref_40.md, citations.json | C-01 | no |
| 2 | D-01 called the outer (Andreev) peaks a single-particle signal | "two-electron (Andreev) signal" | 03_scrutiny/group_D.md | D-01 | no |
| 3 | Toy estimate (4–7 nS on Fe sites) described as not excluded by Fig. 2f (1–5 nS) | stated as marginally compatible with Fig. 2f, less so with the Fe spectrum in Fig. 2e | group_D.md, 06_synthesis.md | D-02 | no |
| 4 | Exclusion of s states attributed to Supplementary Fig. 5 alone | main-text mirror argument credited; Supplementary Fig. 5 needed only for accidental near-zeros | group_D.md, 06_synthesis.md | D-02 | no |
| 5 | Predicted g0 said to be within a factor of two of the bond values | limited to the larger bond values | group_A.md | A-06 | no |
| 6 | D-03 confidence High, though it rests on a reading experts might weigh differently | Medium | group_D.md, 06_synthesis.md, claims.json | D-03 | no |
| 7 | 43 and 84 pm presented as corrugation | called topography colour range | 06_synthesis.md | B-06 | no |
| 8 | Citation verification recorded as partial although every source relied on was opened | all | 06_synthesis.md, run.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-007 was read as an abstract only and supports A-04 in part. The paper's refs. 43 and 44 and its background references were not opened; no verdict or finding of the review relies on them. Ad hoc checklist items P-22 and P-23 are the reviewer's judgement and cite no source.
