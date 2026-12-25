# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review folder, not the reasoning that produced them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error. The record lookup matched all seven records (C-001 to C-007). The quotations of C-005, C-006 and C-007 were found in the saved copies (C-005 and C-006 read by eye across two-column line breaks). C-001 to C-004 stay at metadata level and unverified. No Critical or Major finding and no Contradicted verdict rests on them as support. B-04 takes the 100 nm length from the paper's own text, not from [2] or [3].

Valid: C-005, C-006, C-007 (3 sources).

## 2. Numbers

A second pixel analysis was written for this phase (maps resampled to 84 detector pixels, or 42 for Fig. SM3; colour bar inverted; Table S1 sectors; mean of the two sectors). The far-field mean of the maps is within about 1 count of zero, so colour inversion does not bias the signed sums. The first reviewer's script was also rerun and gave the values the blocks quote. Values are in units of 10^3 unless stated.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, read values Figs. 3b, SM2b | 17.3, 8.6, 8.7; 15.2, 6.0 | 17.4, 8.6, 8.65; 15.2, 5.95 | read from rendered pages | yes |
| A-04, read values Figs. 4b, SM3b | 9.3, 1.75, 2.3; 9.2, 1.6 | 9.25, 1.8, 2.35; 9.2, 1.65 | read from rendered pages | yes |
| A-04, linearity | 8.7/15.2, 0.1/6.0, 7.55/9.2, 0.55/1.6 | same | I(H) - I(reference) | yes |
| A-04, Fig. 2b 310/430 K, positive; signed | 7.5/4.5; 4.4/-1.0 | 7.9/4.9; 4.9/-0.5 | second script | yes |
| A-04, Fig. 3b 50/2000 Oe | 17.0/8.3; 14.4/3.3 | 17.8/9.0; 15.4/4.1 | second script | yes, within 1 |
| A-04, Fig. SM2b 0/900 Oe | 14.7/5.6; 11.0/-0.8 | 15.1/5.9; 11.6/-0.2 | second script | yes |
| A-04, d in Figs. 3c, SM2c | within about 50 Å | largest gap about 35 Å | first script against plot | yes |
| A-04, 400 K (Figs. 5b, SM4b) | listed in the basis | not reproduced: Fig. 5b 0 Oe 18.0 against 15.0 plotted; SM4b 0 Oe 1.9 against 4.2 | second script, Table S1 sector | no; text corrected |
| B-01 | 4.4, 15.0, 11.2, 1.0 | same | first script | yes |
| B-03 | I falls about 40 % | 39 % | 1 - 11.1/18.3 | yes |
| B-04 | 0.0063 Å^-1; factors 2-2.4 and 4.4 | same | 2π/1000; 2000..2440/1000; 4400/1000 | yes |
| D-02 | 0.64, 0.31, 0.43, 0.22 | same | 5579/8674, 4424/14402, 3700/8674, 3120/14402 | yes |
| D-03 | factor 1.6; 9.4-11.1 | same | (6.25-0.25)/(4-0.25); 15.0/1.6, 17.7/1.6 | yes |
| E-01 | N = 0.81, 0.09-0.10; 2.1 and 0.25 kOe | 0.809, 0.104, 0.088; 2.09, 0.23-0.27 kOe | prism formula; 4πM = 4π × 24.6 × 8.35 | yes |
| F-02 | only one pair of six wave vectors can reach the detector | same | beam ∥ b, detector spans c and a*; hexagonal vectors in ab at 60° | yes |

Beamstop (D-01, D-05): in Figs. 4a and SM3a the bar maxima are about one pixel outside the blank square, with 30-50 % of the maximum in the pixel row between. In Fig. 5a the strips peak in the first unmasked pixel. The review had said the bars lie directly on the edges. E-01: the stated mass (121 mg) is about two thirds of a full prism of the stated size (about 190 mg), so the shape factors are approximate.

## 3. Quotations

All 31 claim texts were matched by script: 28 exact, 1 as words only (D-03, a page break), 2 not found (C-04, F-03, broken by a page number and typesetting). All three were checked by eye against the layout text and are verbatim. The block quotations of B-04, D-01, D-05 and F-02 are verbatim.

## 4. Consistency

No mismatch was found between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | A different normalization or ROI in the supplement | yes (p. 14 says they are unchanged) | none | — |
| B-04 | "Comparable" means the same mesoscale order, and the paper says d is not a period (pp. 6, 9, 13) | partly; the Conclusions repeat the comparison | none (judgement call; Major and Minor are both arguable) | — |
| D-01 | The bars peak clear of the mask, taper along Qx and vanish with field | no | text corrected; verdict kept, since penumbra is not excluded | — |
| D-03 | "Weaker response" means weaker field response | yes in part; the sentence lists field dependence separately | none | — |
| D-05 | Same geometry at 400 K gives no vertical bars, so geometry alone does not make them (Figs. 4a, 5a) | no | verdict lowered to Partially Supported; severity kept | p. 7, Figs. 4a and 5a: answers the instrument-only origin, not mask shaping of the line |
| E-01 | The claim says "likely" and "field geometry", and that neither variable can be isolated (p. 7) | yes | none; shape is not named anywhere | — |
| E-04 | The paper says the morphology is not uniquely identified (Abstract) | yes | none | — |
| F-02 | The claim is limited to the explored geometry (p. 9), chosen with reference to L-TEM (p. 3) | yes; the imaging orientations are unverified | none; the limit on c-axis tubes holds whatever the imaging used | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 table set a 0 Oe plotted value against a 50 Oe map | Row now uses 50 Oe (17.2) | group_A | A-04 | no |
| 2 | Positive-only reproduction was not limited to the panels where it works | Limited to Figs. 2b, 3b, 4b, SM2b, SM3b; 400 K linearity row added; D-06 wording on SM4b fixed | group_A, group_D, 05, 06 | A-04, D-06 | no |
| 3 | Bars said to lie directly on the mask edges | Pixel profile stated; penumbra named as the open alternative | group_D, 05, 06 | D-01 | no |
| 4 | 400 K data said not to exclude a geometric origin at all | They exclude a sample-independent one, not mask shaping | group_D, 05, 06 | D-05 | yes: Unsupported to Partially Supported |
| 5 | d range given as 230-440 nm, and 4350-4400 Å for the 310 K scan | 200-440 nm; 4330-4400 Å up to 900 Oe | group_B, 06 | B-04 | no |
| 6 | Limits of the reconstruction and of the demagnetization estimate missing | Added; same-sector 400 K comparison added to D-03 | group_D, group_E, 06, citations | D-03, E-01 | no |

No source was marked as an error, so no sweep for removed sources was needed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 (standard SANS selection rule and lattice-search practice; E-02, F-02, methods), C-002 and C-003 (imaging periods, temperatures and orientations; B-04, E-04, E-05, G-01), C-004 (MOKE observations; E-04, E-05).
