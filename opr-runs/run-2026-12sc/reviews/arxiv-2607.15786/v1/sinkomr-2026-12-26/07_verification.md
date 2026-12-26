# Verification log

Done in a fresh context: yes
Web access: yes (no new fetch was needed; sources were checked in the copies downloaded in this run, and the DOI records were looked up again)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error or could not be opened.

Valid: C-001 to C-008 (8 sources). All eight records match on the identifier lookup. The recorded quotations were found in the downloaded preprints. C-001, C-002, C-006 and C-007 were read again in the passages the findings use; for C-003, C-004, C-005 and C-008 the quotation was matched only. Published versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | periods about 130 µA (T), 160 µA (B) | 129.2–130.6; 159.6–165.6 µA | fit script rerun; minima spacing checked by eye on rendered Figs. 2c, 3d, 4b, 4e | yes; wording on device B corrected |
| B-03 | (max−min)/max = 0.11, 0.75, 0.97; Eq. (1) = 0.06, 0.60, 0.94 | 0.107, 0.751, 0.968; 0.056, 0.601, 0.939 | from the plotted points; Eq. (1) read from the paper | yes |
| A-06 | 3.4 and 1.0 × 10⁻¹⁵ Wb | 3.41 and 1.00 × 10⁻¹⁵ Wb | 2×10⁻⁷ × 150×10⁻⁶ × 65×10⁻⁶ × ln 5.75; same with 9.5×10⁻⁶ × ln 33.5 | yes |
| D-02 | 37% grey; regression R² 0.48, sign 76% | 36.7%; 0.478, 0.76 in the window; 0.094, 0.64 over all measured pixels | map script rerun; colour scales and axis ranges checked on the rendered figure | yes, but the all-pixel values had been left out |
| D-02 | cut at V_L = −2.1555 V as a two-flank pattern | ratio returns to 0.98–0.99 beyond the crest; valley between the ridges about 1.1 | further cuts and region averages of the same maps | no: statement rewritten |
| D-03 | sine terms below 0.09; reversal values | same | row-by-row fit rerun | yes |
| B-02 | one point at 1.16 in Fig. S3b | 1.162 at 14.142 V | extraction rerun, axis ticks checked | yes |
| E-01 | 0 of 2025, 0 of 2025, 10 of 2019 points differ | same | model script rerun | yes |
| E-03 | charge axis offset by U | two-electron region −U < ε < 0 in the diagonalization, 0 to U in Fig. 4f | script rerun and figure | yes |
| A-04 | L_J = 33 nH, about 270 L_g | 32.9 nH, 274 | φ0 / 10 nA | yes |
| A-02, D-04 | Fig. S1a matches ref [45] Fig. 3c | pixel correlation 0.994 (0.978 after removing the bias trend), −27.27 to −26.73 V | both panels rendered and resampled on one grid | yes; "probably the same device" strengthened, window range corrected |

## 3. Quotations

All 26 claim texts were matched against the paper's text by script: 25 exact, 1 (E-04) as words only because of the Γ subscripts. No claim text is missing or mislocated in the passages checked.

## 4. Consistency

`claims.json` was rebuilt from the registry and the verdict blocks. The verdicts and severities of B-04 and D-03 were changed in the blocks, the synthesis table and `claims.json` together. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 | Phase diffusion (Supp. II) makes conductance rise monotonically with Ic, so the sign survives, and the flux periodicity shows superconducting origin | partly | reply added to the block; Major kept: that the model applies is not shown, and the device-T parity result rests on this signal | — |
| D-02 | Fig. 4c: positive throughout inside the ridge pair, including the conductance valley, negative outside; a rigid shift gives nothing in a valley | no | finding rewritten to credit this; Major kept: one window for "throughout", charge states not independently identified, a change of ridge separation gives the same map | — |
| D-04 | The text says "attributed"; the model reproduces the alternation; ref [45] reports 17 mV oscillations that could reflect residual charging | partly | reply added; verdict and severity kept: no charge information at the gates used | — |
| D-05 | 0 and π states are usually assigned from a stability diagram, and the sign changes at its ridges | no | reply added; Major kept: the diagram is the zero-bias signal itself, device B adds no parity information | — |
| D-06 | Exterior configurations differing in both dots' parity share a sign, so total parity, not one dot's, sets it | no: the review had said only one kind of boundary was examined | that statement removed; test now credited; verdict and Major kept because it depends on D-05 and the exterior signal is weak on one side | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Device-T data described as following the two flanks of one resonance; one cut quoted without its return below 1; regression quoted for the favourable window only | Rewritten with interior, valley and exterior values and both regression results | group_D, 05, 06 | D-02, D-05 | no |
| 2 | Said that total parity was not distinguished from one dot's parity | Removed; the window's test of this is described | group_D, 06 | D-06 | no |
| 3 | B-04 judged Supported although its "same flux periodicity" clause fails (A-05) | Partially Supported, Minor, blocked by A-05 | group_B, 06, claims.json | B-04 | yes: Supported → Partially Supported |
| 4 | D-03 lowered for a continuous signed amplitude, although the fitted phase is only 0 or π | Supported | group_D, 06, claims.json | D-03 | yes: Partially Supported → Supported |
| 5 | Fig. S1a match given as the whole −27.3 to −26.3 V range and as a likely match | Overlap range stated, match measured; 17 mV oscillations of ref [45] added | group_A, group_D, 04/ref_45, 06, citations.json | A-02, D-04 | no |
| 6 | "Nor most of the device B values" overstated the A-05 mismatch for device B | Device B values given as at or just above the upper edge | group_A | A-05 | no |
| 7 | Source of v_F not given; quoted flux uncertainty described loosely | Stated | group_A | A-03, A-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as arXiv preprints.
