# Verification log

Done in a fresh context: yes
Web access: yes (record lookup; sources were re-read from the copies saved in Phase 4)

## 1. Sources

No source was found in error. Record check (`verify_citations.py`): 10 match; C-007 differed only because the reference gave no year (added). C-003's title was shortened (completed).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-012 (11 sources). All recorded quotations were matched against the saved arXiv texts. The specific statements behind Critical and Major findings (C-002, C-003, C-004, C-007, C-008, C-009) and the A-05 statement from C-011 were found in the text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, B-06: λI at 15° | 1.41 meV, 2.8 × λR | 1.414, 2.83 | 2 cos 45°; /0.5 | yes |
| B-05: crossover | 25.2° | 25.2° | arccos(0.25)/3 | yes |
| B-09 | 1.78 meV at 9° | 1.782 | 2 cos 27° | yes |
| C-02 | factor 1.6; exponent 226 | 1.58; 226 | 60/38; 9.05 K / 0.040 K | yes |
| C-04 | 4.8 K, 9.7 K, 0.83 meV | same | ln(38/17)/(1/1.5 − 1/2) | yes |
| D-01 | C = 1.00 | 1.00 | 2.41/2.418 | yes |
| Methods, per-spin table | Chern numbers and gaps | identical | full rerun of `run.py` | yes |
| Methods: neutrality level | 12.5 meV | 12.5 | midpoint of band edges −1.9 and 26.85 | yes |
| C-05 | 10.9, 11.4 meV | 10.9, 11.4 | first-pair width on a 24×24 mesh | yes |
| E-02: D3 cuts | dip 27 kΩ; plateau 55 kΩ | 27-28; 54-61 | independent colour-bar reading of Fig. 4e, 4f | yes |
| Methods: Ising as a change of D of 0.006 V/nm | 0.006 | argument wrong | the coupling acts on one side only and can reorder bands | no (removed) |

E-02 check: the dip is present at D = ±0.5 to ±0.8 V/nm and absent from Fig. 4f at B = 0.15 T. The two colour bars were calibrated separately, and smoothing would weaken a dip, not create one. The finding is not a reading artefact; a difference between the two measurements themselves cannot be excluded.

## 3. Quotations

All 41 claim texts were matched by `build_claims.py`: 38 exact; B-02 and B-07 match as words and were checked by hand; D-06 is unmatched only because of a line-break hyphen ("flavour-polarized"). All are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | Same-θ D2/D5 and seven devices are in the supplement | partly (F-04, F-05) | Critical kept; confidence High to Medium | — |
| F-02 | D1 shows C = +1 and D3 shows no such fan, as the model says | yes | none: the model is computed at another field and the D3 null is partial | — |
| F-03 | Angle control of SOC is established elsewhere | yes | none: that is SOC strength, not Chern number | — |
| B-04 | With Rashba on, the Ising term does produce C = 2 | no | verdict Unsupported to Partially Supported; severity Critical to Major | Fig. 2j, eqs. (8)-(13): the rebuild with the paper's λR gives 2 at λI = 2.0 and 0 at λI = 0 (0.5 V/nm); the claim survives at that field |
| B-07 | The integers follow from the stated model | no | verdict Unsupported to Partially Supported; severity Critical to Major | Fig. 2j-m; p. 5 (WSe2 on the AB bilayer): the rebuild gives 2, 0, 0, 0 |
| B-06 | The Discussion attributes triviality to suppressed Ising coupling | partly | verdict Contradicted to Partially Supported; severity Critical to Major | p. 11, "suppresses the Ising contribution"; Fig. 2k: triviality at 15° survives with that cause |
| B-05 | p. 6 says Rashba dominates at Φ ≈ 30° | yes | none: p. 11 still applies it to 15° | — |
| B-08 | Subband values are stated in the Fig. 2 caption | yes | none; reasoning updated (rebuild gives 0 and 2) | — |
| B-10 | The supplement shows it | yes | none | — |
| D-05 | p. 12: D1, D2, D4 all give C = +1 | yes | none (data not available) | — |
| E-02, E-03 | Fig. 4f shows a vertical feature at ν = −1 | yes | none: no distinct feature, checked on the image | — |
| E-04, E-05 | Insulators at both angles | yes | none; E-01 removed from E-04's Blocked by (it is Supported) | — |
| F-04, F-05 | Data are in the supplement | yes | none | — |
| F-06, F-07 | 60°/120° edges and consistent Chern numbers fix Φ | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The rebuild evaluated single bands with λR on, and λR = 0 per spin, and concluded that the Ising term changes no Chern number. The first valence pair as a whole (the quantity the paper quotes) is well defined and was not computed. With λR = 0 bands of opposite spin cross, so the per-spin result does not carry over | Computed the pair on refined meshes; rewrote Topic 1, B-04, B-07, B-08, issue I-3 and the summary | 05, 06, group_B, rebuild_model.txt | B-04, B-07, B-08, B-09 | yes: B-04, B-07 |
| 2 | Only one side for WSe2 was tried although the paper states both. The other side reproduces the four printed values | Added to Topic 1 and B-07 | 05, 06, group_B | B-07 | with #1 |
| 3 | The change of Chern numbers between 0.5 and 0.6 V/nm was stated without saying it depends on v_F = 1.0e6 | Qualified | 05, 06, group_B, group_F | F-02 | no |
| 4 | B-06 rated Critical although a narrower statement stands | Partially Supported, Major | group_B, 06 | B-06 | yes |
| 5 | E-02 said "no maximum" | "no distinct maximum"; other D values noted | group_E | E-02 | no |
| 6 | F-01 confidence High while the decisive data are unseen | Medium | group_F, 06 | F-01 | no (confidence) |

The refined-mesh calculation was added in this phase and has not had an independent check of its own.

After this phase, the main reviewer (not a fresh context) ran `check.py` as saved in `rebuild_model.txt` on a finer mesh (half-width 0.016, step 0.00016, 30 coarse points; WSe2 on the AB bilayer, D = 0.5 V/nm, v_F = 1.0e6 m/s). |C| of the first valence pair was 2, 0, 0 at λI = 2.0, 1.41, 0 meV, as before; the smallest gap to the second pair at λI = 2.0 was 0.0012 meV. The largest plaquette phase at λI = 2.0 was 2.6 rad (pair) and 2.7 rad (second band), not far below π, so the integer at 0° rests on a barely resolved crossing. This repeats the same code and is not an independent implementation. The other cases were not rerun. No verdict changed.

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened; all were read as arXiv copies. The novelty search behind A-06 was not repeated.
