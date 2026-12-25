# Verification log

Done in a fresh context: yes
Web access: yes (patents.google.com blocked by the network settings)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | US patent 12367412 | none | could not open | - | kept as unverified; no finding or statement relies on it |

Valid: C-001 to C-013 (13 sources). Records matched by `verify_citations.py`; no registry notice reported. Quotations found in the OpenAlex abstract (C-002 to C-006, C-008 to C-011, C-013) or the preprint text (C-001, C-007, C-012). One attribution was tightened: the E-08 block said the earlier all-Nb work [C-006] reports sweeping near the Nb Tc; its abstract does not say so (correction 4).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-4 | offset 1.4-1.5 K | 1.2-1.5 K | plotted minus imaged sweep end points: 1.48/1.28 (6.32 mA), 1.45/1.33 (5.42), 1.42/1.28 (4.51), 1.38/1.28 (3.61), 1.37/1.23 (2.71) K | no, corrected |
| C-06 | about 2 flux quanta | 2.1 | 1.1e-6 T x 77e-6 m x 50e-6 m / 2.07e-15 Wb | yes |
| C-06 | 7-15 vortices need 4-8 µT | 3.7-8.0 µT | N x 2.07e-15 / 3.85e-9 | yes |
| A-04 | J_GL 1.15e10 A/m2, ratio 0.12 | 1.15e10, 0.121 | Phi0/(3 sqrt3 pi mu0 lambda^2 xi); 1.4e9/1.15e10 | yes |
| Methods topic 5 | Pearl length 37.7 µm | 37.7 µm | 2 x (868 nm)^2 / 40 nm (lambda(T) taken from the paper) | yes |
| C-02 | 55 µm against 90 µm | same | 4x10+3x5; 4x15+3x10 | yes |
| D-05 | 0.16-0.20 of 0.5 G | 0.16-0.20 | 8/50, 10/50 | yes |
| E-06 | 8 low, 4 high | 8, 4 | Fig. S19 at 300 dpi: high in resets 1, 5, 10, 11 | yes |
| E-02, E-03 | margin windows of series 1, 2, 4 | as stated | Fig. S18 at 300 dpi | yes |
| D-02, D-03 | zero from -10 to +8 µT; up to 36 and 11 | same | Fig. 6b at 400 dpi | yes |
| D-05 | Sample A zero from -1.8 to +2.3 µT | same | Fig. S13 at 300 dpi | yes |

## 3. Quotations

All 38 claim texts were matched by `build_claims.py`: 34 exact, 2 as words only (A-05, C-01; symbols, checked by hand), 2 not found (C-08, F-04). Both were checked against the text: C-08 differs only by a line break inside "high-temperature", F-04 only by the extracted form of the symbols. The paper quotations in the E-03, E-06 and E-07 blocks were also checked.

## 4. Consistency

Before the changes below, blocks and synthesis table agreed; `claims.json` was built from the blocks. The synthesis gave citation verification as partial before Phase 7.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The NbN plane is largely unpatterned, so mobility is higher than in patterned Nb | yes: asserted, not measured | none | - |
| A-05 | The plots are self-consistent and the text claims only a lower-bound criterion | yes: the image labels would put the thresholds above the band | none | - |
| B-05 | Fig. 6b applies one setting to many new configurations and clears all of them in range | no | verdict raised to Supported | Results p. 12, Fig. 6b (and Fig. S13): repeated cooldowns at one setting give zero; the claim is about control of vortices, not circuit margins |
| C-03 | "Zero or nearly zero": the excluded features are scratch sites, and the images show the windows empty | no | verdict raised to Supported | Fig. 4 caption; Figs. S8, S9: one fixed site in otherwise empty boxes, so the count is nearly zero even if it is included |
| C-05 | A labelling or calibration slip in the supplement; the main figures share one scale | partly | none: absolute temperature sets the operating point and the sign of the model comparison (A-05), and no passage says which scale is right | - |
| D-05 | "About a fifth" is what Fig. 6b shows for an 80 µm span | partly | severity lowered to Minor | Results p. 11-12, Fig. 6b: the measured interval is stated; correcting it to about 0.16-0.20 on one region leaves the clearing conclusion (D-01) standing |
| E-02, E-03, E-04 | Series 2 ends in a window also seen in shielded resets; the text says "generally improves" | partly | none; sentence added that the low window is not the recovery reported | - |
| E-05 | Series 3 and 4 show suppression then recovery as predicted | yes: series 2 does not repeat and no flux was imaged | none | - |
| E-06 | The paper itself reports the bimodal I_main (S5.2), and I_out and amplitude are repeatable | yes | none: the stated limitation is ignored where margins are called comparable to the shielded ones (p. 17) | - |
| E-07 | The pulses themselves heat the circuit above the Nb Tc | yes: no thermometry or estimate | none | - |
| E-08 | Sample C was pulsed at 9.2 K, above the Nb Tc | yes | none | - |
| F-07 | Only "a pathway toward" is claimed | partly: no quantum-device test and circuit results not repeatable | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 said no setting is repeated; Fig. 6b repeats one setting over many cooldowns | block rewritten | group_B, 05, 06 | B-05 | yes: Partially Supported / Major to Supported / none |
| 2 | C-03 did not use the image series that answer the exclusion objection | block rewritten; kept as a minor note | group_C, 05, 06 | C-03 | yes: Partially Supported / Major to Supported / none |
| 3 | D-05 rated Major for a narrowing that leaves conclusions standing | severity Minor; moved to section 4 | group_D, 06 | D-05 | severity only |
| 4 | E-08 attributed "near their Tc" to C-006 | removed from the attribution | group_E | E-08 | no |
| 5 | Temperature offset given as 1.4-1.5 K; 5.42 mA cleared range 8.7-9.4 K | 1.2-1.5 K (about 1.3); 8.5-9.4 K | group_A, group_C, 05, 06 | A-05, C-05 | no |
| 6 | E-02 did not say that series 2 ends in a shielded state | sentence added | group_E, 06 | E-02 | no |
| 7 | Synthesis Major findings renumbered after 1-3; source statuses and limits updated; verification line stays partial | edited | 06 | - | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial (the validator counts C-014 as an unverified source, although nothing rests on it).
Sources still unverified and the statements that rest on them: C-014 (patent), on which no statement rests.
