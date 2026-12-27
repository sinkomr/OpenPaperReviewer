# Review of "Emergent magnetism, heavy electrons and pressure-induced reentrant superconductivity in the iron substituted 4d transition-metal sulfides"

| | |
|---|---|
| Paper | arXiv:2609.12351v1 (11 Sep 2026) |
| Notices on the paper | none found on the arXiv listing; the published version (doi:10.1002/advs.77431) could not be checked (host not reachable from this run) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

No Supporting Information was available: the arXiv PDF contains only the main text and four figures, the listing has no ancillary files, and the publisher page could not be reached. Claims whose evidence is only in the SI (Figs. S1–S18) are marked Cannot Evaluate. Four outside sources were reached only as bibliographic records and remain unverified (Appendix B); no negative verdict rests on them.

## 1. Summary

The paper reports a substitution series Rh17-xFexS15 (x = 0–0.67). Fe suppresses ambient-pressure superconductivity, produces glassy magnetic freezing, and raises the low-temperature C/T to 312 mJ mol⁻¹ K⁻² at x = 0.67. In the two doped samples measured, resistive superconductivity with Tc ≈ 4–5 K appears above ≈ 80 GPa. From this the paper concludes that Rh17S15 hosts novel intrinsic ferromagnetism, heavy d electrons second only to LiV2O4, and superconductivity likely mediated by spin fluctuations. The measurements themselves are mostly clear and support the observations: the Tc suppression, the spin freezing, the rising C/T, the high-pressure zero-resistance transitions and the P1/P2 crossovers in x = 0.67. The interpretive layer does not follow from them. The single most important reason is that the γ enhancement is not separated from the magnetic heat capacity of the Fe moments that freeze inside the fit window. In addition, the "second only to LiV2O4" ranking holds only per 32-atom formula unit (per transition-metal atom γ is ≈ 18 against 210 mJ mol⁻¹ K⁻²), and no measurement in the paper tests the pairing mechanism.

**In plain language.** The authors replaced a little of the rhodium in a natural superconducting mineral with iron and studied what changed. They clearly show that iron weakens the superconductivity, makes the iron magnetic moments freeze into a disordered pattern at a few kelvin, and that very high pressure brings superconductivity back. Their bigger conclusions are not demonstrated by these measurements: that the electrons become exceptionally "heavy", that the parent compound is intrinsically ferromagnetic, and that magnetism is what pairs the electrons. The frozen iron moments can mimic heavy electrons in a heat-capacity measurement, and the record ranking depends on counting per chemical formula that contains 17 metal atoms.

## 2. What the paper establishes

- **Sample series and structure (A-01, A-02 in part, A-03 in part).** Compositions x = 0–0.67 from EDX/EPMA, micron-scale homogeneity, and retention of the Pm-3m structure without percent-level secondary phases (x = 0 and 0.67).
- **Computed flat bands (A-04).** DFT shows flat segments and DOS peaks within ±0.05 eV of EF.
- **Suppression of SC by Fe (B-01, B-02).** Onset Tc falls from 5.3 K (x = 0) to 1.85 K (x = 0.48); the specific-heat jumps show bulk SC for x = 0 and 0.10.
- **Hall sign (B-03)** negative for all x at 10 K.
- **Parent γ (C-01)** = 113 mJ mol⁻¹ K⁻², in line with 108 and 117 reported by others [C-001, C-009]; ΘD and λe-p values recompute from the stated formulas (C-06, C-07).
- **Glassy freezing (D-06, D-07, D-09).** ZFC/FC bifurcation for x ≥ 0.27 with Tf = 2.7–7.0 K; for x = 0.67 a frequency-dependent χ′ peak (δTf ≈ 0.03, computed here); hysteresis at 2 K with Hc up to 1800 Oe.
- **A weak FM-like loop at 300 K in the parent (D-02)**, Hc = 75 Oe.
- **High-pressure superconductivity in transport (E-02, E-04).** For x = 0.27, Tc ≈ 4–5 K above ≈ 80 GPa, higher than the ambient ≈ 2 K. For x = 0.67, a pressure-induced zero-resistance state from ≈ 90 GPa with Tc rising to 4.5 K at 130.9 GPa.
- **Electronic crossovers at P1 ≈ 19 GPa and P2 ≈ 86 GPa (E-08)**, seen together in R(T), the Hall slope and MR for x = 0.67.

Methods done well: dense pressure sampling up to 131 GPa with Hall and MR at each pressure; consistent cross-checks between transport, magnetization and heat capacity at ambient pressure; the arithmetic of the derived quantities (ΘD, λe-p, TF, 1.84Tc) recomputes.

## 3. Main problems

### 3.1 Critical

#### I-1: The pairing mechanism is not tested (F-02, C-09, E-07)

The abstract concludes that superconductivity is "likely mediated by the intrinsic spin fluctuations and may thus be unconventional" (F-02). The four supports offered do not test this. The Uemura position (Fig. 2j) depends on a single-band TF from Hall and γ data and does not test pairing (C-09). The Hc2(0) = 9.9 T "above the Pauli limit" is a GL extrapolation (E-07): measured Hc2 stays ≤ 6 T (Fig. 4g inset); the WHH estimate 0.69Tc|dHc2/dT| ≈ 7.5 T is below the weak-coupling limit of 8.3 T; and the strong-coupling-corrected limit 1.84Tc(1+λ)^½ [C-001] is ≈ 10.1–10.4 T, above 9.9 T. The high-pressure superconductivity is resistive only (I-7). Tc falls monotonically as Fe moments and glassy freezing are added (Fig. 3d), which is what magnetic pair breaking would do. Spin fluctuations are not measured anywhere. Independent penetration-depth evidence for nodal pairing in the parent exists [C-006], but the paper does not use it, and it does not concern spin-fluctuation mediation in the doped series. *Resolved by:* NMR 1/T1T or inelastic neutron scattering for spin fluctuations, and gap-structure measurements on the doped samples.

### 3.2 Major

#### I-2: γ and m* enhancements are not separated from magnetic heat capacity and rest on a single-band Hall analysis (C-03, C-04, B-04)

The fitted γ rises where spin freezing appears, and is largest (312 mJ mol⁻¹ K⁻²) for the sample with the highest Tf (7.0 K, inside the 2–15 K fit window of Fig. 2g). Eq. (1) has no magnetic term, no C(T) in field is shown and the fit ranges are only in the SI. The magnetic entropy of 0.67 Fe per formula unit is ≥ 3.9 J mol⁻¹ K⁻¹ for S = ½. Spread over 0–15 K, that corresponds to γmag ≈ 0.26 J mol⁻¹ K⁻², as large as the excess γ (≈ 0.19) (C-04). This holds for any S and within a factor of 3 in the fraction of entropy released in the window. In a related d-electron spin-glass metal, C/T maxima track the freezing temperature [C-002]. The m* values use ne = 1/(eRH). The Hall-derived ne rises by ≈ 1 electron per formula unit between x = 0.10 and 0.27, though Fe removes electrons; Rh17S15 is a compensated multiband metal [C-001] (B-04). One plotted m* (x = 0.48) does not follow from its own γ and ne (C-03). *Resolved by:* C(T, H) to 0.4 K with an entropy balance, and a two-band Hall analysis.

#### I-3: "Second only to LiV2O4" depends on normalization per 32-atom formula unit (C-05)

Per formula unit, 312 does fall between LiV2O4 (420 [C-004]) and the runners-up at 280 (In-doped YMn2Zn20 [C-002]) and 270 (Cr-doped CsFe2As2 [C-003]). Per transition-metal atom, the values are 210, 140, 135, and ≈ 18 mJ mol⁻¹ K⁻² for Rh16.33Fe0.67S15. As a measure of mass enhancement, which "heavy-fermion" ranking implies, the material is an order of magnitude below the others. The same point applies to C-02's comparison with f-electron heavy fermions. *Resolved by:* γ per transition-metal atom and γ/γband, with the electronic γ established as in I-2.

#### I-4: Kondo-lattice coherence at T* = 7 K is not established (B-08)

In x = 0.27, a ≈ 0.2% resistivity drop below 7 K is read as Kondo-lattice coherence. The moments are ≈ 1.6% of transition-metal sites, not a lattice. The same sample freezes at Tf = 2.7 K (T* ≈ 2.6 Tf) and becomes superconducting at ≈ 2 K. Spin freezing, superconducting fluctuations or inter-impurity interactions would all produce a maximum, and none is tested. The lnT upturn spans only half a decade (B-05), and negative MR also appears in samples without an upturn (B-07). *Resolved by:* ρ(T) in fields that suppress SC and shift Tf.

#### I-5: The weak ferromagnetism of the parent is not shown to be intrinsic (D-01, D-04)

The 300 K FM moment is ≈ 1 × 10⁻⁴ µB per formula unit (Fig. 3e), equivalent to ≈ 1 ppm by weight of metallic Fe. EDX and XRD are about 10³ times less sensitive. Naren et al. found impurity signals "at few ppm levels" in the sister compound [C-001]. The argument that the loop's disappearance with Fe doping proves an intrinsic origin does not hold: the doped crystals are separate growths, and Fig. 3f is normalized against a growing Fe paramagnetic background. The MOKE loops are uncalibrated (D-03). Weak FM in Rh17S15 was also reported before (ref. 19), so "novel" refers to the doping study. *Resolved by:* zero-field µSR or NMR on the parent, or ppm-level chemical analysis across growth batches.

#### I-6: The spin-glass mechanism and its link to the parent's ferromagnetism are asserted (D-08)

Glassy freezing is shown. "Competing ferromagnetic and antiferromagnetic exchange" is not measured: no Curie-Weiss θ, memory/aging or dynamics fits for any doped sample. The low-temperature glass (Tf = 3–7 K) is not linked by any measurement to the parent's 300 K weak FM. δTf ≈ 0.03 and Hc = 1800 Oe point to a cluster glass (D-07, [C-007]). The same abstract calls the system "frustration-free" (F-03), which sits in tension with a competing-exchange glass. *Resolved by:* Curie-Weiss analysis and ac-χ dynamics for two compositions.

#### I-7: High-pressure superconductivity: initial suppression unresolved, pristine data imported (E-01, E-05)

The pressure runs start at 2 K, while the ambient Tc of x = 0.27 is ≈ 2.0 K. "Rapidly suppressed" therefore cannot be resolved (E-01, Fig. 4b caption, Fig. 4c). x = 0.67 has no ambient SC, so its high-pressure SC is induced, not reentrant. The pristine high-pressure behaviour is taken from ref. 19 (record only in this run) and not shown (E-05). The superconducting volume fraction is not measured; the paper's "bulk nature … confirmed" from Hc2 and I–V curves (E-06) is an overstatement, but Minor, because the abstract claims only zero-resistance superconductivity. *Resolved by:* DAC runs below 2 K, and ac susceptibility in the cell.

#### I-8: The topological classification is inconsistent with the crystal symmetry (A-06, F-01)

The stated Z2 indices (1; 011) have v1 ≠ v2 = v3, but in cubic Pm-3m the kx = π, ky = π and kz = π planes are related by the threefold axis and must share one 2D invariant. The weak indices are the Miller indices of a reciprocal lattice vector [C-005], and under a cubic point group only (000) and (111) are allowed (A-06). The WCC plots and irreps are not shown (A-07). Separately, the abstract's "γ arising from the flat topological band and many-body correlations" (F-01) counts the flat band twice: it is already in the DFT γ of 35.2. The paper's own λe-p ≈ 0.57 accounts for a factor 1.57 of the 3.2 enhancement, and with the earlier published band DOS [C-001] the residual is ≈ 1. *Resolved by:* WCC plots in the cubic cell with the band index and SOC setting stated, and the Wilson ratio.

## 4. Minor and cosmetic points

- A-02, A-03: homogeneity and phase purity hold at micron and percent sensitivity, not at the ppm or nanoscale level relevant to I-5 and I-6.
- A-05: the "3 times larger" ratio includes electron–phonon renormalization; another DFT DOS gives ≈ 1.8 [C-001].
- A-07, B-06, D-10, E-03: evidence only in the unavailable SI (enforced-semimetal irreps; EEI/WL exclusion; Curie-Weiss data, for which a sharp-DOS Pauli explanation is on record [C-001]; high-P XRD for the parent only).
- B-05, B-07: lnT over half a decade; negative MR present also without an upturn; the 33 K minimum is not TK.
- C-02: comparison with f-electron heavy fermions per formula unit (see I-3).
- C-08: the text says "x ≤ 0.67" lie in the Uemura band; x = 0.67 is not superconducting and is not plotted.
- D-03: MOKE in arbitrary units, labelled as rotation angle in the text.
- D-05: normalized 300 K loops; absolute moments not shown.
- D-11: "0.1 µB" target unclear against the measured 10⁻⁴ µB/f.u.; a moment appearing only at U ≈ 6 eV does not show correlation-driven moments.
- E-06: "bulk nature … confirmed" rests on Hc2 and I–V curves, which filamentary superconductivity shares; the abstract's "reentrant superconductivity" rests on zero resistance and stands (severity lowered in Phase 7).
- E-09: "insulator" for a ≤ 15% resistance upturn; better described as a metal–weakly-nonmetal crossover.
- F-03: "frustration-free" asserted from cubic symmetry.
- F-04: 0.67 Fe per 17 TM atoms shifts the d count by ≈ 0.04, not toward half-filling.
- F-05: significance statement not testable as written.
- F-06: the cited source supports "highest-Tc superconducting mineral compound", not "all naturally occurring superconductors" [C-006].
- Cosmetic: x = 0.09 vs 0.10 (Fig. 3f); 85.57 vs 85.75 GPa (Fig. 4f caption); 121.91 vs 121.92 GPa (Fig. 4d); Fig. 3 caption labels panel d as "f"; Fig. S17 cited for two different contents; reference author names garbled in refs. 43 ("Xiao-Wen, J." for Jia, X.-W.) and 56 ("I., A. V." for Anisimov, V. I.); doubled "https://doi.org/" prefixes; one m* point (x = 0.48) inconsistent with its γ and ne (C-03).

## 6. References

- Supports: ref. 8 (Okamoto, C-002) for a large γ in a d-electron compound, which also shows C/T tied to spin-glass freezing; ref. 45 (Nie, C-009) for the parent's γ.
- Supports in part: ref. 22 (Naren, C-001): its band-structure ratio is ≈ 1.7 with λ ≈ 0.7, not 3–5. Ref. 17 (Kim, C-006): it supports the highest Tc among superconducting mineral compounds, not all naturally occurring superconductors. Ref. 64 (Crispino, C-003): its scenario needs doping more than ten times larger.
- Could not access: ref. 19 (Xu 2025, C-010), sole support for the pristine reentrant SC and the earlier weak FM; ref. 46 (Kondo 1997, C-011), whose value was confirmed through C-004.
- Outside sources the review brings in: Kondo, Johnston & Miller 1999 (C-004), Fu, Kane & Mele 2007 (C-005), Gupta et al. 2023 (C-007), all read in full; Ford & Mydosh 1976 (C-008), record only, used only as a hypothesis in B-08.
- Record check of the paper's 61 DOIs: 59 match; 2 first-author mismatches (refs. 43, 56); no notices.

## 7. Methods

- Specific heat (Topic 1): sound for x ≤ 0.10. For x ≥ 0.27, the magnetic contribution is not separated (I-2).
- Hall-derived quantities (Topic 2): the single-band analysis is doubtful in a compensated metal; no uncertainties.
- Weak-FM detection (Topic 3): the loop is clear, but there is no impurity control at the ppm level and the series is normalized.
- Spin-glass characterization (Topic 4): freezing is clear; dynamics and exchange sign are not analysed.
- High-pressure transport (Topic 5): dense, coherent data. Gaps: pressure calibration not stated; 2 K base temperature; no susceptibility in the cell; Hc2 extrapolated.
- DFT/topology (Topic 6): flat bands shown; Z2 indices inconsistent with symmetry; settings only in the SI.
- Sample characterization (Topic 7): adequate at percent level; no probe of Fe environment.
- Uncertainty, replication, availability (Topic 8): almost no uncertainties, sample counts not stated, no data statement, SI absent from the preprint.

## 8. What would settle the open questions

1. **(Resolves I-1, Critical.)** A direct probe of spin fluctuations (NMR 1/T1T, inelastic neutrons) and of the gap structure (penetration depth) in a doped superconducting sample; Hc2 at 121.92 GPa measured to fields above 9 T or temperatures below 1 K.
2. C(T, H) for x = 0.48 and 0.67 to 0.4 K in 0–9 T, with the magnetic entropy compared with xR ln(2S+1) (I-2, I-3).
3. Zero-field µSR on the parent, or ICP-MS at the ppm level with absolute FM moments over several growth batches (I-5).
4. ac susceptibility in the DAC at ≈ 120 GPa, and R(T) below 2 K at intermediate pressures for x = 0.27 (I-7).
5. A two-band analysis of ρyx(H) and MR, or quantum-oscillation carrier counts (I-2).
6. WCC plots and irreps in the cubic cell (I-8).
7. Curie-Weiss θ, ac-χ dynamics and memory/aging for two compositions (I-6).
8. ρ(T) of x = 0.27 in fields that shift Tf and suppress SC (I-4).
9. Posting the Supporting Information with the preprint.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: novel ferromagnetism in Rh17S15 | established in part |
| F-01: enhanced γ from the flat topological band and many-body correlations | established in part |
| D-08: Fe substitution gives a spin glass from competing FM/AFM exchange | established in part |
| C-03: Fe doping enhances γ and m* | established in part |
| C-04: γ = 312 mJ mol⁻¹ K⁻², m* = 45 m0 at x = 0.67 | established in part |
| C-05: second only to LiV2O4 | established in part |
| E-05: SC first suppressed, then reentrant under pressure in pristine and doped samples | established in part |
| F-02: SC likely mediated by spin fluctuations, may be unconventional | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDX composition x = 0–0.67 | 1 | Supported | none | Medium |
| A-02 | Homogeneous elemental distribution | 1 | Partially Supported | Minor | High |
| A-03 | Structure retained, no impurity phases | 1 | Partially Supported | Minor | High |
| A-04 | Flat bands, vHs near EF | 1 | Supported | none | Medium |
| A-05 | γexp three times DFT, strong correlations | 2 | Partially Supported | Minor | Medium |
| A-06 | Z2 indices (1; 011) | 2 | Contradicted | Major | High |
| A-07 | Enforced semimetal | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Tc suppressed 5.3 → 1.85 K | 1 | Supported | none | Medium |
| B-02 | Bulk SC jump for x = 0, 0.10 | 1 | Supported | none | High |
| B-03 | Negative, quasi-linear Hall | 1 | Supported | none | High |
| B-04 | Single-band ne and its trend | 2 | Partially Supported | Major | Medium |
| B-05 | lnT upturn, Kondo-like | 2 | Partially Supported | Minor | Medium |
| B-06 | EEI and WL excluded | 2 | Cannot Evaluate | Minor | Low |
| B-07 | Negative MR, Kondo onset at minimum | 2 | Partially Supported | Minor | Medium |
| B-08 | T* = 7 K Kondo coherence | 3 | Unsupported | Major | Medium |
| C-01 | γ = 113 for parent | 1 | Supported | none | High |
| C-02 | γ = 200 comparable to f-electron HF | 2 | Partially Supported | Minor | High |
| C-03 | Fe enhances γ and m* | 2 | Partially Supported | Major | Medium |
| C-04 | γ = 312, m* = 45 m0 at x = 0.67 | 2 | Partially Supported | Major | Medium |
| C-05 | Second only to LiV2O4 | 3 | Partially Supported | Major | High |
| C-06 | ΘD trend | 1 | Supported | none | Medium |
| C-07 | λe-p mirrors Tc | 1 | Supported | none | High |
| C-08 | x ≤ 0.67 in unconventional regime | 2 | Partially Supported | Minor | High |
| C-09 | Uemura position suggests unconventional SC | 3 | Unsupported | Major | Medium |
| D-01 | Novel ferromagnetism in Rh17S15 | 3 | Partially Supported | Major | Medium |
| D-02 | 300 K loop, Hc = 75 Oe | 1 | Supported | none | High |
| D-03 | MOKE corroboration | 2 | Partially Supported | Minor | Low |
| D-04 | WFM intrinsic, not impurities | 3 | Unsupported | Major | Medium |
| D-05 | WFM weakens, vanishes at x = 0.67 | 1 | Partially Supported | Minor | High |
| D-06 | ZFC/FC bifurcation, peak at Tf | 1 | Supported | none | High |
| D-07 | Frequency-dependent χ′ | 1 | Supported | none | Medium |
| D-08 | Spin glass from competing FM/AFM | 2 | Partially Supported | Major | Medium |
| D-09 | Hysteresis and Hc at 2 K | 1 | Supported | none | High |
| D-10 | Curie-Weiss local Rh moments | 2 | Cannot Evaluate | Minor | Low |
| D-11 | DFT+U, U ≈ 6 eV, correlations | 2 | Unsupported | Minor | Medium |
| E-01 | SC of x = 0.27 rapidly suppressed | 2 | Unsupported | Major | High |
| E-02 | SC reemerges above 80 GPa, higher Tc | 2 | Supported | none | Medium |
| E-03 | Structural transition ruled out (XRD) | 2 | Cannot Evaluate | Minor | Low |
| E-04 | SC in x = 0.67 from 85.57 GPa to 4.5 K | 2 | Supported | none | Medium |
| E-05 | Suppressed then reentrant SC, pristine and doped | 2 | Partially Supported | Major | High |
| E-06 | Bulk SC from Hc2 and I–V | 2 | Unsupported | Minor | High |
| E-07 | Hc2(0) above Pauli, unusual SC | 2 | Unsupported | Major | High |
| E-08 | P1, P2 in α and MR | 1 | Supported | none | High |
| E-09 | Metal–insulator–metal transitions | 2 | Partially Supported | Minor | High |
| F-01 | γ from flat topological band and correlations | 2 | Partially Supported | Major | Medium |
| F-02 | SC mediated by spin fluctuations | 3 | Unsupported | Critical | Medium |
| F-03 | Frustration-free | 2 | Unsupported | Minor | Medium |
| F-04 | Fe pushes toward half-filling | 2 | Unsupported | Minor | High |
| F-05 | New paradigm | 2 | Unsupported | Minor | Medium |
| F-06 | Highest Tc of natural superconductors | 1 | Partially Supported | Minor | Medium |

Counts: 15 Supported, 19 Partially Supported, 11 Unsupported, 1 Contradicted, 4 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Naren et al., Supercond. Sci. Technol. 24, 105015 (2011) (ref. 22) | full_text | confirmed |
| C-002 | Okamoto et al., J. Phys. Soc. Jpn. 79, 093712 (2010) (ref. 8) | full_text | confirmed |
| C-003 | Crispino et al., Phys. Rev. Lett. 134, 076504 (2025) (ref. 64) | full_text | confirmed |
| C-004 | Kondo, Johnston & Miller, Phys. Rev. B 59, 2609 (1999) | full_text | confirmed |
| C-005 | Fu, Kane & Mele, Phys. Rev. Lett. 98, 106803 (2007) | full_text | confirmed |
| C-006 | Kim et al., Commun. Mater. 5, 17 (2024) (ref. 17) | full_text | confirmed |
| C-007 | Gupta et al., Phys. Rev. B 108, 054405 (2023) | full_text | confirmed |
| C-008 | Ford & Mydosh, Phys. Rev. B 14, 2057 (1976) | metadata | unverified |
| C-009 | Nie et al., Phys. Rev. B 111, 174505 (2025) (ref. 45) | full_text | confirmed |
| C-010 | Xu et al., Phys. Rev. B 111, L161113 (2025) (ref. 19) | metadata | unverified |
| C-011 | Kondo et al., Phys. Rev. Lett. 78, 3729 (1997) (ref. 46) | metadata | unverified |
| C-012 | Uemura et al., Phys. Rev. Lett. 62, 2317 (1989) (ref. 49) | metadata | unverified |

## Appendix C: Limits of this review

- No Supporting Information (Figs. S1–S18, Experimental Section, fit ranges, EEI/WL analysis, DFT settings) was available; claims resting on it are Cannot Evaluate, and several Partially Supported verdicts could change if the SI answers the open points.
- The published version (Advanced Science, doi:10.1002/advs.77431) and its notices could not be checked.
- Ref. 19, the paper's own earlier work on the parent under pressure, could not be read; the pristine part of E-05 is unchecked.
- Values read from plots carry the reading uncertainties given in `00_extraction.md`; the figure images are embedded at 200 dpi.
- Order-of-magnitude estimates in C-04 (magnetic entropy), D-03 (Kerr rotation) and D-04 (impurity equivalent) rest on stated assumptions, and are hypotheses for an expert to check.
- No raw data were available; nothing was reanalysed beyond values read from figures.
