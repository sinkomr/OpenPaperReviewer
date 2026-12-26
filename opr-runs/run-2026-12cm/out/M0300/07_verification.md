# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Pierre and Karla 2000, J. Magn. Magn. Mater. 217, 74 | metadata | could not open | — | stays unverified; D-09 rests on the abstract of C-001, and the −27% value is marked unchecked |
| C-007 | Karla et al. 1999, Physica B 271, 294 | metadata | could not open | — | stays unverified; B-07 does not use it as proof |

Valid: C-001, C-003 to C-006, C-008 to C-020 (18 sources). No misattributed or nonexistent source was found.

Record lookup on the 20 entries: 15 matched; C-014 to C-018 were reported as year mismatches. Years were added to C-014 to C-017; C-018 is dated 2022 online and 2023 by volume, and a note says so. First author and title raised no mismatch.

Re-read in this phase for the statements under Critical, Major and Contradicted findings: C-005 (same DFT cells, 0.62 eV, γ = 3 mJ mol⁻¹ K⁻², rotation geometry), C-011 (both geometries; angular MR at 1.8 K and 9 T only), C-014 to C-016 (ordering temperatures, lattice parameter, metamagnetic steps), C-017 (lattice parameter about 6.286 Å in its Fig. 1b; 92% Ni occupancy; ρ at 350 K), C-018 (6.262 Å, 6.130 Å, gap). Abstract-level entries (C-001, C-006, C-010, C-012, C-019) were checked against their recorded quotation only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 main components | a = 6.18 ± 0.02 Å | 6.17-6.18 Å | apices at 28.92°, 41.32°, 59.9° (2θ), a = λ√(h²+k²+l²)/(2 sin θ), λ = 1.5406 Å assumed | yes |
| A-04 shoulders | 6.25-6.29 Å | 6.24-6.29 Å | 200 shoulder 28.52° (6.26); 420 step 67.0° (6.24); 331 at 64.55° (6.29) | yes; 111 and 311 do not support it (corrected) |
| A-04 Kα doublet | about a quarter of the splitting at 59° | 0.16° against about 0.7-0.85° | Δ(2θ) = 2 tan θ Δλ/λ | yes |
| A-04 split visible | yes | yes | enlarged embedded image: separate markers at the lower angle on 200; lopsided profiles on 220, 400, 420, 422; marker overlap cannot make a one-sided shoulder | yes |
| A-04 I(200)/I(220) | about 0.4 (HoNiSb); observed 4-5 | 0.41; about 5 in height | F = 90, 146; multiplicity 6, 12; LP 30.2, 13.9 | yes (by height; the 220 line is broader) |
| F-04, G-03 concentration | 25% | 25% | conventional cell has 4 Ni; one defect in 4 (paper Sec. 2) | yes |
| F-04 EDS | Ni deficit 2-5% | Ni/Ho 0.95-0.98; Ni/Sb above 1 | 33.46/35.14; 33.46/31.40 | reworded |
| B-02 | θp ≈ −5 K, µeff 10.5 µB | −5.2 K, 10.53 µB | pixel fit of the red line: slope 0.0721, intercept 0.376 mol/emu | yes |
| B-05 | maxima 3.0 and 3.5 K | 2.9 and 3.4 K | inset pixel positions | yes |
| C-01 | 5.7 K (C), 4.0 K (dρ/dT) | same | Figs. 2c, 3a | yes |
| C-04 | 7.9 J mol⁻¹ K⁻¹ at 36 K | 7.97 at 36 K | Eq. 4 with the drawn levels | yes |
| C-05 | excess 1.9, 2.3, 1.8, 0.7; γ 32 to 3.6 | same within reading error | excess/T | yes |
| C-07 | about twenty times too small | about 27 | 8/0.3 | reworded |
| D-05 | 50 K MR rises to 7.0% | same | Fig. 3b | yes |
| E-01, E-02 | ρ(90°)/ρ(0°) 1.0015 at 1 T, 0.987 at 3 T | 1.0015, 0.988 | radial pixel positions, Fig. 3c,d; ρ(45°)/ρ(0°) = 0.9992 at 1 T | yes; E-01 wording changed |
| D-02 | RRR 1.40 | 1.40 | 74.9/53.4 | yes |

## 3. Quotations

All 50 claim texts were matched by program: 47 exact. B-02, D-03 and E-07 were not matched because of line-break hyphenation and were checked by hand: verbatim and correctly located. Source quotations for C-014 to C-018 were matched in this phase.

## 4. Consistency

No difference found between scrutiny blocks and the synthesis table before the changes below. `claims.json` was built from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-09 (Critical) | The text says "likely", and field-modified bands are reported in other half-Heuslers [46, 48, 49] | yes: other compounds; M(B) changes strongly over the same range | none | — |
| G-05 (Critical) | The body hedges; a four-fold term at 50 K without magnetic order reflects the electronic structure | yes: cubic symmetry allows it for any scattering mechanism; the conclusion asserts "topology" unhedged | none | — |
| A-04 (Major) | All peaks index; the strength of h00 is texture; doubling is instrumental or Kα | yes: texture cannot make two spacings, Kα is too small; a specimen-height effect stays listed as an alternative | none | — |
| C-01 (Major) | A spread between probes is ordinary, and the paper says the resistive anomaly is slightly lower | yes: 4.0 against 5.7 K, with a second phase not excluded; a transition at 4-6 K is kept | none | — |
| E-04 (Major) | −43m has only a two-fold proper rotation about [100] | added to the block: B is unchanged by inversion, so the −4 axis acts on it as four-fold | answered with evidence | — |
| E-08 (Major) | Weak temperature dependence across TN and the DyNiSb precedent point to the Fermi surface | yes: DyNiSb infers it from the same kind of data; lattice anisotropy is not excluded | none | — |
| E-01 (Major) | The data do change from a four-fold-looking to a two-fold pattern with field | partly | severity lowered to Minor | Fig. 3d (four-fold modulation at 1 T) and Fig. 3c (two-fold at 3 T): the described change is in the data once the two-fold term at 1 T is noted |
| F-04, G-03 (Major) | Electron counting or the DyNiSb precedent makes dilute Ni defects metallic too | yes: not automatic; impurity bands or localisation are possible | none | — |
| F-05 (Major, headline) | The DFT shows the trend; measured metallicity corroborates it | yes: other sources of metallicity are not excluded and no defect content is measured | none | — |
| F-06 (Major) | The sentence says only "may account" | yes: it is the only computational support offered for the topology claim, and no Fermi surface is shown | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Weak 111 and 331 both said to sit at the HoNiSb spacing | Only 331 and the shoulders; 311 and 111 noted | group_A | A-01, A-04 | no |
| 2 | E-01 severity; two-fold and four-fold amplitudes not stated | Major to Minor; amplitudes given; I-4 and minor list updated | group_E, synthesis | E-01 | severity only |
| 3 | E-02 confidence High although geometry is ambiguous and anisotropic bands could reverse the order | Confidence Medium | group_E, synthesis | E-02 | no |
| 4 | E-04 did not meet the proper-rotation reply | Reply added | group_E | E-04 | no |
| 5 | "Ni deficit of 2-5%" (Ni exceeds Sb in the same EDS table) | Stated as Ni/Ho 0.95-0.98 | group_F, synthesis | F-04, F-05, F-07 | no |
| 6 | "Up to 8%" deficiency for HoNiSb | One sample, 8% | synthesis | F-05 | no |
| 7 | HoNiSb gap from C-018 given for one spin channel only | Both channels | group_F | F-03 | no |
| 8 | "Twenty times too small" | "More than twenty times" | group_C | C-07 | no |
| 9 | Prior polycrystal work attributed to a laboratory | Reworded to the study | group_D | D-01 | no |
| 10 | 200/220 ratio did not say height | "In height" | group_A, synthesis | A-04 | no |
| 11 | Year missing from preprint references; C-018 link now returns an error | Years added; PMC link | citations.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (the −27% polycrystal magnetoresistance, D-09) and C-007 (the CEF attribution in B-07). No Critical finding or Contradicted verdict rests on them. The journal version of the paper was not read. The XRD readings are from a raster image and assume Cu Kα; the second-phase explanation is untested.
