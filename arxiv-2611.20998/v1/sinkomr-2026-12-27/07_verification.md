# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the source texts, not the reasoning behind the review)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source is in error. Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

- Records: `verify_citations.py` on `citations.json` gave 9 matches.
- Quotations: found mechanically in the copies read for C-001, C-002, C-003, C-004, C-006, C-008; C-005 and C-009 checked by hand (two-column text). All are arXiv versions; published versions were not opened.
- C-007: the recorded quotation is in the source's introduction and may summarise earlier work. It was replaced by the source's own statement ("a hopping mechanism dominates the conduction as we will show below") in `citations.json` and `04_references/ref_33.md`.
- The correction notice on reference [37] comes from the Phase 1 record check of the paper's reference list; it supports no verdict and the notice was not read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1 | n_s = 1.85e15 m^-2 | 1.848e15 | 4 / (0.866 × (50 nm)^2) | yes |
| C-04, I-1 | 0.125 V per miniband | 0.125 | 1.848e15 × 1.602e-19 / 2.36e-3 | yes |
| C-04 | peaks at 0.7 to 3.3 n_s | 0.72 to 3.3 | 0.09/0.125, 0.41/0.125; IS3 1.8 to 2.6 (positions read from Fig. S5b) | yes |
| C-04 | separation grows with V_SL | 0.09 to about 0.4 V; 0.45 V in Fig. 2c at 4 V | IS2 to central peak; Fig. 2c peaks near -4.2 and -3.75 V | yes |
| C-05 | period about 65 to 29 nm | 59 (at 0.09 V) to 28 nm (at 0.41 V) | L = sqrt(8 / (√3 n)); lowest-V_SL points scatter up to 65 nm in Fig. S5c | yes |
| B-03 | 70.6 meV/V | 70.6 | ħ²π(c/e)/m*, c = 2.36e-3, m* = 0.05 m_e; six marked values give 70.63 to 70.65 | yes |
| B-04 | point I at -2.0 n_s | -2.0 | -0.25/0.125 | yes |
| B-04 | central gap in Fig. S30 I is neutrality | gap about 24 meV | interlayer term 64.6 × (1-2α) × (V_TG - V_SL), with V_TG about -2.25 V, gives 27 meV | yes |
| B-01 | 64.6 and 4.54 meV/V become about 32 and 2.3 | 32.3, 2.27 | halve for fourfold degeneracy | yes |
| I-4 | Fig. S5d consistent with fourfold | 14.5 meV at 0.41 V (fourfold), 29 (twofold) | S5d shows about 13 meV | yes |
| D-06 | α = 0.51 gives a fifth | 0.2 | (1-1.02)/(1-1.10) | yes |
| D-03 | exp(Δ/2k_BT) changes fivefold, 75 to 130 K | 5.1 | Δ = 50 meV | yes |
| A-04 | 72% | 0.72 | 1.13/1.56 | yes |
| C-04 alternative | contrast about 0.29 V of top gate per volt | 0.29 | 0.86e16 / 1.475e16 / 2 | yes |
| F-07 | ratios about 1 : 3 : 6 | 1 : 3.0 : 6.2 | 0.36, 1.07, 2.2 V from Fig. S25 | yes |

## 3. Quotations

All 38 claim texts were matched by `build_claims.py`: 34 exactly. B-05, C-07, D-03 and D-06 were not matched because of line-break hyphenation and symbols; each was compared by hand and is verbatim. Quotations from the paper inside the Critical and Major blocks ("self-consistently updated", "yields a gap consistent with experimental estimates", p. 33) are verbatim and correctly located.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. Group summaries D and E were recounted after the verdict changes. The synthesis table, headline table and problem list were updated to match. Final counts: 18 Supported, 8 Partially Supported, 6 Contradicted, 5 Unsupported, 1 Cannot Evaluate; 3 Critical, 7 Major, 10 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | V_TG - V_D need not measure density from neutrality, since V_D moves with V_SL and the patterned region has two densities | no | answered with evidence: the peak separation at fixed V_SL is a density difference independent of V_D, and it grows continuously; gap widths move peaks by only tens of mV | — |
| G-03 | D4 has stationary peaks, so minibands are realized there | yes, in F-07 and I-1 | none | — |
| B-04 | Only qualitative agreement is claimed (p. 3; SI II.C), and the electron-hole asymmetry and its reversal do not depend on µ | partly | answered: matching the asymmetry to IS2 and IS3 presupposes C-04; "every gap a vertical line" softened to near fixed density within tens of mV | — |
| B-03 | µ was recomputed for each gate pair, and does depend on V_SL through V_D | partly | wording corrected: µ is equal at equal V_TG - V_D; verdict kept, since nothing is self-consistent with the bands | — |
| B-01 | The density of states is called approximate and α is tuned anyway | partly | none: a factor of two is not covered by that wording and it halves every plotted potential | — |
| C-05 | "Effective period" is loose wording for an electrostatic shift of peak positions | yes | none | — |
| C-06 | The dispersion is plainly visible | yes | blocked-by C-04 added | — |
| D-06 | The paper claims only order-of-magnitude, qualitative agreement and says α was chosen to match and values are window-sensitive | no | verdict lowered to Partially Supported; severity Critical to Major | SI p. 33 (α chosen to match), SI I.C (order-of-magnitude), SI II.C (qualitative). The narrower statement, agreement of scale with a chosen α, stands, so the headline claim is narrowed rather than lost |
| D-03 | The abstract claims activation only; window sensitivity of the values is stated | no | verdict lowered to Supported (severity Major to none) | p. 4 and SI I.B with Fig. S10: activation is seen at high T; the values are judged in D-04 |
| A-04 | The graphite shields the back gate outside the holes, so there are two knobs; cross-talk can be compensated | no | severity Major to Minor | p. 5, Fig. S17 and SI p. 27: V_BG acts through the holes, so the regional fields can be set separately; only quantification and range are missing |
| E-03 | IS1 and IS2 are both thermally activated, so multiple gaps are established even if Hall alone does not show it | no | verdict Unsupported to Partially Supported; severity Major to Minor | Figs. S7, S8 (SI I.B): two activated states; miniband origin is judged in C-04 |
| F-05 | Gate combinations visibly change the potential and the transport (Fig. 4, S13, S17, S23) | yes | none | — |
| F-06 | Three gates give one more knob than dual-gated devices (Table S2) | yes | severity Major to Minor | Table S2 and SI p. 27: the extra knob is real; dropping "precisely" and "superior" leaves every result standing |
| F-07 | D4 peaks do not move, unlike what inhomogeneity would give | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | µ described as having no dependence on V_SL; "-70.6 meV/V" sign | Equal at equal V_TG - V_D; 70.6 meV/V | group_B, synthesis | B-03 | no |
| 2 | "every gap would be a vertical line" overstated | Near fixed density, within gap width/e | group_B, synthesis | B-04 | no |
| 3 | Separation argument and neutrality identification missing | Added | group_B, group_C, synthesis | B-04, C-04 | no |
| 4 | D-06 judged Unsupported, Critical | Partially Supported, Major, Medium confidence | group_D, synthesis | D-06 | yes |
| 5 | D-03 penalised for a caveat the paper states | Supported; window note moved to D-04's minor point | group_D, synthesis | D-03 | yes |
| 6 | E-03 ignored the activation evidence | Partially Supported, Minor | group_E, synthesis | E-03 | yes |
| 7 | A-04 and F-06 rated above what their effect on conclusions warrants | Minor; A-04 reasoning rewritten | group_A, group_F, synthesis | A-04, F-06 | no |
| 8 | Figure caption did not describe the panel shown | "panel a and panel I" | synthesis | — | no |
| 9 | Plain-language summary said the computer calculation has a counting error | Reworded | synthesis | — | no |
| 10 | C-007 quotation possibly summarised other work | Replaced | citations.json, ref_33 | D-02 | no |
| 11 | Blocked-by missing | Added to C-06 and G-03 | group_C, group_G | C-06, G-03 | no |

Final sweep: no source is marked as an error, so no phase file relies on one.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: preprint versions only, relevant passages; plot values are read from the PDF; the model code was not seen.
