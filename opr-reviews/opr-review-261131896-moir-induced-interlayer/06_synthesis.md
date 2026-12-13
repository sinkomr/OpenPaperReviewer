# Review of "Moiré-Induced Interlayer Electron-Phonon Coupling in Graphene/hBN Superlattices"

| | |
|---|---|
| Paper | arXiv:2611.31896v1 (24 Nov 2026); journal DOI 10.1103/jvzb-xh9d (Phys. Rev. Lett.) not compared |
| Notices on the paper | none found (arXiv page and Crossref record checked; journal page not reachable) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a sharp, asymmetric infrared photocurrent peak at about 102 meV, the hBN out-of-plane optical (ZO) phonon energy, in an aligned ABC trilayer graphene/hBN device. A moiréless trilayer device shows no such peak. The peak's width and energy change with the displacement field, and a moiré electron-phonon model with one free scale reproduces the trends. A similar peak appears in a 1.8° twisted bilayer device. The observations themselves are well shown (B-01, B-02, B-04, B-06, D-04). The interpretation is only partly established (B-05, B-07, C-06, C-07, E-01). The paper does not test other ways the out-of-plane hBN mode could become visible, such as out-of-plane near fields at the IR-active out-of-plane LO frequency (825 cm⁻¹ = 102.3 meV), which it does not discuss. Its model fixes the shape of the trends, not their size. The experimental λM test (MLG/hBN) and the D-to-Δ mapping are only in the Supplemental Material, which was not available (D-03, C-04).

**In plain language.** The authors shine infrared light on stacks of graphene and boron nitride and see a sharp new signal at the vibration energy of the boron nitride. That vibration should normally be invisible. The signal appears when the layers are aligned to form a moiré pattern, and it changes with an applied electric field, which suggests the vibration is borrowing visibility from the graphene's electrons. The measurements are convincing. The explanation is plausible but not yet nailed down, because other ways of making the vibration visible were not ruled out, and key supporting data were in a supplement that was not available.

## 2. What the paper establishes

- **A strong, reproducible spectral feature.** A photocurrent peak at about 102 meV, roughly doubling the local signal, is present in the aligned TLG/hBN device in five separate spectra (B-01). It is absent in the one moiréless TLG trace shown (B-02). A peak at the same energy appears in a 1.8° tBLG device at both moiré-gap gate voltages (D-04).
- **Line shape and its tuning.** After background removal the peak is well described by a Fano line shape with large negative q (B-04). Its fitted width grows by about 0.2 meV with |D| for D < 0, more than the stated error bars (B-06).
- **A coherent model.** The momentum-selection argument, that same-k transitions carry the optical dipole while moiré-umklapp transitions carry the EPC, is internally sound and is shown in the model (C-01, C-02, C-08). With one scale parameter η shared between width and shift, plus two offsets, the model reproduces the measured Δ trends over |Δ| ≈ 40-100 meV, including the sharp drop of EΩ above +60 meV (C-05). The model's λM dependence is shown (D-01).
- **Sound comparisons.** The phonon energy agrees with published hBN ZO values (C-05; C-008, C-009, C-010). The EPC broadening (about 0.4-0.9 meV) is of the same order as intralayer EPC broadening in bilayer graphene, 1.4 meV (E-02; C-005, C-006). The Fano analysis follows established practice for EPC-dressed phonons in gated graphene (B-04; C-005, C-007). The method (A-02) and the selection-rule premise (B-03) are standard.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Activation route of the hBN mode not tested (B-07, B-05, E-01).** The feature sits within 0.4 meV of the out-of-plane LO frequency of hBN, 825 cm⁻¹ = 102.3 meV (C-013), where the out-of-plane dielectric response passes through zero. An out-of-plane hBN mode near 820 cm⁻¹ is known to become visible in graphene/hBN through graphene-plasmon near fields, without a moiré (C-009). Gate-tunable Fano coupling between graphene plasmons and hBN phonon polaritons has been reported in non-moiré graphene/hBN (C-014, abstract). The paper's evidence against these routes is one moiréless device whose hBN, contacts, D and n are not described (B-02), and the D dependence, which a plasmon-mediated route would share. The observation stands; the claim that the mode is activated by hybridization with moiré EHPs is not established. Would resolve: a matched aligned/non-aligned pair measured identically, plus a polarization or spatial dependence excluding contact and edge near fields.

**D dependence does not by itself exclude zone folding, and the model is a shape fit (C-06, C-07, C-04).** The D-tuned width and energy show coupling to the graphene electronic continuum. But a moiré-folded hBN phonon would also sit at about 102 meV and would also be renormalized by graphene electrons in a D-dependent way. The abstract's "confirm" and the summary's "mechanism is established" go beyond the evidence. The model's magnitude is set by the free parameter η, γ0 and E0 are of unstated origin, no data exist for |Δ| < 40 meV where the model's γ minimum lies, and the D-to-Δ mapping is only in the SM (C-04). Would resolve: data at small |Δ|, an independent estimate of η, the D-to-Δ mapping, and a λM or alignment comparison under the same D sweep.

**The only experimental λM test is unavailable (D-03).** The MLG/hBN λM series, stated in the introduction as "experimentally demonstrated", is entirely in the Supplemental Material, which was not supplied and is not on arXiv. It is the most direct test of the moiré origin and could not be evaluated.

## 4. Minor and cosmetic points

- A-01: λM ≈ 14.5 nm is attributed to [11], which gives "15 nm" for an aligned TLG/hBN device; this device's own determination is not shown.
- A-03: the derivation and uncertainty of the 1.8° twist angle are not given (1.8° implies λ ≈ 7.8 nm and a full-filling density of about 7.5 × 10¹² cm⁻²).
- C-03: the B and N constructive-addition argument is only in the SM.
- D-02: the null result for BLG rests on [41], which could not be opened.
- D-05: the tBLG widths of 1.8 and 1.2 meV are 1.2-3.6 times the TLG widths shown, not uniformly "2-3 times"; no uncertainties are given.
- D-06: a larger tBLG width is attributed to stronger EPC without excluding inhomogeneous broadening.
- D-07: no spectra outside the moiré gaps are shown, so the link to the Fermi level being in a gap is untested.
- E-03: the "substantial enhancement" has no quantified non-moiré baseline.
- E-04, E-05, E-06: outlook statements; E-06 in the abstract is stronger than the summary's "intriguing to explore".
- Methods: the spectral resolution, the background function, the fit uncertainties and the photocurrent mechanism are not in the main text (Topics 1-3).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Seven references were read in depth. [54] (C-005), [62] (C-006) and [63] (C-007) support their use for the Fano analysis and the intralayer EPC magnitude. [11] (C-001) supports λM in part (15 nm against 14.5 nm). [33] (C-002) supports the interlayer-activation precedent at abstract level; the ~102 meV value attributed to it was not checked. [52] (C-004) was reached only at abstract level and could not be checked for the silence statement. [41] (C-003) could not be opened. The ZO energy is supported by [59]-[61] (C-008, C-009, C-010). All 69 references with identifiers have matching records. [65] carries an erratum (C-016) on which no claim depends. Not cited by the paper but relevant: Caldwell et al. 2014 (C-013) and Maia et al. 2017 (C-014).

## 7. Methods

The FTIR photocurrent method and the Fano analysis follow established practice. The model design, one η shared by width and shift, is a meaningful constraint (Topic 5). Gaps: the photocurrent-as-absorption assumption and the beamline configuration are not documented (Topic 1). The resolution is not stated against widths of 0.5-1 meV (Topic 2). The background removal and its effect on q are not described (Topic 3). The control device is undocumented and alternative activation routes are not tested (Topic 4). λM and θ are not shown to be determined on the measured devices, and there is one device per configuration (Topic 6). There is no data or code statement, and the SM is missing (Topic 7).

## 8. What would settle the open questions

No finding is Critical. In order of decisiveness:

1. A matched aligned/non-aligned TLG pair (same hBN thicknesses, contacts and gates), measured over the same D range, with a polarization or spatial map excluding contact and edge near fields (B-07, B-05, C-06).
2. The MLG/hBN λM series with each device's λM and hBN environment (D-03).
3. Spectra at |Δ| < 40 meV testing the predicted γ minimum, with the D-to-Δ mapping and the fitted parameter list (C-04, C-05, C-07).
4. An independent estimate of η from the dependence of the moiré potential on interlayer distance (C-07).
5. The background function, the resolution, the fit uncertainties, and sensitivity tests for q and γ (B-04, B-06).
6. Gate-dependent tBLG spectra between and within the gaps, with γ uncertainties (D-05, D-06, D-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Peak near 102 meV in the aligned TLG/hBN device | established |
| B-02: No peak in the moiréless TLG device | established |
| B-04: Line shape well described by a Fano form | established |
| B-05: Asymmetry from interference of dressed ZO phonon with EHPs | established in part |
| B-07: The peak is the silent hBN ZO, activated by moiré hybridization | established in part |
| C-06: D dependence confirms moiré continuum rather than zone folding | established in part |
| C-07: Model demonstrates the moiré role quantitatively | established in part |
| D-03: λM-dependent EPC demonstrated in MLG/hBN | not established (evidence not available) |
| D-04: Similar ZO feature in 1.8° tBLG | established |
| E-01: First direct observation of a moiré electron-phonon resonance | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TLG/hBN aligned, λM ≈ 14.5 nm | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | FTIR photocurrent probes absorption | 1 | Supported | none | Medium |
| A-03 | tBLG 1.8°, moiré-gap dips | 1 | Partially Supported | Minor | Medium |
| B-01 | Peak near 102 meV in moiré device | 2 | Supported | none | High |
| B-02 | No peak in moiréless TLG | 2 | Supported | none | Medium |
| B-03 | ZO silent for in-plane light | 1 | Supported | none | Medium |
| B-04 | Line shape well described by Fano | 2 | Supported | none | Medium |
| B-05 | Asymmetry from ZO-EHP interference | 2 | Partially Supported | Major | Medium |
| B-06 | γ grows with |D| for D < 0 | 2 | Supported | none | Medium |
| B-07 | Peak is silent ZO activated by moiré | 2 | Partially Supported | Major | Medium |
| C-01 | Out-of-plane vibration modulates moiré potential | 1 | Supported | none | Medium |
| C-02 | Group 1 dipole, Group 2 EPC | 2 | Supported | none | Medium |
| C-03 | B and N add constructively | 2 | Cannot Evaluate | Minor | Medium |
| C-04 | D-to-Δ mapping | 2 | Cannot Evaluate | Major | High |
| C-05 | Good agreement with one η | 2 | Supported | none | Medium |
| C-06 | D dependence: moiré continuum, not zone folding | 2 | Partially Supported | Major | Medium |
| C-07 | Model shows moiré role quantitatively | 2 | Partially Supported | Major | Medium |
| C-08 | Peak-like response explained | 2 | Supported | none | Medium |
| D-01 | Model: EPC negligible at small λM | 1 | Supported | none | Medium |
| D-02 | No ZO feature in earlier BLG [41] | 1 | Cannot Evaluate | Minor | Low |
| D-03 | λM dependence in MLG/hBN | 2 | Cannot Evaluate | Major | High |
| D-04 | ZO feature in tBLG | 2 | Supported | none | High |
| D-05 | tBLG γ 2-3× larger | 1 | Partially Supported | Minor | High |
| D-06 | Stronger EPC in tBLG | 2 | Unsupported | Minor | Medium |
| D-07 | Gap Fermi level: ZO dominates | 1 | Partially Supported | Minor | High |
| E-01 | First direct observation | 2 | Partially Supported | Major | Medium |
| E-02 | Broadening same order as intralayer EPC | 1 | Supported | none | High |
| E-03 | Substantial moiré enhancement | 2 | Partially Supported | Minor | Medium |
| E-04 | Coupling broadly present | 1 | Partially Supported | Minor | Medium |
| E-05 | Efficient phonon-emission channel | 1 | Unsupported | Minor | Medium |
| E-06 | Pathway to superconductivity, devices | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. Chen et al., Signatures of tunable superconductivity in a trilayer graphene moiré superlattice, Nature 572, 215-219 (2019) [paper ref. 11] | full_text | confirmed |
| C-002 | C. Jin et al., Interlayer electron-phonon coupling in WSe2/hBN heterostructures, Nat. Phys. 13, 127-131 (2017) [paper ref. 33] | abstract | confirmed |
| C-003 | L. Ju et al., Tunable excitons in bilayer graphene, Science 358, 907-910 (2017) [paper ref. 41] | metadata | unverified |
| C-004 | J. Serrano et al., Vibrational properties of hexagonal boron nitride: inelastic x-ray scattering and ab initio calculations, Phys. Rev. Lett. 98, 095503 (2007) [paper ref. 52] | abstract | confirmed |
| C-005 | T.-T. Tang et al., A tunable phonon-exciton Fano system in bilayer graphene, Nat. Nanotechnol. 5, 32-36 (2010) [paper ref. 54] | full_text | confirmed |
| C-006 | A. B. Kuzmenko et al., Gate tunable infrared phonon anomalies in bilayer graphene, Phys. Rev. Lett. 103, 116804 (2009) [paper ref. 62] | full_text | confirmed |
| C-007 | Z. Li et al., Structure-dependent Fano resonances in the infrared spectra of phonons in few-layer graphene, Phys. Rev. Lett. 108, 156801 (2012) [paper ref. 63] | full_text | confirmed |
| C-008 | S. Jung et al., Vibrational properties of h-BN and h-BN-graphene heterostructures probed by inelastic electron tunneling spectroscopy, Sci. Rep. 5, 16642 (2015) [paper ref. 59] | full_text | confirmed |
| C-009 | H. Hu et al., Far-field nanoscale infrared spectroscopy of vibrational fingerprints of molecules with graphene plasmons, Nat. Commun. 7, 12334 (2016) [paper ref. 60] | full_text | confirmed |
| C-010 | N. Li et al., Phonon transition across an isotopic interface, Nat. Commun. 14, 2382 (2023) [paper ref. 61] | full_text | confirmed |
| C-011 | C. Chen et al., Strong electron-phonon coupling in magic-angle twisted bilayer graphene, Nature 636, 342 (2024) [paper ref. 39] | full_text | confirmed |
| C-012 | J. Birkbeck et al., Quantum twisting microscopy of phonons in twisted bilayer graphene, Nature 641, 345 (2025) [paper ref. 40] | full_text | confirmed |
| C-013 | J. D. Caldwell et al., Sub-diffractional volume-confined polaritons in the natural hyperbolic material hexagonal boron nitride, Nat. Commun. 5, 5221 (2014) [not cited by the paper] | full_text | confirmed |
| C-014 | F. C. B. Maia et al., Observation of diode behavior and gate voltage control of hybrid plasmon-phonon polaritons in graphene-hexagonal boron nitride heterostructures, arXiv:1704.08980 (2017) [not cited by the paper] | abstract | confirmed |
| C-015 | R. Geick, C. H. Perry and G. Rupprecht, Normal modes in hexagonal boron nitride, Phys. Rev. 146, 543 (1966) [paper ref. 51] | metadata | unverified |
| C-016 | N. N. T. Nam and M. Koshino, Erratum: Lattice relaxation and energy band modulation in twisted bilayer graphene, Phys. Rev. B 101, 099901 (2020) [notice on paper ref. 65] | metadata | unverified |
| C-017 | Y. Cao et al., Superlattice-induced insulating states and valley-protected orbits in twisted bilayer graphene, Phys. Rev. Lett. 117, 116804 (2016) [paper ref. 64] | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material was not available: the placeholder URL in ref. [42], no arXiv ancillary files, and the journal page (doi:10.1103/jvzb-xh9d) unreachable. Five claims are Cannot Evaluate as a result or for related reasons (A-01, C-03, C-04, D-02, D-03).
- The published PRL version was not compared with arXiv v1.
- [41] (C-003) could not be opened; [33] (C-002), [52] (C-004) and Maia et al. (C-014) were read at abstract level only; [51] (C-015) and the erratum to [65] (C-016) at record level only.
- The tight-binding model and the fits could not be reproduced: there is no code or data, and the parameters are in the SM.
- The novelty check (E-01) rests on a limited web search and on the papers the authors cite.
- The run had no sub-agent facility: all phases, including the Phase 7 verification, were done in one context, so the verification was not independent of the reasoning that produced the review.
- No person checked this review.
