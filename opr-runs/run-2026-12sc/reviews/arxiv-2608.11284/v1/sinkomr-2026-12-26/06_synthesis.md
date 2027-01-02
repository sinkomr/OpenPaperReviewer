# Review of "Discriminating superconducting fluctuations from the pseudogap in Bi2Sr2Can−1CunO2n+4+δ (n = 2, 3): A magnetotransport study"

| | |
|---|---|
| Paper | arXiv:2608.11284v1 (listed as published: Phys. Rev. B 114, L200501; the published text was not read) |
| Notices on the paper | none found (arXiv listing and Crossref) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures resistivity, Hall effect and magnetoresistance in five Bi-2212 and four Bi-2223 crystals and argues that the pseudogap is not produced by superconducting fluctuations. The T² Hall angle holds in every crystal, and the modified Kohler rule collapses the magnetoresistance above an onset in the eight crystals shown. Over much of the doping range the resistive pseudogap temperature lies well above the fluctuation onset. The statement that the two are "clearly distinct" does not hold for the two most overdoped Bi-2212 crystals, and an earlier study cited by the paper reports that they merge there. The fluctuation onsets rest on thresholds at or below the noise, the gap values in the scaling plot come partly from a compilation in the cited source, with one point lower than that compilation, and the pairing interpretation is a possibility that these data do not test.

**In plain language.** Some copper-oxide superconductors lose part of their electronic states well above the temperature where they superconduct. The authors ask whether this is an early form of superconductivity that flickers above the transition. Their measurements show that, for many of their samples, the two effects start at clearly different temperatures, but not for all of them. Their proposed alternative explanation is plausible but not demonstrated.

## 2. What the paper establishes

- Strong temperature dependence of ρab and RH of the known pseudogap kind (B-01), with the Bi-2212 Hall coefficient close to La-based cuprate data (B-02).
- cot θH ∝ T² in all nine crystals over the measured range (B-05).
- MR ∝ tan²θH above an onset, unchanged through the pseudogap temperature for Bi-2212 p = 0.179 and Bi-2223 p = 0.17 (C-02), where ordinary Kohler scaling fails (C-03). This is the most direct evidence that the pseudogap opening leaves the fluctuation magnetoresistance untouched.
- An extra magnetoresistance near Tc that is consistent with superconducting fluctuations (C-04).
- Threshold sensitivity of the deviation-based pseudogap temperatures is shown (A-02), and ρc gives an independent check for five crystals.
- A broader pseudogap region in Bi-2223 than in Bi-2212 (A-06).
- The cited statements on Kontani's theory and on Hg-1201 are accurate (F-01, F-02), and charge order is reasonably argued not to be the primary origin (E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The two temperatures are not distinct at high doping, and the conclusion is stated too broadly (D-01, D-02)

For Bi-2212 p = 0.206 and 0.220 the pseudogap temperature and fluctuation onset are 108 against 97 K and 95 against 90 K, with pseudogap error bars of about ±15 K (SM Fig. 4a; SM Fig. 7d shades a narrower range). The authors' earlier study of the same Bi-2212 series states that for p > 0.19 the two temperatures approach and coincide at p ≈ 0.21 [C-001]. The separation is clear for Bi-2223 and for Bi-2212 up to p = 0.18, marginal at 0.194. "Unambiguously demonstrate" is stronger than this, and a probe of Gaussian-type fluctuations does not bound phase-incoherent pairs below its detection floor. What would resolve it: a more sensitive fluctuation probe on the overdoped crystals, or a conclusion limited to the dopings where the onsets separate.

#### I-2: The fluctuation onsets are limited by noise and threshold (C-06, C-07)

The 10 % criterion is applied to slopes with 10–20 % error bars; at the quoted onset for Bi-2223 p = 0.17 and 0.20 the excess is about one error bar or less (SM Fig. 7). The 1 % derivative criterion is below the scatter of the Bi-2223 data, about ±2 % to ±8 % (SM Fig. 9), so the agreement between the two methods is not the independent confirmation it is presented as. SM Fig. 4 also compares the two at p = 0.206, for which no magnetoresistance data are shown. No threshold sweep is given. What would resolve it: repeat sweeps, a stated noise floor and fitted onsets with uncertainties. The quoted values are best read as temperatures below which fluctuations are detectable.

#### I-3: "All dopings" goes beyond the magnetoresistance shown (C-01)

No magnetoresistance is shown for Bi-2212 p = 0.206, and for p = 0.126 the data stop at 160 K, below its T** of 206 K, so the rule is not tested across the pseudogap temperature there. What the data support is the modified Kohler rule above the fluctuation onset in eight crystals. What would resolve it: the two missing datasets.

#### I-4: The gap-scaling argument (E-02, E-03)

The abstract says the onsets scale with the "pseudogap magnitudes", but Δ0 is the node-extrapolated (superconducting or pairing) gap, which Ref. [49] distinguishes from the antinodal pseudogap Δ* [C-003]. The ratios 2Δ0/kBT** run from 3.5 to 6.1 (mean about 4.9) against 4.3 for mean-field d-wave, with no uncertainty on the line. A proportionality between two quantities that both fall with doping does not show that T** is a pairing temperature, and the source's own compilation shows Bi-2212 Δ0 roughly flat up to p ≈ 0.19 while T* falls. What would resolve it: tabulated Δ0 and Δ* fitted against T** with uncertainties.

#### I-5: Preformed pairs in the BCS–BEC regime (E-06)

No coherence length, pair spacing, chemical potential or pair signal is measured, and the paper notes that ARPES does not show the expected chemical-potential behaviour. The wording is hedged. The data leave preformed pairing open; they do not favour it over other non-fluctuation origins.

## 4. Minor and cosmetic points

- A-01: with Tcmax = 76.0 K, p = 0.126 gives Tc = 68.7 K, not 72 K; 72 K would give p = 0.135.
- A-03: for Bi-2212 p = 0.179 and Bi-2223 p = 0.20 the dρab/dT "minimum" is a flat stretch; the values lean on ρc.
- A-04: ρab and ρc agreement covers five crystals, not all.
- A-05: the STS comparison pairs different dopings (180 K at p = 0.179 against 180 K at p ≈ 0.14) [C-006].
- A-07: no data above 300 K support "T-linear behavior appearing only above room temperature".
- A-08: methods give 14 T; SM Fig. 9(c) uses 17.5 T; SM Fig. 9(b) compares 1 T, not 0 T, with 14 T.
- B-03: RH rises by 1.3 from 300 to 200 K, against 1.5 for T⁻¹.
- B-04: the interlayer-magnetism explanation of the overdoped Hall coefficient is untested.
- B-06: Hall-angle data do not reach below T** for p = 0.220.
- B-09: of Eqs. (1)–(4) only (3) and (4) are tested; (1) and (2) depend on an unmeasured ξAF.
- B-07, B-08: T² resistivity over 130–140 K with a free offset does not identify an exponent, and the constant-ξAF reconciliation is an assumption.
- E-01: the gap values trace to Ref. [49] and its compilation [C-003], but the selection is not stated, and 30 meV at p = 0.194 lies below the compiled points near p = 0.19 (about 35–42 meV).
- C-05: the Aslamazov–Larkin assignment is not tested, and Ref. [24] argues for other terms [C-002].
- C-08: "MR does not depend on ξAF" conflicts with Eq. (4); MR/tan²θH is what does not.
- C-09: charge order is disfavoured, not ruled out.
- E-04: charge order is reported in overdoped Bi2201 [C-004], against "disappears".
- Cosmetic: SM Fig. 8 caption repeats panel letter (a); "[URL]" placeholder in Ref. [29].

## 6. References

Refs. [24], [26] support their use. Ref. [28] supports the definitions and numbers but reports the merging of the two temperatures. Ref. [49] supports the 2Tc pairing gap and, in its preprint, supplies or compiles the gap values apart from the p = 0.194 point. Ref. [34] uses a different pseudogap temperature and does not show merging at p ≤ 0.22. Ref. [14] gives a ξAF⁴ dependence of the MR. Ref. [47] covers underdoped and optimal Bi2201 only. SM Ref. [11] gives the quoted temperatures at other dopings. All were read as arXiv versions. Refs. [50], [51] and most background references were not opened.

## 7. Methods

Crystal preparation and annealing are well documented, and two observables are used for each onset temperature. The weak points are the noise floor of the fluctuation onsets, missing magnetoresistance for one doping, unstated field ranges and baseline fit ranges, one inconsistent doping value, and data available only on request.

## 8. What would settle the open questions

1. Fluctuation onsets with a measured noise floor and threshold sweep, or a more sensitive probe (torque magnetometry, high-frequency conductivity), on Bi-2212 p = 0.206 and 0.220. **This is the smallest set that would settle I-1 and I-2.**
2. Magnetoresistance for p = 0.206, and for p = 0.126 above 210 K.
3. A table of Δ0 and Δ* with primary sources, interpolation and uncertainties, and a fit of each against T**.
4. ρc for the other four crystals.
5. A direct pairing probe tracking T** for the preformed-pair proposal.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: strong pseudogap-induced T dependence | established |
| B-05: T² Hall angle at all dopings | established |
| C-01: modified Kohler rule at all dopings | established in part |
| D-01: onsets clearly distinct | established in part |
| D-02: pseudogap does not arise from fluctuations | established in part |
| E-02: scaling with the gap, d-wave-like factor | established in part |
| E-06: preformed pairs in BCS–BEC crossover | established in part |

For E-06, "in part" means only that preformed pairing remains a possibility.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bi-2212 doping from Tc | 1 | Partially Supported | Minor | High |
| A-02 | 1 % deviation temperatures | 1 | Supported | none | High |
| A-03 | Derivative minima as T**upper | 1 | Partially Supported | Minor | Medium |
| A-04 | ρab and ρc determinations agree | 1 | Partially Supported | Minor | High |
| A-05 | Agreement with STS | 1 | Partially Supported | Minor | High |
| A-06 | Wider pseudogap region in Bi-2223 | 1 | Supported | none | Medium |
| A-07 | Linear resistivity only above room temperature | 1 | Unsupported | Minor | High |
| A-08 | Measurement configuration | 1 | Partially Supported | Minor | High |
| B-01 | Strong temperature dependence from the pseudogap | 1 | Supported | none | Medium |
| B-02 | Hall coefficient resembles LSCO | 1 | Supported | none | Medium |
| B-03 | Inverse-temperature rise of RH | 1 | Partially Supported | Minor | Medium |
| B-04 | Hall enhancement from interlayer magnetism | 2 | Unsupported | Minor | Medium |
| B-05 | T² Hall angle at all dopings | 1 | Supported | none | High |
| B-06 | T² Hall angle across T**upper | 1 | Partially Supported | Minor | High |
| B-07 | T² resistivity in underdoped Bi-2223 | 2 | Unsupported | Minor | Medium |
| B-08 | Fermi-liquid-like behaviour within strange metal | 2 | Unsupported | Minor | Medium |
| B-09 | Strange metal obeying Eqs. (1)–(4) | 2 | Partially Supported | Minor | Medium |
| C-01 | Modified Kohler rule at all dopings | 2 | Partially Supported | Major | High |
| C-02 | Collapse across T**upper at optimal doping | 2 | Supported | none | High |
| C-03 | Conventional Kohler rule is violated | 1 | Supported | none | High |
| C-04 | Excess MR from superconducting fluctuations | 1 | Supported | none | Medium |
| C-05 | Specifically the Aslamazov–Larkin term | 2 | Unsupported | Minor | Medium |
| C-06 | Threshold definition of Tscf | 2 | Partially Supported | Major | High |
| C-07 | Zero-field derivative onsets confirm Tscf | 2 | Unsupported | Major | High |
| C-08 | MR independent of the correlation length | 1 | Contradicted | Minor | High |
| C-09 | Charge order ruled out as cause of the deviation | 2 | Partially Supported | Minor | Medium |
| D-01 | Onsets clearly distinct | 2 | Partially Supported | Major | High |
| D-02 | Pseudogap does not arise from fluctuations | 2 | Partially Supported | Major | Medium |
| E-01 | Source of the gap values | 2 | Partially Supported | Minor | Medium |
| E-02 | Scaling with the gap and d-wave factor | 2 | Partially Supported | Major | High |
| E-03 | T** as a pairing temperature | 3 | Unsupported | Major | Medium |
| E-04 | Charge order vanishes in overdoping | 1 | Contradicted | Minor | High |
| E-05 | Charge order not the primary origin | 2 | Supported | none | Medium |
| E-06 | Preformed pairs in the BCS–BEC crossover | 3 | Partially Supported | Major | Medium |
| F-01 | Kontani: fluctuations reproduce transport | 1 | Supported | none | High |
| F-02 | Kohler rule in Hg-1201 | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Harada et al., Revised phase diagram of the high-Tc cuprate superconductor Pb-doped Bi2Sr2CaCu2O8+δ revealed by anisotropic transport measurements, Phys. Rev. B 105, 085131 (2022) | full_text | confirmed |
| C-002 | H. Kontani, Nernst coefficient and magnetoresistance in high-Tc superconductors: the role of superconducting fluctuations, Phys. Rev. Lett. 89, 237003 (2002) | full_text | confirmed |
| C-003 | S. Ideta et al., Proximity-induced nodal metal in an extremely underdoped CuO2 plane in triple-layer cuprates, Nat. Commun. 16, 9470 (2025) | full_text | corrected |
| C-004 | Y. Y. Peng et al., Re-entrant charge order in overdoped (Bi,Pb)2.12Sr1.88CuO6+δ outside the pseudogap regime, Nature Materials 17, 697 (2018) | full_text | confirmed |
| C-005 | Y. Y. Peng et al., Direct observation of charge order in underdoped and optimally doped Bi2(Sr,La)2CuO6+δ by resonant inelastic x-ray scattering, Phys. Rev. B 94, 184511 (2016) | abstract | confirmed |
| C-006 | R. M. Dipasupil, M. Oda, N. Momono and M. Ido, Energy gap evolution in the tunneling spectra of Bi2Sr2CaCu2O8+δ, J. Phys. Soc. Jpn. 71, 1535 (2002) | full_text | confirmed |
| C-007 | T. Usui et al., Doping dependencies of onset temperatures for the pseudogap and superconductive fluctuation in Bi2Sr2CaCu2O8+δ, studied from both in-plane and out-of-plane magnetoresistance measurements, J. Phys. Soc. Jpn. 83, 064713 (2014) | abstract | corrected |
| C-008 | M. K. Chan et al., In-plane magnetoresistance obeys Kohler's rule in the pseudogap phase of cuprate superconductors, Phys. Rev. Lett. 113, 177005 (2014) | abstract | confirmed |
| C-010 | R. Comin et al., Charge order driven by Fermi-arc instability in Bi2Sr2−xLaxCuO6+δ, Science 343, 390 (2014) | abstract | confirmed |
| C-011 | B. Loret et al., Universal relationship between the energy scales of the pseudogap phase, the superconducting state, and the charge-density-wave order in copper oxide superconductors, Phys. Rev. B 101, 214520 (2020) | abstract | confirmed |
| C-012 | Y. Ando et al., Electronic phase diagram of high-Tc cuprate superconductors from a mapping of the in-plane resistivity curvature, Phys. Rev. Lett. 93, 267001 (2004) | abstract | confirmed |
| C-013 | H. Kontani, Anomalous transport phenomena in Fermi liquids with strong magnetic fluctuations, Rep. Prog. Phys. 71, 026501 (2008) | full_text | confirmed |

## Appendix C: Limits of this review

- The published version (PRB 114, L200501) was not read; points here may have changed in it.
- All outside sources were read as arXiv versions, several only as abstracts. The published Ref. [49] could not be opened; E-01 rests on its preprint.
- No raw data are available. Values read from figures carry reading uncertainties of a few kelvin or a few per cent; the noise estimates in I-2 and the gap values read from Ref. [49] are by eye from rendered panels.
- The mean-field ratio 4.3 and Ref. [50] were not checked against their sources.
