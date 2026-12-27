# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Song et al. 2024 [28] | full_text | error | other (quotation not verbatim) | patched: source sentence quoted; status corrected; A-02, B-07, D-04 unchanged |

Valid: C-001 to C-005, C-007 to C-011 (10 sources). The record check matched all 11 (C-007 and C-009 titles compared by hand: they agree). Quotations were matched against the texts read in this run; C-002 against the abstract fetched again from Semantic Scholar. No paper reference that a finding rests on lacks an entry. Refs. [23], [38], [39], [41], [42] are mentioned as not opened and no finding rests on their content.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 0 T Ey / Ex maxima | 212° / 111° | 211.5° / 110.2° | point coordinates from the PDF's vector paths (checked against a 300 dpi render), least squares with offset, sin, cos; legend markers excluded | yes (Ex now 110°) |
| D-01 phase difference | about 101° | 101.3° | 211.5 − 110.2 | yes |
| D-03 M, S, gS at 0 T | 1.45, −0.85, −0.42 | 1.42, −0.87, −0.46 | same fit | yes, within digitisation |
| D-03, I-1 7 T Ey term and residual | S ≈ −0.75; rms 0.53 → 0.12 | S = −0.42; rms 0.39 → 0.25 | fit a + b·abs(cos φ) with and without S sin φ, 49 points | no, corrected |
| D-03 7 T Ex cos φ part | −0.65 | −0.40 | fit of 1, sin 2φ, cos 2φ, cos φ, sin φ | no, corrected |
| D-02 7 T phases | within 2° | Ey 0.5°, Ex 1.6° | phase-free fits | yes |
| B-07 demagnetization field | 40–2000 V/m | 40–2000 V/m | M = 0.042 × 6 μB / 109.9 Å³ = 21 kA/m; μ0 d ΔM/(2Δt), d = 30 nm | yes |
| B-07 Nernst field | 0.4–80 kV/m | about 0.25–50 kV/m (L = 22 nm), 0.3–70 (L = 30 nm) | Z0 α ΔT/L · L_sheet/(1 + 3.1 + Z0σd) | order of magnitude; formula now stated, range given as about 0.3–70 |
| Extraction, Fig. 3b minima | −0.7 near 80°, +0.3 near 270° | −0.9 near 90°, −0.1 near 270° | point coordinates | no, corrected |
| B-05 | 0.26 | 0.256 | exp(−30/22) | yes |
| C-01 remanence | 34% | 33.7% | 1.5/4.45 | yes |
| C-02 high-field rise | 22% | 21% | (4.45 − 3.5)/4.45 | corrected |
| E-02 | 24%, 16% | 24.2%, 16.2% | 2.15/8.9; 0.95/5.85 | yes |
| A-04 peak angles | 38.5°, 82° | 38.5°, 82.4° | D019 d spacings, Cu Kα | yes |

## 3. Quotations

All 34 claim texts were run through the claim check: 22 exact, 9 as words only (numbers or symbols), 3 not found (A-03, A-05, B-08). The three were compared by hand: verbatim, differing only by line-break hyphens ("photondrag", "fieldindependent", "fieldreversal"). Locations of the Major claims were checked and are right.

## 4. Consistency

No difference in verdict or severity between blocks, synthesis table and `claims.json`. Confidence changes of section 5 were applied to all three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | The crystal-locked Eeven is already reported and explains departures from Eq. (1) | partly | kept Major; wording narrowed (one common term is only partly consistent between 0 and 7 T) | — (p. 3 names Eeven but the 0 T analysis and the conclusion do not use it) |
| D-04 | Transport studies show these responses follow the octupole, not the moment (p. 4, [9, 10, 28]) | no | answered for a moment-driven current; demagnetization remains; kept Major, confidence High → Medium | — |
| D-05 | Readout works at φ = 0 and the vector can be calibrated | yes for φ = 0 | none; Major (the vector claim at zero field needs narrowing) | — |
| B-07 | A moment of about 1% of a ferromagnet's makes dipole radiation negligible, with [38, 39] | partly (estimate) | kept Major: plausible but not shown; no moment or estimate in the paper | — |
| B-08 | Demagnetization is excluded by magnitude, not by symmetry (p. 2) | partly | acknowledged in block; kept Major (the abstract says symmetries identify the current); confidence High → Medium | — |
| C-04 | Strong anisotropy confines the octupole and the hard-axis waveform differs from the easy-plane one (p. 3) | yes | none; kept Major | — |
| E-06 | The demonstration rests on all four figures together | yes | none; Major | — |

No verdict or severity changed. Blocked-by lines added: B-08 and D-04 (B-07), D-05 (D-03), E-06 (B-08, D-05).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 7 T fit values and residuals in D-03 and I-1 | recomputed; consistency between 0 and 7 T stated as partial | group_D, 06 | D-03, D-05 | no |
| 2 | "Accounts for the 0 T shifts" without saying it does so by construction | stated; cause labelled a hypothesis | group_D, 06 | D-03 | no |
| 3 | Ex maximum 111°, shift 21° | 110°, 20° | group_D, 05, 06 | D-03 | no |
| 4 | Fig. 3b minima in the extraction | corrected | 00 | none | no |
| 5 | Nernst estimate formula and range | formula stated, range 0.3–70 kV/m | group_B | B-07 | no |
| 6 | C-02 percentage | 21% | group_C | C-02 | no |
| 7 | Non-verbatim quotation for C-006 | replaced | citations.json, ref_28, 06 | A-02, B-07, D-04 | no |
| 8 | Confidence of B-08 and D-04 rests on judgement | High → Medium | group_B, group_D, 06 | B-08, D-04 | no |
| 9 | Verification marked partial although every source relied on was opened | all | 06, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those relied on. [22] was read as an abstract only (A-03, E-07); several others as arXiv or accepted-manuscript versions. The anomalous Nernst coefficient in the B-07 estimate is recalled, not sourced, and is marked as such.
