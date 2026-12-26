# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review folder, not the reasoning behind them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | arXiv:2612.35323 | full_text | error | unsupported | E-03: statement corrected. E-05: use dropped (the passage relies on the paper under review) |

Valid: C-001 to C-011, C-013 to C-017, C-019 (17 sources). C-010, C-014, C-015, C-016, C-017 and C-019 had no checked entry before; C-015 was read as arXiv:1612.06903 and C-019 as arXiv:1010.3565, both found in this phase. Quotations in `citations.json` were matched mechanically against the copies read. Record lookup: 45 entries match; C-029 has no identifier.

Unverified, record only (none carries a verdict): C-018, C-020 to C-028, C-030, C-031 (checklist benchmarks), C-029 (not looked up), C-032 to C-046 (references of the paper named in the review).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, D-10, I-1: exchange geometry | J(k) from Fig. 4(a) | same | Fig. 4(a) rendered at 600 dpi: magnetic sites on one sublattice; J2a along (1,1), J2b along (1,−1), J3 = 2a; one Jc partner | yes |
| Same: dispersion | ω² = Jc² + (8/3) Jc J(k) | same | Re-derived: L = S1 − S2, squared singlet–triplet matrix element 4S(S+1)/3 = 8/3; A = Jc + (4/3)J(k), B = (4/3)J(k) | yes |
| Same: energies | 74.5, 52.6, 6.1, 25.9 meV | same | At Γ, (0.25,0), (0.25,±0.25). Plotted band of Fig. 4(b): 74.6, 52.6, minimum 5.0 (vector plot) | yes |
| Same: condensation | 19.5 against 19.7 meV | 19.46, 19.73 | min over k of J(k) = −19.46 at (0.25,0.25); 3 × 52.6/8 | yes |
| Same: zero moment | 0 | 0 | Self-consistent minimisation over all 9 states of an S=1 pair; moment 0.2 μB at 19.86 meV, about 0.65 at 21 meV (g = 2 to 2.2) | yes |
| D-04 | 4Jc/\|J(Q)\| ≈ 10.8 | 10.8 | 210.4/19.46; mean-field critical 10.67, QMC 7.15 | yes |
| D-09 | 42 against 8 meV | 42, 8.25 | 2×16 + 2×5 (two J1, two J3 neighbours, Fig. 4(d)); 3×22/8 | yes |
| D-01 | Jc ≈ sqrt((E_Γ² + Δ²)/2) | 52.9 | E_Γ = 74.5, Δ = 6 | yes |
| D-13 | 2.4; 1.8 | 2.39; 1.81 | 52.6/22; 39.9/22 | yes |
| E-05 | 0.69, 0.52, 0.44 | same within 0.03 | Fig. 5(g) at 400 dpi. 0.44 is a bump near 45 meV; no separate 2222 maximum at 53 meV. Above the continuum near 150 meV (0.22, 0.18, 0.08): 0.47, 0.34, 0.36 | yes, caveat added |
| E-07 | 0.40 against 0.15–0.18 | 0.39 against 0.13–0.18 | Fig. 5(i) | yes |
| C-12 | 3.59±0.48, 7.38±0.42; factor 2.1; about 6 σ | 2.06; 5.9 σ | vector plot of Fig. 3(d); 3.79/sqrt(0.48² + 0.42²) | yes |
| C-03 | up to 16 meV | 16.4 | vector plot of Fig. 2: 48.0 − 31.6 | yes |
| D-06 | 52/17, 59/37, 51/28 meV | same; colour-weighted means 15, 40, 28 | Fig. 2 points (vector) against Fig. 4(e) | yes |
| D-06 | "model bands barely move" along L | bands flat, weighted mean 69 → 38 meV | colours of Fig. 4(f) inverted with its colour bar, L* ≈ 0.3 to 0.5 | no: corrected |

What would make the zero-moment result wrong: terms in the Hamiltonian behind Fig. 4 that are not printed (single-ion or exchange anisotropy, a field), or parameters other than those printed. Quantum fluctuations beyond the product state are expected to favour the singlet (C-011, unfrustrated bilayer). All quoted errors stacked at their extremes would give weak order (about 0.5 μB); this ignores their correlation and removes the imposed gap.

## 3. Quotations

All 58 claim texts were compared with the paper's text by `build_claims.py`: 52 exact, 6 as words only (B-03, B-06, C-03, E-05, F-01, F-02; symbols and subscripts in extraction), 0 not found. Short quotations in the Critical and Major blocks of group D were checked against §IV, §V and §VII.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the D-01 change. `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (Critical) | The formalism gives the gaps without anisotropy where Jc dominates | partly | answered with evidence | — (gap and static moment exclude each other in this isotropic model) |
| E-05 (Critical) | Each compound at its own resonance, corrected and normalized; one-phonon intensity then tracks coupling (C-019); claim narrowed to one branch in §VI | partly | answered with evidence | — |
| D-01 | §V calls the couplings renormalized and the fit constrained | no | severity lowered (Major → Minor) | §V p. 6 and p. 8; the hierarchy (D-02) and reduced trilayer scale (F-02) stand on independent fits, so only an uncertainty is missing |
| D-04 | An effective description near condensation | yes | none | — |
| D-06 | The measured peak averages over branches (§IV) | partly | answered with evidence; block and synthesis corrected for L | — |
| D-09 | "Fully controlled" is hedged and parameters are called effective | yes | none | — |
| D-10 | The moment may come from triplon condensation or triplet admixture | yes | answered with evidence | — |
| D-11 | Stated for the strong-coupling limit | yes | none | — |
| D-12 | Hedged; §VII says fit quality cannot decide | yes | none (no listed consideration discriminates) | — |
| B-06 | Analogy to La2−xSrxNiO4 is standard | yes | none; Ref. [32] now opened | — |
| E-04 | La4Ni3O10 shows a shoulder | yes | none | — |
| E-09 | Peaks sit at multiples of one energy | yes | none | — |
| E-10 | Paper says current theory is incomplete | yes | none | — |
| F-05 | Worded "suggesting" | yes | none | — |

D-05 and E-05 both stay Unsupported and Critical: each is an abstract claim, and no narrower statement of an "advantage" or of stronger coupling is established by the evidence shown.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Model said not to move along L | Weight moves between flat bands; sense reproduced, size not | group_D, synthesis | D-06 | no |
| 2 | D-01 severity above the rubric's test | Minor; moved from main problems to minor points, later issues renumbered | group_D, synthesis | D-01 | severity Major → Minor |
| 3 | 39 meV attributed to "trilayer nickelates" (it is a Pr4Ni3O10 fit) and a paper citing this one used as separate support | Restated; removed from E-05 | group_E, citations | E-03, E-05 | no |
| 4 | E-05 omitted the background and the 2222 line shape | Added, marked as crude | group_E, synthesis | E-05 | no |
| 5 | Sensitivity of the zero moment stated only as a 1 % margin | Added the coupling needed for the measured moment, the gap argument and failure conditions | group_D, 05, synthesis | D-04, D-05, D-10 | no |
| 6 | Blocked-by on claims that also fail on their own | Removed | group_D, group_F | D-11, D-12, F-05 | no |
| 7 | 37 meV called a zero-energy offset | It is the fixed magnetic peak width in (H0L) | 00, 05 | none | no |
| 8 | 90 and 105 meV biphonons not identified as Raman | Added | 01, 04, group_E | E-04 | no |
| 9 | F-07 omitted the preprint's related conjecture; F-04 said "sharp" for 150 meV data | Added; reworded | group_F | F-07, F-04 | no |
| 10 | Sources named in the review had no table entry; "see citations.json" rows | Entries added; rows filled | citations, synthesis, group_B, group_C | B-02, B-06, C-10 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of C-012 for the dropped or uncorrected statement.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: checklist benchmarks (C-018, C-020 to C-031; wording of checklist items only, C-018 for P-11); [31] and [39] (C-032, C-033; named in B-06 and B-07 as the paper's analogy, not relied on); [34]–[36] (C-034 to C-036; named in B-02); [18] (C-037; named in C-10); the remaining paper references (C-038 to C-046; record checks in Phase 1). The published versions of sources read as preprints were not compared, including Ref. [85] (F-07, Cannot Evaluate). No Critical or Contradicted finding rests on an unverified source.

Not done: no Sunny.jl rerun; priority statements (F-03, C-08) were not searched further.
