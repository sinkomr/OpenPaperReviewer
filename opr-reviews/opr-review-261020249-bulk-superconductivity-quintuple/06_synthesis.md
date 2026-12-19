# Review of "Bulk superconductivity in quintuple-layer square-planar nickelate La6Ni5O12"

| | |
|---|---|
| Paper | arXiv:2610.20249, v1 (14 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial. One source (C-011, ref. [23]) was confirmed only at the level of its bibliographic record; statements resting on it are marked unverified below.

## 1. Summary

The paper reports the first bulk synthesis of the five-layer Ruddlesden–Popper nickelate La6Ni5O16 (at 5 GPa) and its hydrogen reduction to the square-planar T′ phase La6Ni5O12, which superconducts at ambient pressure below ~18 K. The existence of a superconducting transition is well supported: zero resistance in one crystal, a diamagnetic shielding signal, hysteretic magnetization and torque, and a field-suppressed specific-heat anomaly in a pressed pellet all agree on Tc ≈ 17.5–18.5 K, and the anomaly shows that roughly a quarter of the electronic density of states condenses, which rules out a trace phase. What is not established is that the superconducting component is stoichiometric La6Ni5O12: the reduced product contains an unquantified partially reduced phase, the superconducting powder's average oxygen content (12.7) corresponds to Ni +1.48 rather than the nominal +1.2, and the material closest to O12 is insulating. The single most important reason the headline is established only in part is this unresolved phase attribution, compounded by an uncorrected shielding fraction and a phonon-model-dependent 25% fraction.

**In plain language.** The authors made a new nickel oxide in bulk form under high pressure, removed some of its oxygen, and found that the result conducts electricity with zero resistance and expels magnetic fields below about 18 K above absolute zero. A heat measurement shows that roughly a quarter of the sample takes part, so this is not a trace effect. It is not yet clear exactly which form of the material, with how much oxygen, is responsible. The claim to be first is also weakened by an earlier, uncited report of weaker effects in a related bulk nickelate.

## 2. What the paper establishes

- **A new bulk compound and its reduced form (A-01, A-02, A-03).** A reproducibly described HPHT route gives bulk crystals of La6Ni5O16, identified by SCXRD (deposited at CCDC), Rietveld refinement and atomic-resolution STEM; reduction gives the T′ La6Ni5O12 structure, again seen by both diffraction and STEM. No earlier bulk synthesis was found, and a later independent preprint reports reproducing it (C-010).
- **A superconducting transition at ~18 K (B-05, C-01, C-08, D-01).** Zero resistance in crystal S3, diamagnetic onset in seven crystals, a torque break in S3 itself, and a specific-heat anomaly in raw data, all at the same temperature and all suppressed or shifted by field. Tying torque and zero resistance to the same crystal is a strength.
- **Vortex pinning (C-04, C-09).** Large hysteresis in M(H) and torque at 2 K.
- **A substantial superconducting fraction.** The Cp anomaly and entropy balance (D-01, D-08) show that superconductivity involves a sizeable fraction of the pellet, of order a quarter (D-04 with its caveats); this is bulk, not filamentary, superconductivity of that fraction.
- **Reduction dependence (B-01, B-02, B-07).** As-grown material is a metal without anomalies, 310 °C material shows a hysteretic transition near 94 K plus superconductivity, and the 330 °C crystal is insulating.
- **Correct arithmetic and citations of record.** Nominal valence +1.2 (A-05), 2Δ/kBTc = 4.8 from Δ and Tc (D-06), and the 50.2 GPa result for bulk 112 nickelates (E-04) check out.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**(a) Which phase superconducts (E-01, D-02, A-04, A-07, E-09).** The reduced powder contains a second, partially reduced phase whose amount is only in the missing Extended Data Table 3 (A-04). TGA gives average oxygen contents of 13.1, 12.7 and 12.2 for 310, 320 and 330 °C (p. 5), i.e. mean Ni valences +1.64, +1.48 and +1.28; superconductivity with the same Tc appears at 310 and 320 °C, and the sample nearest O12 is insulating (Fig. 2a inset). The paper's account (oxygen-rich remainder, over-reduction at 330 °C) is not tested by any measurement. With ~75% of the material not superconducting, superconductivity in an oxygen-intermediate variant or in the partially reduced phase is not excluded (Topic 2). Resolution: correlate the superconducting fraction with the refined T′ fraction and local oxygen content across batches, or measure oxygen locally on the zero-resistance crystal.

**(b) Shielding fraction and "bulk" in single crystals (C-02, C-10, C-12).** The 26% shielding (Fig. 3a) is given without orientation, density or demagnetization correction; for the platelet shape the correction alone could make it ~11–22% (C-012). A positive, history-dependent background above Tc (4πχ ≈ +0.06), probably ferromagnetic, is not identified or subtracted, and a small M⊥ loop persists at 25 K (C-11). Torque, in arbitrary units, shows superconductivity in crystal S3 but not its volume fraction. The thermodynamic evidence comes from a pressed pellet, not the crystals. Resolution: corrected, background-subtracted shielding per crystal; Cp on a crystal assembly.

**(c) The 25% fraction depends on the phonon model (D-03, D-04).** γn = 86.6 mJ mol⁻¹ K⁻² comes from a γT + βT³ fit over 14–20 K at 14 T, about θD/20 (θD ≈ 329 K recomputed). Because γ0 ≈ 65 mJ mol⁻¹ K⁻² is fixed by the raw 2 K data, the fraction 1 − γ0/γn scales directly with γn (e.g., γn = 75 or 100 → ~13% or ~35%). No alternative lattice model or uncertainty is given. The entropy balance (D-08) shows self-consistency, not uniqueness. Resolution: fractions from alternative lattice models and windows, with an uncertainty.

**(d) Priority (E-02).** Ref. [8], despite "Bulk" in its title, is a thin-film paper (C-003). But a preprint posted four weeks earlier and not cited reports ambient-pressure superconducting signatures in bulk (La,Pr)4Ni3O8 and (La,Y)4Ni3O8 crystals, with low, non-percolative volume fraction (C-009). "First realization of bulk superconductivity" holds only if bulk means a substantial, thermodynamically visible fraction, and it inherits problem (a). Resolution: cite and distinguish arXiv:2609.19686.

## 4. Minor and cosmetic points

- C-11: the Fig. 3d caption says the loop "vanishes at 25 K"; the 25 K panel shows a small loop, as the main text ("significantly suppressed") implies. Contradicted by the figure.
- C-06, C-07: Jc = 5ΔM/(2R) is not a standard Bean form; with R from the combined mass of seven crystals it gives ~2,000 A cm⁻², whereas the standard sphere coefficient with the same inputs gives ~13,000 A cm⁻². Jc does not measure bulk volume, and the comparison with [36] has no number behind it (C-006).
- B-06: Hc2(0) of 34.2 and 41.5 T are GL extrapolations from data ≥ 0.78 Tc; WHH gives ~29 T and the Pauli limit is ~33.5 T, neither discussed.
- C-05: the 950 Oe "Hc1" is the minimum of the virgin curve (full penetration), without demagnetization correction.
- D-05: the shielding (crystals) and Cp (pellet) fractions come from different specimens and quantities; their agreement is not shown.
- D-06, D-07: Δ = 3.6 meV and 2Δ/kBTc = 4.8 depend on the background; an α above the BCS value is also produced by gap anisotropy (C-008), so "strong coupling" is not established.
- B-03, B-08, B-09, C-03: interpretations (density-wave origin of the 94 K anomaly, narrow window, cracks causing residual resistance, oxygen inhomogeneity limiting shielding) are offered without a measurement that tests them; B-08 rests on one or two crystals per temperature.
- B-04: field suppression of the resistive drop alone does not identify superconductivity; the conclusion holds through B-05 and C-01.
- E-03, E-05, E-06, E-07: E-03 omits the prior bulk preprint (C-009). [25] supports a narrower statement about spacer layers in films (C-005). [24] concerns trilayer Pr4Ni3O8 and makes no n = 5 prediction (C-004); it is also dated 2016 instead of 2017 and gives the first author as "Zhang, Y." (record: Junjie Zhang). [9] and [26] support the n = 5 filling argument (C-001, C-007). Whether [23] contains a superconductivity prediction was not checked (C-011, unverified).
- E-08: crystal sizes (~0.2 × 0.2 × 0.06 mm, cracked) do not support "sufficient volume for neutron scattering"; cleavability is not shown.
- No uncertainties are given for Tc, Hc2, Hc1, Jc, oxygen contents, shielding or fraction (A-06, Topic 8); Extended Data and a data statement are absent from the preprint.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [9] Pan et al. 2022 (C-001): supports its use (n = 5 film superconductivity, d8.8 filling).
- [8] Chow et al. 2025 (C-003): supports; a film result despite its title.
- [24] Zhang et al. 2017 (C-004): supports E-06 only in part (n = 3, conditional on electron doping) and does not support E-07 (nothing on n = 5); year misstated.
- [25] Ferenc Segedin et al. 2023 (C-005): supports in part (a-axis reorientation in films, not microcracks in bulk).
- [36] Liu et al. 2025 (C-006): could not judge the comparison; the abstract gives no Jc value.
- [17] Li et al. 2020 (C-002): supports E-04.
- [26] LaBollita & Botana (C-007) and [38] Johnston (C-008): read at abstract level for E-07 and D-07.
- [23] Lacorre 1992 (C-011): record only; unverified.
- Record checks of all 39 references with DOIs: 38 match, [24] has the wrong year. Corrections exist on [15], [25], [36]; none bears on the claims reviewed.

## 7. Methods

Synthesis and structure (Topic 1) are reported in reproducible detail and characterized by two independent probes; the phase fractions are in missing Extended Data. Oxygen content (Topic 2) is measured only as a powder average, which is the core gap. Transport (Topic 3) shows a clean zero in one crystal; geometry, yield and the 70-fold spread in normal-state resistivity are not addressed. Magnetization (Topic 4) lacks orientation, demagnetization and background treatment. Torque (Topic 5) usefully ties the magnetic transition to the zero-resistance crystal but is uncalibrated. Specific heat (Topic 6) is the strongest evidence, shown in raw data with entropy balance, but the fraction rests on one lattice model. Tc agrees across all probes and specimens (Topic 7). No quantity carries an uncertainty (Topic 8).

## 8. What would settle the open questions

There are no Critical findings. Most decisive first:

1. Phase attribution: refined T′ and second-phase fractions (ED Table 3) and oxygen contents for several reduction batches, set against the Cp or corrected shielding fraction of the same material; or a local oxygen measurement on crystal S3. (E-01, D-02, A-04, A-07)
2. Demagnetization- and background-corrected shielding fraction for single crystals, with orientation and density stated; subtraction of an over-reduced reference. (C-02, C-12)
3. The Cp fraction with alternative lattice models and windows and an uncertainty. (D-03, D-04)
4. Citation and discussion of arXiv:2609.19686 in the priority claim. (E-02, E-03)
5. Yield statistics: crystals measured per reduction temperature and how many reach zero resistance. (B-05, B-08)
6. The Jc formula's derivation and units, and per-crystal geometry. (C-06)

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: first bulk HPHT synthesis of La6Ni5O16 | established |
| A-03: reduction to T′ La6Ni5O12 | established |
| B-05: SC onset ~18 K with zero resistance (320 °C) | established |
| C-01: diamagnetic response at ~18 K | established |
| C-04: M(H) hysteresis of a type-II superconductor | established |
| C-09: torque hysteresis shows flux pinning | established |
| C-12: bulk SC in single crystals from magnetic data | established in part |
| D-01: field-suppressed Cp anomaly at ~18 K | established |
| D-02: Cp shows La6Ni5O12 is a bulk superconductor | established in part |
| D-04: superconducting fraction ≈ 25% | established in part |
| E-01: bulk ambient-pressure SC in La6Ni5O12 | established in part |
| E-02: first bulk nickelate SC at ambient pressure | established in part |
| E-09: unprecedented bulk sample platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | First bulk HPHT synthesis of La6Ni5O16 | 2 | Supported | none | Medium |
| A-02 | Monoclinic RP n = 5 structure | 2 | Supported | none | Medium |
| A-03 | T′ La6Ni5O12 after reduction | 2 | Supported | none | Medium |
| A-04 | Small fraction of partially reduced phase | 1 | Cannot Evaluate | Major | Medium |
| A-05 | Nominal Ni valence +1.2 | 1 | Supported | none | High |
| A-06 | TGA oxygen contents 13.1/12.7/12.2 | 1 | Supported | none | Medium |
| A-07 | TGA only slightly above intrinsic O12 | 2 | Unsupported | Major | Medium |
| B-01 | As-grown metallic, no anomaly | 1 | Supported | none | High |
| B-02 | 94 K hysteretic anomaly at 310 °C | 1 | Supported | none | High |
| B-03 | Density-wave-like origin of 94 K anomaly | 2 | Partially Supported | Minor | Medium |
| B-04 | Field response identifies SC | 1 | Partially Supported | Minor | High |
| B-05 | SC onset ~18 K, zero resistance | 2 | Supported | none | Medium |
| B-06 | Hc2 ≈ 34.2 T and 41.5 T | 2 | Partially Supported | Minor | Medium |
| B-07 | 330 °C insulating | 1 | Supported | none | High |
| B-08 | Narrow annealing window, O sensitivity | 2 | Partially Supported | Minor | Medium |
| B-09 | Residual resistance due to cracks | 1 | Unsupported | Minor | Medium |
| C-01 | Diamagnetic onset ~18 K | 2 | Supported | none | High |
| C-02 | Shielding fraction ~26% | 2 | Partially Supported | Major | Medium |
| C-03 | Fraction limited by O inhomogeneity | 2 | Unsupported | Minor | Medium |
| C-04 | M(H) type-II hysteresis | 1 | Supported | none | Medium |
| C-05 | Hc1 ≈ 950 Oe | 1 | Partially Supported | Minor | Medium |
| C-06 | Jc ≈ 2000 A cm⁻² | 1 | Unsupported | Minor | Medium |
| C-07 | Jc comparable to films, supports bulk | 2 | Unsupported | Minor | Medium |
| C-08 | Torque anomaly at ~18 K | 1 | Supported | none | High |
| C-09 | Torque hysteresis, flux pinning | 1 | Supported | none | Medium |
| C-10 | Torque verifies bulk SC | 2 | Partially Supported | Major | Medium |
| C-11 | Hysteresis vanishes at 25 K (caption) | 1 | Contradicted | Minor | Medium |
| C-12 | Bulk SC in single crystals | 2 | Partially Supported | Major | Medium |
| D-01 | Cp anomaly ~18 K, field-suppressed | 2 | Supported | none | High |
| D-02 | Cp shows bulk La6Ni5O12 SC | 2 | Partially Supported | Major | Medium |
| D-03 | Phonon background validated by 14 T fit | 1 | Partially Supported | Major | Medium |
| D-04 | γ0/γn ≈ 75%, fraction ≈ 25% | 2 | Partially Supported | Major | Medium |
| D-05 | Agreement with shielding fraction | 1 | Unsupported | Minor | Medium |
| D-06 | α-model Tc 17.5 K, Δ 3.6 meV | 2 | Partially Supported | Minor | Medium |
| D-07 | 2Δ/kBTc = 4.8, strong coupling | 2 | Unsupported | Minor | Medium |
| D-08 | Entropy balance validates fraction | 1 | Partially Supported | Minor | Medium |
| E-01 | Bulk ambient-pressure SC in La6Ni5O12 | 2 | Partially Supported | Major | Medium |
| E-02 | First bulk nickelate SC at ambient pressure | 2 | Partially Supported | Major | Medium |
| E-03 | All nickelate SC in films or under pressure | 1 | Partially Supported | Minor | High |
| E-04 | No SC in bulk 112 to 50.2 GPa | 1 | Supported | none | High |
| E-05 | Fluorite spacer prevents microcracks [25] | 1 | Partially Supported | Minor | Medium |
| E-06 | Multilayer SP SC predicted [23, 24] | 1 | Partially Supported | Minor | Medium |
| E-07 | Supports n = 5 doping prediction [24] | 2 | Partially Supported | Minor | Medium |
| E-08 | Crystals suited to neutron/NMR/STM/ARPES | 2 | Unsupported | Minor | Medium |
| E-09 | Unprecedented bulk sample platform | 2 | Partially Supported | Major | Medium |

Totals: 15 Supported, 20 Partially Supported, 8 Unsupported, 1 Contradicted, 1 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pan et al., Nat. Mater. 21, 160 (2022) | abstract | confirmed |
| C-002 | Li Q. et al., Commun. Mater. 1, 16 (2020) | full_text | confirmed |
| C-003 | Chow et al., Nature 642, 58 (2025) | abstract | confirmed |
| C-004 | Zhang et al., Nat. Phys. 13, 864 (2017) | full_text | confirmed |
| C-005 | Ferenc Segedin et al., Nat. Commun. 14, 1468 (2023) | full_text | confirmed |
| C-006 | Liu et al., Nat. Mater. 24, 1221 (2025) | abstract | confirmed |
| C-007 | LaBollita & Botana, PRB 105, 085118 (2022) | abstract | confirmed |
| C-008 | Johnston, Supercond. Sci. Technol. 26, 115011 (2013) | abstract | confirmed |
| C-009 | arXiv:2609.19686 (bulk (La,Pr/Y)4Ni3O8) | full_text | confirmed |
| C-010 | arXiv:2611.12788 (bulk La5Ni4O10) | full_text | confirmed |
| C-011 | Lacorre, J. Solid State Chem. 97, 495 (1992) | metadata | unverified |
| C-012 | Aharoni, J. Appl. Phys. 83, 3432 (1998) | abstract | confirmed |

## Appendix C: Limits of this review

- Extended Data Tables 1–3 and Extended Data Figs. 1–7 are referred to but not included in the preprint, and arXiv lists no ancillary files. A-04 is Cannot Evaluate for this reason; refinement statistics, EDS, and raw torque isotherms could not be checked.
- Ref. [23] was reached only as a bibliographic record (C-011). Refs. [8], [9], [26], [36], [38] were read at abstract level; [24] was read in its arXiv version, which may differ in detail from the published one.
- Values read from figures (ΔM, 4πχ, resistivities, Hc2 slope) carry reading errors of roughly 10%; the density 7.0 g/cm³ used for Jc is the reviewer's estimate because the lattice parameters are in the missing tables.
- The Bean-sphere coefficient used to check Jc was derived by the reviewer, not taken from a source opened in this run; the demagnetization factors were computed from Aharoni's expression as recalled, checked against the cube value (1/3) and the sum rule, with only the abstract of C-012 opened.
- Record checks used Crossref; only references the review relies on were opened beyond their records.
- The whole review was run by one agent without sub-agents (no sub-agent tool was available), so Phase 7 was not done in a fresh context.
