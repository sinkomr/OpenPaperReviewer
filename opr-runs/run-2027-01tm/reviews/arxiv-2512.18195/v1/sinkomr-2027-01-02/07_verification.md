# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Wen 2021 (ref. 21) | metadata | could not open | — | kept; minor bullet marked unverified |
| C-010 | Chi 2001 (ref. 54) | metadata | could not open | — | kept as title only; marked unverified; E-07 does not rest on it |
| C-011 | Chu 2012 (ref. 55) | metadata | could not open | — | kept; no statement rests on it |
| C-015 | Lee 2005 (ref. 51) | metadata | could not open | — | kept; B-07 stays Cannot Evaluate |
| C-016 | Chauleau 2017 (ref. 50) | metadata | could not open | — | kept; B-07 stays Cannot Evaluate |

Valid: C-001 to C-008, C-012, C-013, C-014 (11 sources). Record lookup (`verify_citations.py`): 16 of 16 match; erratum on C-015 noted. Quotations of C-001, C-002, C-003, C-007, C-008, C-012 and C-013 were matched against the downloaded copies (three by hand, because of HTML or two-column extraction). Abstracts of C-004, C-005, C-006 and C-014 were re-read at OpenAlex. C-012 was listed as a basis for E-13, which it does not bear on; that use was dropped (the source stays, for D-03 and D-04).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | film a ≈ 3.78–3.79 Å (Fig. 2A) | 3.787–3.791 Å | 002 at 48.0°, 011 at 33.4°, 022 at 70.2°, Cu Kα Bragg; fig. S5 labels 3.78 Å | yes |
| A-05 | misfits +0.1, +3.2, +4.4 % | 0.13, 3.17, 4.36 % | (3.79, 3.905, 3.95 − 3.785)/3.785 | yes |
| A-05 | c ≈ 3.89 Å if coherent on LaAlO3 | 3.889 | 3.84 × (1 + 2ν/(1−ν) × 0.013), ν = 0.33 | yes |
| A-05, B-03 | 3.3 % from fig. S6; 1.69 % needs about 59 cells | 3.3 %; 59 | 1/30; 1/0.0169 | yes |
| C-07 | 0.0007 eV/Å², about 1 % | 0.0685 − 0.0678 | read from Fig. 2F | yes |
| C-05 | SrTiO3 E[100] 267, polycrystal 286 GPa | 267.1; 286.3 | (C11−C12)(C11+2C12)/(C11+C12); Voigt–Reuss–Hill, 317.2/102.5/123.5 | yes |
| C-04 | Ni3InN 180 and 219 GPa | 180.4; 219.3 | same, 300/132/58 | yes |
| D-03 | kF 1.2×10¹⁰ m⁻¹, mean free path 0.5 nm | 1.21×10¹⁰; 0.52 nm | (3π²n)^(1/3); ħkFµ/e, µ = 0.65; ρ = 155 µΩ·cm gives 0.54 nm | yes |
| E-10 | Hall n 1.35×10²³, 9.5×10²², about 3×10²² cm⁻³ | 1.35×10²³, 9.5×10²², 3.2×10²² | n = B/(e t \|Rxy\|), 5 T, 30 nm | yes |
| E-14 | sheet conductance about 500 e²/h | 500 | 3×10⁻⁶ cm / 1.55×10⁻⁴ Ω·cm / 3.87×10⁻⁵ S | yes |
| E-06 | 1.3×10⁻⁴ K⁻¹ | 1.30×10⁻⁴ | 2.02×10⁻⁸ / 1.55×10⁻⁴ | yes |
| E-03 | T² term 0.96 µΩ·cm at 65 K, 20 at 300 K | 0.96; 20.4 | 2.27×10⁻¹⁰ × T² | yes |
| F-01 | σ1(0.5 eV) about 2.8 × σdc | 2.7–2.8 | 17.6×10³ × 155–161 µΩ·cm | yes |

Hall traces (fig. S13) and fig. S14 were looked at again: the readings hold. Fig. S14 n and µ reproduce the Fig. 4C resistivities (ρ = 1/neµ), which was added to E-10. Both review figures show what their captions say; the truncated caption text at the foot of figS13_hall.png was cropped off.

## 3. Quotations

All 44 claim texts were matched mechanically: 37 exact, 4 as words only (A-05, B-07, E-09, F-01; symbols), 3 not found (B-01, D-04, E-04). The three were checked by hand: they differ only by line-break hyphenation ("Highresolution", "QSH-like", "Fermiliquid"). The fig. S11 curve was compared with Fig. 2a of C-003: same values and shape; the review's wording is descriptive.

## 4. Consistency

No mismatch found before the changes below. `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The misfits are "calculated" nominal values for the bulk constant | partly | answered with evidence | — |
| C-07 | Fig. 2F reproduces the observed order at the nominal strains | partly | answered: at the measured constant SrTiO3 lies past the crossing | — |
| C-08 | Calculated Ni3InN is stiffer than the oxides of Table 1 | yes (SrTiO3; no experiment varies stiffness) | none | — |
| D-03 | The claim concerns calculated bands; p. 6 already states the SOC gap; average Hall mobility does not exclude a fast minority pocket | partly | verdict lowered to Unsupported; Critical kept, since no semimetal or high-mobility carrier is shown | Results p. 6, "Including SOC opens a hybrid bandgap"; Fig. 4A; the Hall data of fig. S14 are averages and do not contradict the calculation |
| E-04, E-05 | DyScO3 film shows stronger Fermi-liquid signatures | yes | none | — |
| E-13 | Linear ρ(T) with a smaller slope than oxides | yes | none | — |
| F-02 | Formal valence is +2/3 | yes | none | — |
| A-01 | Target stoichiometric; related preprint sees N | yes | none | — |
| B-01, B-05, C-09 | c/a ≈ 1 under three substrates | yes | none | — |
| C-05 | Claim is hedged ("potentially") and Ni3InN exceeds every oxide listed | no | verdict lowered to Partially Supported; Major kept | Table 1, Fig. 2H: 201.5 GPa exceeds all eight oxides; the narrower comparison survives |
| D-04 | Worded "suggesting" | yes | none | — |
| E-03 | ρ₀ identifies the LaAlO3 film | no | answered (noted in block); verdict and severity kept, no fit shown | — |
| E-07 | "Most" is not refuted by a few better compounds | no | verdict lowered to Unsupported; Major kept; confidence Medium (abstracts) | Results p. 6, "outperforming most reported antiperovskite nitrides": counterexamples do not show the majority either way |
| E-08 | Only "trends and low-temperature behavior" are claimed | partly | severity Major → Minor | Results p. 6 and fig. S11 caption (both ratios given): no headline claim or conclusion uses the magnitude |
| E-10 | Fig. S14 agrees with the measured resistivity | no | answered in block and synthesis; Major kept, raw data do not give the densities | — |
| E-14 | Surface states of a 3D crystal can carry many modes | partly | wording limited to QSH-like edge channels; confidence Medium | — |
| E-15 | Descriptive adjective; films beat La2−xSrxCuO4 at 300 K | no | Contradicted → Unsupported, Major → Minor | Fig. 4C and Conclusions p. 7: the conclusion drawn is the stable resistivity, which stands without the adjective |
| F-01 | Assignments "consistent with band structure" | yes | none | — |
| F-03 | An outlook sentence | no | severity Major → Minor | Conclusions p. 7, "renders them highly appropriate for applications": nothing else depends on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 rated Contradicted although a minority pocket is not excluded | Unsupported; wording of I-3 and summary | group_D, synthesis | D-03 | yes |
| 2 | C-05 rated Contradicted although a narrower form holds | Partially Supported | group_C, synthesis | C-05 | yes |
| 3 | E-07: counterexamples do not contradict "most" | Unsupported, Medium | group_E, synthesis, ref_25, ref_56 | E-07 | yes |
| 4 | E-15 rated Contradicted on an untestable adjective | Unsupported, Minor, Medium | group_E, synthesis | E-15 | yes |
| 5 | E-08, F-03 severity above the rubric's test | Minor; moved to section 4 | group_E, group_F, synthesis | E-08, F-03 | no |
| 6 | E-14 argument assumed edge channels without saying so | stated; Medium | group_E, synthesis | E-14 | no |
| 7 | C-012 listed as basis for E-13 | removed | group_E, citations | E-13 | no |
| 8 | A-05 and C-07 lacked the nominal-value reply and its consequence | added | group_A, group_C, synthesis | A-05, C-07 | no |
| 9 | Fig. S12 (LSAT, 3.76 Å) grouped with the three films | separated | synthesis | A-05 | no |
| 10 | E-03 sample, E-10 S14 consistency not mentioned | added | group_E, synthesis | E-03, E-10 | no |
| 11 | Title-only sources not marked in synthesis | marked unverified | synthesis | — | no |

Group summary counts were updated. Final sweep: no source is marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (minor point that ref. 21 is probably the wrong source, from its title); C-010 (ref. 54's title claim in E-07's literature check); C-011 (ref. 55 not read); C-015, C-016 (B-07, Cannot Evaluate). No Critical rating or Contradicted verdict rests on them. The values of Bell and Rupprecht were read from a table in C-007, not the original.
