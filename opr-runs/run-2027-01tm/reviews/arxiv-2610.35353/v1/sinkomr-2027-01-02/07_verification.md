# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 11 of 11 match. Each recorded quotation was found in the downloaded copy of its source. Passages behind the Major findings were reread in C-001, C-005, C-006 and C-007, and the statements attributed to C-002, C-003, C-011 and C-004 were spot-checked in the same copies.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source is in error or could not be opened. Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources). The supporting quotation of C-004 was replaced by the parameter statement, which is what the review uses it for. The Schrunk correction notice (C-003) was not examined; no verdict rests on the corrected content.

One statement in Appendix C of the synthesis rested on a web search summary with no opened source and no citations entry. It was removed (section 6, item 4).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1 | 5 meV, 2.5 uncertainties; ratio 1.4 | 5; 2.5; 1.42 | 17 − 12; 5/2; 17/12 | yes |
| D-04, I-1 | computed gap about 30 meV from measured | about 33 meV | Fig. S10c gap near −0.24 eV; Fig. S9 midpoint (−0.282 − 0.265)/2 = −0.2735 | yes |
| D-02, I-1 | peak FWHM about 18 meV | about 18–20 meV | Fig. S9 viewed | yes |
| B-04 | about seven times 2.5 meV | 7.2 | 18/2.5 | yes |
| F-02, I-3 | 83 meV, a third smaller than 125 | 0.66 of 125 | 83/125; Fig. S5c viewed, unequal widths | yes |
| G-03 | 17 meV = 197 K; 21 K = 1.8 meV | 197 K; 1.81 meV | 17/0.08617; 21 × 0.08617 | yes |
| E-07 | 0.6 langmuir | 0.58 L | 4×10⁻¹¹ Torr × 14 400 s / 10⁻⁶ | yes |
| D-05 | 125/17 = 7.4 | 7.35 | 125/17 | yes |
| E-03 | 0.326, 0.347, 0.366 within 0.32 ± 0.06 | interval 0.26–0.38 | values found in C-011 | yes |

## 3. Quotations

All 36 claim texts were matched against `paper_raw.txt`: 32 exact, 4 as words only, 0 not found. The four (A-02, A-03, B-04, D-06) were checked by hand and their numbers agree (50 meV, [10, 20]; ∼80 meV; ∼15 meV; 17 nm and 2-4 nm, where the text extraction drops the dash). Quotations inside blocks behind Major findings were compared by reading.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. No difference between blocks, synthesis table and `claims.json` before corrections; D-04 and G-03 confidence were then changed in all three. `00_extraction.md` section 7 lists the bulk-band reassignment and the QAHE suggestion among headline claims, while the registry marks F-02 and G-03 as not headline (neither is in the abstract). The registry was left as it is; both are Major under either flag.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Spin map (Fig. 3h) and spin calculations cover Γ̄ and identify the surface branches | partly; the review wrongly said spin data were not taken at Γ̄ | wording corrected and answered | — |
| D-02 | Three cleaves agree; 15 K spectra (Fig. 5f) show the same spacing | in the block, not the synthesis | added to I-1; no change of verdict | — |
| D-04 | 5 meV is close agreement for a meV-scale calculated gap | no | answered; confidence High to Medium (a judgement experts may weigh differently) | — |
| E-04 | Contamination closes ΔHyb with bulk order unchanged; states localised within 2-4 nm | no | answered; no change | — |
| E-06 | SS1 stays sharp for four hours | yes, in E-06 | none | — |
| E-07 | ΔHyb is established as a magnetic probe, and the Γ̄ feature closes with it | yes | I-2 wording on the single series made precise | — |
| E-08 | Time-reversal symmetry requires a gapless PM Dirac point, as calculated | no | answered; no change | — |
| F-02 | Calculated bulk gap of about 100 meV below TN explains the temperature dependence | partly in the block, not the synthesis | answered in F-02 and I-3; no change | — |
| G-01 | Spin data, DFT and aging together support an intrinsic gap | yes, I-1 and I-2 | none | — |
| G-02 | The text offers NdBi as a platform and "an important clue" | yes | none | — |
| G-03 | Hedged as a possibility; thin films and gating named (pp. 10-11) | partly | answered in G-03 and I-4; confidence High to Medium | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Reference [20] was faulted for not supporting the bulk-origin statement, which the paper cites to [21]-[25], not to [20] | [20] is described as cited for the early large gap, which it supports in a related heterostructure (citation verdict: Does not support to Supports in part) | group_A.md, ref_20.md, 06_synthesis.md, claims.json | A-02 | no |
| 2 | C-01 said the spin measurement was not taken at Γ̄; Fig. 3h maps spin through Γ̄ | States that the quantitative EDCs are at ±0.025 1/Å and that the map does not resolve two features | group_C.md, 06_synthesis.md, claims.json | C-01 | no |
| 3 | Authors' replies missing for several Major findings | Added and answered (section 5) | group_C.md, group_D.md, group_E.md, group_F.md, group_G.md, 06_synthesis.md | C-01, D-02, D-04, E-04, E-08, F-02, G-03 | no (D-04 and G-03 confidence High to Medium) |
| 4 | Appendix C reported an unverified web search summary about a different gap value, with no source opened | Removed; readers are told to check against the published version | 06_synthesis.md | none | no |
| 5 | Quotation recorded for C-004 did not show the parameter use | Replaced by the parameter statement; C-007 note lists the further passages read | citations.json, ref_45.md | D-04 | no |
| 6 | "No reference was found to be missing or misidentified" overstated the check | Limited to misidentification among records checked | 06_synthesis.md | none | no |

Final sweep: no source is marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read only in part, as `citations.json` records.
