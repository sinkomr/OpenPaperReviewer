# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Record lookup: C-001 to C-007 match; C-008 found by identifier. The quotations of C-001 to C-007 were matched mechanically in the arXiv copies, and the statements attached to them were checked against the passages. C-008 ([23], cited only for its title) was added in this phase.

The paper's references [14], [19–22], [24], [25] and [27] are named in the files only as items of the paper that were not opened or not rechecked. No verdict rests on their content, and they have no citation entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, B-06, I-2: linear fits | 41.0, 30.0, 26.1, 24.4, 19.3, 12.4, 8.2 µeV | 41.4, 30.1, 25.9, 24.4, 19.3, 12.3, 8.2 | 91 ring markers located in a 900 dpi rendering of p. 7, axes from ticks and frames, least squares A·exp(−B/T) | yes |
| B-04, I-2: ln I, I > 1 pA | 46, 33, 33, 31, 21, 13, 17 µeV | 45.7, 33.2, 32.9, 30.3, 21.1, 12.7, 17.0 | same points | yes |
| B-04, I-2: ln I, I > 0.2 pA | 50, 41, 43, 36, 36, 25, 17 µeV | 49.9, 41.6, 41.3, 37.4, 31.9, 19.2, 17.0 | same points | partly: 40–60 µV depend on near-zero markers |
| B-07, I-2: straight-line threshold | 86; 96; 111 µV | 86; 96; 102 | linear fit of E(V) | partly; range stated |
| B-07: charge-e fit to Fig. 3(c) | 102 µV | 102 | least squares, Eqs. (15), (16) | yes |
| E-03: curve above data | 2–37 % | 2–37 % (linear fits); −29 to +22 % (noise-weighted) | Eq. (15) at 113 µV | yes; qualification added |
| I-1: clean thresholds | 158, 113 µV; 60 µeV | 160, 113, 60 | 2√(λ/Cg); √(2λ/Cg); 0.527 eṼth | yes |
| A-03, I-1: sensitivity | 82–144 µV; about 60–200 µV | 82–144; 58–203 | λ from Eq. (1) scaled with EC; Cg^-1/2 | yes |
| E-01: baselines | 177, 354 µV | 177, 354; 225 with C for C⋆ in Eq. (9) | C = 4.1 fF, Cg = 50 aF | yes |
| C-05 | 1.8, 4.8 | 1.82, 4.81 | 158/87, 202/42 | yes |
| C-06 | 0.50, 0.48 | 0.50, 0.48 | 43.3/86; 42/87 | yes |
| D-02, D-03 | 376 µV, 78 µeV, 3.8 σ | 376, 78, 3.8 | ω⋆ = 18 µeV, ℓ⋆ = 87; (382 − 87)/78 | yes |
| D-05 | 3.9×10^-7; 6.7×10^-6; about 162 mK | same | δ = 1/νV = 1.9 neV; x = √(2πkT/Δ)·e^(−Δ/kT) | yes |
| E-04 | 0.17 pA; prefactor about 180 pA | 0.17; about 175 | δ/eR; 6 pA × e^(0.48×7) | yes |
| 00_extraction: hidden fit report | B = 0.348 ± 0.050 K | present in the page 7 text layer | pdftotext | yes |

## 3. Quotations

All 30 claim texts were compared with the paper mechanically: 15 exact, 11 as words only (numbers or symbols differ in the text layer), 4 not found (B-04, C-01, C-02, C-04). The four were checked by hand against the layout text. B-04 is verbatim. C-01, C-02 and C-04 had lost the extent of a square root and were corrected (none belongs to a Critical or Major finding). Of the 11 words-only matches, those of the Major findings (A-03, B-07, E-01, E-02) and of B-06 agree with the paper.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated to match the changes below; no other difference was found in the changed rows.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Thermometry is an established method and gives EC directly | yes: no data or uncertainty, exponential sensitivity | none | — |
| A-05 | Cg follows a cited formula and is given as an estimate | yes: the comparison uses it without an error | none | — |
| B-04 | Linear-scale fitting is right for additive noise, and all data and fits are shown (Fig. S1) | partly | answered with evidence: noise-weighted refits added; confidence Medium. Severity kept: activation is poorly defined at 60–70 µV, which feeds the threshold extrapolation | — |
| B-06 | The 10 µV fit is good and the value is used only in order-of-magnitude comparisons | partly | severity lowered Major → Minor; confidence Medium | p. 2, Fig. 3(b) and Fig. S1(a) show a well-defined fit; p. 4 compares it as "approximately by a factor of 4" and p. 6 as well below the pair-breaking energy. Both survive 40–50 µeV; what is missing is an uncertainty |
| B-07 | The paper gives ranges: 60–90 µV (p. 2), 90–110 µV (p. 5) | partly | answered in the block; severity kept, since the comparison and conclusion use 87 µV and the claim is a headline one; confidence Medium | — |
| E-01 | The 177 µV figure is a single-charge estimate; for Cooper pairs fluctuations give a factor of 2.2 | yes | answered with evidence (1.4 alternative added); none | — |
| E-02 | The abstract says the comparison "points to" the suppression, not that the dependence was measured | yes | none | — |
| E-03 | A parameter-free 30–40 % match is good for an exponential quantity; disorder is unknown (p. 4) | partly | answered in the block; noise-weighted refits added; verdict and severity kept, confidence Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Square roots garbled in three claim texts | restored | 02, claims.json | C-01, C-02, C-04 | no |
| 2 | ln I refit results presented as one-directional; 111 µV depends on the reading of near-zero points | second extraction and noise-weighted, offset and window variants added; range 70–110 µV | 00, group_B, group_C, group_E, 05, 06 | B-04, B-06, B-07, C-05, C-06, E-03 | no |
| 3 | B-06 rated Major for a missing uncertainty | Minor | group_B, 06, claims.json | B-06 | severity Major → Minor |
| 4 | Confidence High on judgements about fit weighting | Medium | group_B, group_C, group_E, 06, claims.json | B-04, B-06, B-07, C-06, E-03 | confidence only |
| 5 | [9] described as using an area-based value as a cross-check; it obtains C from area | reworded | group_A | A-03 | no |
| 6 | EC and Cg errors read as if measured | marked as assumed | 06 | A-03, A-05 | no |
| 7 | [23] record cited without a citation entry | C-008 added | citations.json, 06 | none | no |
| 8 | Unit error in the Fig. 4 legend (mV for µV) not reported | added as cosmetic point | 06 | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as arXiv copies or, for C-008, as record and abstract.
