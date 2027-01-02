# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-017 | Hu, Mitrović, Petrovic, Phys. Rev. B 79, 064510 (2009), the paper's ref. [57] | metadata | could not open | none | kept as unverified; no verdict rests on it |

Valid: C-001 to C-012, C-014 to C-016 (15 sources), and C-013 (the paper's ref. [55]), which the review cited without an entry; entry added.

How checked: record lookup on the citations table (all records match); supporting quotations matched against the text of the copies read (preprints and the Europe PMC XML); the abstracts of C-004 and C-008 fetched again and matched. The publisher PDF of C-008 was tried and refused (HTTP 403). For C-001, the FeSb2 row with its obstructed Wyckoff sites and cleavage planes, including (101), was read again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-1: centres per period | 16 in ± pairs, 2 at 0.5 | 18: Fe cluster 8, two Sb clusters of 4, 2 at 0.5 | pixel count on Fig. 2i at 1200 dpi; 2 FeSb2 × 18 valence electrons = 36 = 18 spin-degenerate bands | yes |
| B-05: axis period | 1.0 | 1.0 | Fe lines at 0 and ±1, Sb at ±0.18 and ±0.82; Fe at (000) and (½½½) both project to 0 on (101) | yes |
| B-05: Zak phase | 2π ≡ 0 | 0 | 8×0 + 2×0.5 = 1; origin at 0.5 shifts by 18×π ≡ 0 | yes |
| B-07 | branches −0.17 to +0.2 eV | same | read from Fig. 2g | yes |
| C-03 | exp(−Eg/2kT) 0.3–0.4 at 150–200 K | 0.31–0.42 | Eg/k = 348 K; exp(−348/300), exp(−348/400) | yes |
| C-03 | about 0.02 electron | 0.020 | 3 eV⁻¹ × 0.017 eV × 0.4 | yes |
| C-05 | 2.4 eV⁻¹ at E_F, 100 K | 2.35 | pixel read of Fig. 3e at E = 0: 100, 200, 300, 400 K give 2.35, 2.22, 2.11, 1.99 | yes |
| C-05 | 1.2 eV⁻¹ near −40 meV | 1.21 | same read; 400 K gives 1.70 | yes |
| D-09 | changes at 100–200 K, flat 50–100 K | same | Fig. 3d: dxz/dyz 22.9, 22.7, 19.7, 18.7 at 50, 100, 150, 200 K; dxy 16.4, 17.1, 16.2, 20.9 | yes |
| D-03 | spread of n at 0–3 V "0.1×10¹³" | 0.5×10¹³ | (4.73 − 4.68)×10¹⁴ | no, corrected |
| D-03 | 2×10¹³ cm⁻² | 1.9×10¹³ | 1 µF/cm² × 3 V / e | yes |
| D-05 | 2.1×10⁻⁵ | 2.09×10⁻⁵ | 0.5×0.09×93 µA×5 T | yes |
| D-12, I-6 | about 3×10¹⁵ cm⁻² at 2 K | 3.1×10¹⁵ | 1/(e × 0.2 Ω/T) | yes |
| E-07 | 0.03 e per f.u. | 0.033 | 5.4×10¹³ cm⁻² / (1.64×10²² cm⁻³ × 1 nm) | yes |

## 3. Quotations

All 50 claim texts were matched against the paper's text: 46 exact; D-05, E-02, E-03 and E-04 were checked by hand (superscripts and line breaks interrupt the extraction) and are verbatim. The other paper quotations in the blocks of Critical findings (Sec. II definition and zero-phase reference, Sec. III A, Sec. III C, Sec. IV) were checked and are verbatim.

## 4. Consistency

None found before the changes below. `claims.json` was rebuilt from the registry and blocks; synthesis table and blocks changed together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Each interatomic centre sits at π; Sec. II resolves individual hybrid centres that contribute to the Zak phase | no | answered with evidence: Eq. (1) sums all occupied bands; the two bands are degenerate on part of the path; spin-degenerate (no SOC), so not a spin pair | — |
| B-06 | Sec. II: Zak-phase and obstructed-atomic-insulator pictures are one real-space description, so the states are as claimed | partly | answered in the block and in I-1; verdict and severity kept; confidence High to Medium. The off-atom centres and surface states are already credited in B-02 and B-04; an obstructed insulator need carry no polarization. This is the judgement most open to dispute | — |
| D-11 | Displaced centres in bulk, surface states in the slab and a polar signal below the bulk change together show correspondence | yes, D-11, I-1, I-2, I-4 | none | — |
| D-13 | Surface states derive from bulk Fe bands that are correlated | yes, D-13, I-2: no correlated surface calculation and no tracking measurement | none | — |
| F-01 | A design principle is a forward-looking proposal, supported also by FeSi | yes, F-01: the text says "These results establish" | none | — |
| C-05 | The dip at −40 meV is the gap and fills on heating | no | answered with evidence: weight at E_F falls on heating; nothing is gapped at 100 K. Confidence High to Medium | — |
| D-09 | About 100 K is one scale; the Hall sign change sits there; all onsets are below it | partly | verdict Contradicted to Partially Supported (the narrower "onsets appear below 100 K" holds); severity stays Major; confidence Medium | Sec. III C and inset of Fig. 4c: sign change near 100 K, at the lower edge of the change in Fig. 3d |
| D-07 | H was rotated | yes: same H dependence for an out-of-plane gradient | none | — |
| D-04 | The bulk is centrosymmetric and the signal is gate dependent | yes, D-04, D-08 | none | — |
| C-03, C-06, C-07 | Onset is below the gap temperature; DMFT shows redistribution | yes | none | — |
| D-03, E-06 | A double layer acts on the surface; effects are sharp above 3 V | yes | none | — |
| D-12 | Saturating resistance and crystal literature imply surface states | yes; I-6 wording on the Hall density softened | none to rating | — |
| E-02 to E-05, E-07, E-10 | AHE, negative MR and hysteresis appear together at 4–5 V | yes, by alternatives in each block | none | — |
| E-11 | The paper only says "suggest" and "possibly" | no | severity Major to Minor | Abstract ("possibly altermagnetic") and Sec. III D ("may thus be"): the caveat is stated and the magnetic-transition claim does not rest on it |
| C-09 | It is worded as an expectation | yes: Sec. III C and IV go on to use it | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-09 rated Contradicted although part of the sentence holds | Partially Supported, Major, Medium | group_D, synthesis, claims.json | D-09 | yes |
| 2 | E-11 severity above what the hedged wording warrants | Minor | group_E, synthesis, claims.json | E-11 | no |
| 3 | B-05 and B-06 did not answer the per-band and obstructed-insulator replies | replies added; B-06 confidence Medium | group_B, synthesis, claims.json | B-05, B-06 | no |
| 4 | C-05 did not give the weight at E_F versus temperature | values added; confidence Medium | group_C, synthesis, claims.json | C-05 | no |
| 5 | D-03 spread of n wrong by a factor of 5 | 0.5×10¹³ | group_D | D-03 | no |
| 6 | I-6 treated an apparent one-band Hall density as a carrier population | compensation noted | synthesis | D-12 | no |
| 7 | Fig. 2i crop lacked the axis values | recropped with the axis; caption updated | figures, synthesis | B-05 | no |
| 8 | Ref. [55] had no citation entry; ref. [57] mentioned without one | C-013 (confirmed) and C-017 (unverified) added | citations.json, synthesis, ref_55 | E-07 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017 (ref. [57], Te doping of FeSb2). No finding rests on it; E-07 mentions it as not accessed.
