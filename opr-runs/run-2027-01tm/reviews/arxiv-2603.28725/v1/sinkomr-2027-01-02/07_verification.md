# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-016 (16 sources). C-007 was read as an abstract only and no finding rests on what it says. Record lookup (`verify_citations.py`): 16 of 16 match. Quotations were found in the opened texts (three needed a manual search because of two-column layout: C-005, C-009, C-011). The C-002 in-plane Volkov statement and the C-008 time constants were re-read in the sources.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, one Voigt at 0° | χ² 43.8 | 43.8 | rerun of the fit on recovered points | yes |
| D-02, two peaks at fixed splitting | "χ² 42–46 up to 0.24 eV with widths free" | in some of those fits one peak shrank to zero or broadened into the background | new test: equal free width, height ratio 0.8–1.25, Lorentzian, Gaussian, Voigt: Δχ² ≤ 0 up to 0.16 eV, 0–4 at 0.20, ≥ 7 at 0.24 | no: restated |
| D-02, widths held | "χ² ≥ 60 at zero, 44–53 at 0.12–0.16 eV, 90° widths" | 92 → 53 (90° widths), 61 → 44 (60° widths) | rerun | no: corrected |
| D-03, Δ(0°) with mass term | 70, 114 meV; Δ(90°) 236 | 70, 114, 236 | rerun, and separately a truncated Floquet matrix (17 sectors); analytic 2m/ħω = 0.33, 0.53 | yes |
| D-02, angle fit | χ² 10.7 massless, 1.3 with 0.26 eV | 10.7, 1.3 | rerun; Δχ² 9.4 (7.4 with free amplitude) | yes; "about 3σ" reworded to 2.5–3σ |
| D-02, Fig. 4f folded values | 109, 155, 203, 213, 224 meV; 240 sin 15° = 62 | same | rerun of the reconstruction | yes |
| A-05 | α ≈ 1.0 | 0.97 | e·1.8×10⁸·1.70×10¹⁰/(9.11×10⁻³¹·(7.44×10¹⁴)²); also ħK/m = 1.97×10⁶ m/s = 1.97 v_F, times β 0.49 | yes |
| E-02, E-03 | t 0.56, E_i 2.7×10⁸, β 0.73, Δ 360 meV | 0.563, 2.70×10⁸, 0.74, 363 | 2/3.55; β = v_F E_i/(ω·0.49 V) | yes (β written 0.74) |
| E-01 | 4.8×10⁸ V/m | 4.78×10⁸ | √(2·3.04×10¹⁴·376.7) | yes |
| B-02 | χ² 156, 175 vs 65, 91 | 156, 175 vs 65, 91 | rerun | yes |
| B-03 | VB 0.25–0.27, CB 0.22–0.48 eV | same | rerun | yes |
| C-05 | exponent 0.45 ± 0.19 | 0.45 ± 0.19 | rerun | yes |
| C-03 | 150 fs | 150.3 | √(135² + 66²) | yes |
| D-05 | s-pol like pre-pump up to about 0.16 eV | same | rerun; the test model prefers a non-zero splitting for both | yes; caveat added |

## 3. Quotations

All 34 claim texts were matched against the paper text: 29 exact, 1 as words only (E-04), 4 not found by the program (A-04, A-05, C-04, D-05). The four were found by hand; the differences are hyphenation, line breaks and a page number. All are verbatim.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | One peak fits 0°; Fig. 4c shows no notch; theory predicts zero; with the linewidth of the 90° fit a splitting would be seen or the peak would be narrower | partly | answered with evidence: balanced equal-width test; held-width result stated. Critical kept: "strongly reduced" is the anisotropy of D-01, not a node | — |
| D-03 | Protection is a property of Floquet graphene; the origin of the equilibrium gap is debated, and it need not be a mass term | partly | answered: the paper itself calls the gap substrate-induced and cites the sublattice-asymmetry works; the debate and the condition are now stated. Contradicted and Critical kept, confidence Medium | — |
| A-05 | The sentence is about the out-of-plane field and relative weakness against refs 26, 27 | yes | none; value with corrected field added | — |
| C-02 | A gap implies Floquet dressing, so the sidebands are Floquet sidebands at least in part | no | answered: wording changed to "Floquet part not separated". Major kept by the headline rule | — |
| D-04 | Extended Data Fig. 5 shows a clear polarization dependence | yes (narrower statement) | none | — |
| D-05 | s and p pumping give a visible contrast, as the claim needs | yes | none; note on the test added | — |
| E-02 | The estimate is only a Methods cross-check; the gap is measured | no | severity lowered to Minor | p.7 (Δ from the EDC fits), p.10 (√F scaling), pp.11–13 (conclusions): none rests on eq. (3), which appears only on pp.22–23 and in ED Table 1 |
| E-03 | Same | no | severity lowered to Minor | same passages; the main text never claims agreement between calculation and measurement |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The 0° profile relied partly on fits where the second peak vanished or became background; bound "about 0.2 eV" too strong | Restated from a balanced equal-width test: not excluded up to about 0.16 eV | group_D, 06 | D-02, D-03 | no |
| 2 | Held-width χ² mixed 90° and 60° widths | Both given | group_D, 06 | D-02 | no |
| 3 | Debate on the equilibrium gap not mentioned | Added, with the condition on the verdict | group_D, 06 | D-03 | no |
| 4 | D-01 did not note that small-angle values share the fit dependence | Added | group_D | D-01 | no |
| 5 | Field-estimate finding rated Major though no conclusion rests on it | Lowered to Minor; moved from main problems to minor points; "quoted agreement" reworded, since the paper states none | group_E, 06 | E-02, E-03 | severity only |
| 6 | "Sidebands are not shown to be Floquet states" overstated | Floquet part not separated | group_C, group_A, 06 | A-05, C-02 | no |
| 7 | Synthesis gave scattering times as 13–80 fs, omitting the 0.86 ps constant | All three given | 06 | E-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The value n = 4.32 was not seen in ref 52 (abstract only); the review states this as an inference.
