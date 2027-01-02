# Review of "Chern number reversal and emergent superconductivity in rhombohedral graphene induced by in-plane magnetic fields"

| | |
|---|---|
| Paper | arXiv:2604.27788, version v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport on hBN-aligned rhombohedral graphene, stated to be eight layers (two devices): a quantum anomalous Hall (QAH) state on the electron side whose selected Chern number sign changes with displacement field and in-plane field B∥, and three superconducting regions on the hole side, one of which appears only at finite B∥. The measurements largely stand. The interpretation is weaker, mainly because the argument from angular isotropy does not work: threefold rotation symmetry makes the leading in-plane response isotropic whether it is orbital or spin in origin. The triplet-pairing statement is suggestive, not "compelling".

**In plain language.** The experiments show that a magnetic field lying in the plane of this graphene stack can flip which way its edge currents circulate and can switch on superconductivity. That is well documented. The explanation of why, and in particular what kind of electron pairs form, is not yet pinned down.

## 2. What the paper establishes

- A quantized anomalous Hall state at ν = 1 with square hysteresis and the expected Streda slope (B-01), and its chirality reversal with D and B∥ (B-03, B-04, C-01, C-02), reproduced in a second device. Quantization is maintained (C-03) and the coercive window has no resolved angle dependence (C-04). B⊥ reshapes the B∥ loops as described (C-07).
- Three zero-resistance regions with critical currents and millitesla B⊥ suppression (E-01, E-03), separated from the QAH state by resistive states (E-05). SC3 appears only above about 0.2 T of B∥ (E-06) and joins SC1 at 0.9 T (E-07).
- Distinct B∥ responses of the three regions (F-01), isotropy of SC3 at 0.5 T (F-03), and survival several times beyond the bare Pauli estimate (E-02).
- Stacking preservation and twist angle (A-01, A-03), the Hartree-Fock |C| = 1 band as a model result (B-02), the conditional argument for weak singlet-triplet mixing (G-04), and both states in one device (H-02).

Methods worth noting: the field tilt is measured with the superconductor itself as a sensor (about 1°), and the quantized values are shown without symmetrization.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Isotropy does not discriminate orbital from spin coupling (C-05, D-01, F-04, F-05)

The paper treats an isotropic response to the in-plane field angle as evidence against in-plane orbital coupling, for the QAH state and for SC3, and then as pointing to orbital magnetism plus spin-orbit coupling (SOC) and excluding FFLO states.

Derivation: a response quadratic in B∥ is χij Bi Bj. With threefold rotation symmetry the only invariant symmetric rank-2 tensor is proportional to δij, so the term is isotropic whatever its microscopic origin. Even-in-field quantities (Tc, direction-averaged critical current) have 60° periodicity at most, with the first angle dependence at order B⁶. A valley-odd B³cos 3θ term is allowed for the QAH state, but it shifts both coercive edges together and cancels in the window width ΔBC, the quantity plotted. So a "C3-symmetric threefold anisotropy" is not expected for what was measured.

The sources cited for the expected anisotropy support only part of it. Refs. 66 and 67 concern a spontaneous in-plane orbital moment in states that break C3, which would indeed respond directionally; ref. 67 says the C3-preserving state has no in-plane orbital magnetization [C-001, C-002]. Refs. 68 to 70 are magnetotransport in GaAs holes, PdCoO2 and a cuprate above Tc, none showing a threefold pattern for a C3 superconductor [C-010, C-011, C-012]. The paper's ref. 71 itself finds an isotropic response below, and a sixfold one above, the orbital-FFLO field in NbSe2 [C-013].

What the data do show: no resolved directional (C3-breaking) dependence, at about ±8 % in ΔBC. The SOC-plus-orbital-moment model may still be right; isotropy does not select it. **To resolve:** compute the orbital coupling to B∥ for this stack, with size and angular form; analyse the loop centre against θ; rotate at several fields.

#### I-2: "Compelling evidence for spin-triplet pairing" exceeds the data (G-01)

The support is field-induced superconductivity (SC3), slight widening of SC1 and survival past the Pauli estimate. No measurement probes spin. The field also changes the normal state: a resistance peak near SC3's onset filling is removed by B∥ (Fig. 3E), and all three superconducting regions move by roughly −0.2 in ν over 0.9 T (Fig. 4A–C), which the paper does not discuss. The Discussion itself writes "(if it exists)" and Supplementary Note 8.4 says the pairing symmetry "is yet to be explored". Others read similar data in thinner stacks as spin-polarized or triplet superconductivity [C-004, C-005, C-006], so the suggestion is reasonable. **To resolve:** a spin-sensitive probe, or parent-state fermiology against B∥.

#### I-3: The singlet assignment of SC2 does not fit the paper's own protection estimate (G-03)

The paper estimates that SOC protects against B∥ up to about 0.5 T, "substantially smaller than the critical B∥ of the three SC states", yet calls SC2, which survives to about 0.9 T, likely spin-singlet Ising superconductivity. A clean Ising-singlet calculation (λI = 60 µeV, Tc = 100 mK, T = 10 mK) gives 0.59 T [C-009]. The assignment would become viable with λI near 100 to 120 µeV; tetralayers have a reported lower bound of 120 µeV [C-007]. The paper's 60 µeV was extracted on the electron side, and the assignment is worded as likely. **To resolve:** λI for the hole-side band and Tc(B∥) of SC2.

#### I-4: The elliptic-boundary model is tested only near ν = 1.00 to 1.03 (D-02)

Eq. (2) follows correctly from the two-flavour model. It is fitted with two free parameters per filling at ν = 0.996 to 1.029. The measured C = +1 boundary extends to ν ≈ 0.956, and the headline loops are at ν = 0.98, where the fitted model gives C = −1 as ground state for all positive B⊥ and the data show C = +1 at low B⊥. Supplementary Note 8.2 puts this down to metastability without a test. The note also states that the model needs a Chern number sign opposite to the paper's Hartree-Fock result; the main text does not. **To resolve:** compare the model with the boundary at ν = 0.96 to 0.99, separating equilibrium and metastable branches.

## 4. Minor and cosmetic points

- A-02: how eight layers were determined is not stated (Cannot Evaluate).
- A-04: D2 reproduces maps and QAH behaviour, not the superconducting characterization.
- C-06: B∥ hysteresis plateaus at positive B⊥ reach only about 0.88, 0.80 and 0.72 h/e² (Fig. 2H), so "quantized" holds only in part.
- C-08: "fully eliminate" residual B⊥ has no stated bound.
- D-03: λI ≈ 60 µeV is model-dependent, without uncertainty.
- D-04: the hysteresis model reproduces the trend; its coercive fields differ from the data by factors of about 4 to 5 at B∥ = 0 and 1 T.
- E-04: BC2,⊥ has no stated criterion; SC3's 20 mT is an onset value, so ξ could be considerably larger than 128 nm.
- F-02: SC2 "completely vanishes" near 0.9 T at one D, but is still seen at 0.9 T in Fig. 3C.
- G-02: the 0.5 T protection field depends on λI and temperature.
- G-05: regions touching at 0.9 T do not show a common origin.
- G-06: SC3 is strongest at ν = −2.5, not at half filling.
- H-01: ref. 43, cited as a study of thin devices, is a seven-layer device that already shows B∥-induced superconductivity near a QAH state [C-004].
- Cosmetic: the Fig. 3 caption gives SC3's bias condition in panel I as B⊥ = 0.5 T where B∥ is meant; Fig. 2 caption "0.03 mT" should read 0.03 T (30 mT); ref. 19 is Nature 639, not 644 [C-015]; ref. 66's first author is Li, not Lin [C-001]; "decreasing D" means decreasing |D|; Fig. 1B gives D in meV; Fig. 3 caption calls the SC3 curve blue where it is magenta and omits its B∥.
- The chirality reversal with B∥ at ν = 1 was reported earlier in a hexalayer [C-003]; saying so where the result is introduced would help readers.

## 6. References

Supporting their use: refs. 42, 71, 72, 75, 37, 38. Supporting in part: ref. 43 (not a thin device), ref. 79 (Hund scale yes; its SOC value is a lower bound of 120 µeV, twice the paper's 60). Refs. 66 and 67 support a directional response only for a C3-breaking moment (in part). Not supporting the expected threefold anisotropy: refs. 68 to 70. Ref. 75 carries a published correction, which was not opened. All deep-dive sources were read as arXiv preprints.

## 7. Methods

Sample identification, the vector-magnet alignment and the demonstration of superconductivity are sound. Gaps: no thickness calibration; no BC2 criterion; no uncertainties on Tc, coercive fields, coherence lengths or λI; no repeat loops; an unexplained motion of the superconducting regions in ν with B∥ (a stray 20 mT of B⊥ is far too small to cause it); a model with hand-set or per-filling parameters; data on request only and no code.

## 8. What would settle the open questions

1. Orbital-coupling calculation for the stack, with angular form, and multi-field rotation data (I-1).
2. Parent-state fermiology against B∥, and an explanation of the shift in ν (I-2).
3. SOC on the hole side and Tc(B∥) for each superconductor (I-2, I-3).
4. Boundary at ν = 0.96 to 0.99 against the model (I-4).
5. Thickness calibration, BC2 criterion, uncertainties, D2 superconducting data, deposited raw data.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: robust QAH state | established |
| C-01: Chern number reversal by D and B∥ | established |
| D-01: isotropy points to orbital magnetism plus SOC | established in part |
| E-01: three superconducting phases | established |
| E-02: unconventional (beyond Pauli limit) | established |
| F-01: three distinct B∥ responses | established |
| G-01: compelling evidence for spin-triplet pairing | established in part |
| H-02: platform for coexisting states | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | rhombohedral stacking kept | 1 | Supported |  | High |
| A-02 | octalayer thickness | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | twist angle | 1 | Supported |  | High |
| A-04 | two devices agree | 2 | Partially Supported | Minor | High |
| B-01 | robust QAH state | 2 | Supported |  | High |
| B-02 | Hartree-Fock |C| = 1 | 1 | Supported |  | Medium |
| B-03 | D switches the chirality | 2 | Supported |  | High |
| B-04 | BT⊥ window shrinks | 1 | Supported |  | High |
| C-01 | chirality reversal by D and B∥ | 2 | Supported |  | High |
| C-02 | coercive fields | 2 | Supported |  | High |
| C-03 | stays quantized | 2 | Supported |  | Medium |
| C-04 | isotropy of the coercive window | 2 | Supported |  | High |
| C-05 | isotropy excludes in-plane orbital magnetism | 2 | Partially Supported | Major | Medium |
| C-06 | quantized B∥ hysteresis | 2 | Partially Supported | Minor | High |
| C-07 | B⊥ tunes the B∥ loops | 2 | Supported |  | High |
| C-08 | out-of-plane component removed | 1 | Partially Supported | Minor | High |
| D-01 | isotropy points to orbital magnetism plus SOC | 2 | Partially Supported | Major | High |
| D-02 | elliptic boundary matches experiment | 2 | Partially Supported | Major | High |
| D-03 | SOC strength 60 μeV | 2 | Partially Supported | Minor | Medium |
| D-04 | hysteresis model reproduces Fig. 2A and H | 2 | Partially Supported | Minor | High |
| E-01 | three superconducting phases | 2 | Supported |  | High |
| E-02 | unconventional, beyond the Pauli limit | 2 | Supported |  | Medium |
| E-03 | transition temperatures | 1 | Supported |  | High |
| E-04 | coherence lengths | 1 | Partially Supported | Minor | Medium |
| E-05 | metallic phases between QAH and SC | 1 | Supported |  | High |
| E-06 | SC3 is induced by B∥ | 2 | Supported |  | High |
| E-07 | SC1 and SC3 merge at 0.9 T | 1 | Supported |  | High |
| F-01 | three distinct B∥ responses | 2 | Supported |  | High |
| F-02 | SC2 vanishes near 0.9 T | 1 | Partially Supported | Minor | Medium |
| F-03 | SC3 isotropy | 2 | Supported |  | High |
| F-04 | isotropy rules out in-plane orbital effects | 2 | Unsupported | Major | High |
| F-05 | FFLO excluded | 2 | Unsupported | Major | Medium |
| G-01 | compelling evidence for spin triplet | 3 | Partially Supported | Major | Medium |
| G-02 | SOC protection only to 0.5 T | 2 | Partially Supported | Minor | Medium |
| G-03 | SC2 is Ising singlet | 2 | Unsupported | Major | Medium |
| G-04 | weak singlet-triplet mixing | 1 | Supported |  | Medium |
| G-05 | common origin of SC1 and SC3 | 2 | Unsupported | Minor | High |
| G-06 | fillings of SC1 and SC3 | 1 | Partially Supported | Minor | High |
| H-01 | thicker devices unexplored | 2 | Partially Supported | Minor | Medium |
| H-02 | platform for coexisting states | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Li, Q. Li, X. Lu et al., Fermi lune and non-reciprocal transport in rhombohedral multilayer graphene, arXiv (2025) | full_text | confirmed |
| C-002 | Q. Li et al., Transdimensional anomalous Hall effect in rhombohedral thin graphite, arXiv (2025) | full_text | confirmed |
| C-003 | J. Xie et al., Unconventional Orbital Magnetism in Graphene-based Fractional Chern Insulators, arXiv (2025) | full_text | confirmed |
| C-004 | M. Kumar et al., Pervasive spin-triplet superconductivity in rhombohedral graphene, arXiv (2025) | full_text | confirmed |
| C-005 | J. Xie et al., Magnetic-Field-Driven Insulator-Superconductor Transition in Rhombohedral Graphene, arXiv (2025) | full_text | confirmed |
| C-006 | J. Deng et al., Magnetic-field-induced superconductivity in hexalayer rhombohedral graphene, arXiv (2026) | full_text | confirmed |
| C-007 | N. Auerbach et al., Isospin magnetic texture and intervalley exchange interaction in rhombohedral tetralayer graphene, Nat. Phys. 21, 1765 (2025) | full_text | confirmed |
| C-008 | T. Arp et al., Intervalley coherence and intrinsic spin-orbit coupling in rhombohedral trilayer graphene, Nat. Phys. 20, 1413 (2024) | full_text | confirmed |
| C-009 | S. Ilić, J. S. Meyer, M. Houzet, Enhancement of the Upper Critical Field in Disordered Transition Metal Dichalcogenide Monolayers, Phys. Rev. Lett. 119, 117001 (2017) | full_text | confirmed |
| C-010 | S. J. Papadakis et al., Anisotropic Magnetoresistance of Two-Dimensional Holes in GaAs, Phys. Rev. Lett. 84, 5592 (2000) | full_text | confirmed |
| C-011 | H. Takatsu et al., Extremely Large Magnetoresistance in the Nonmagnetic Metal PdCoO2, Phys. Rev. Lett. 111, 056601 (2013) | full_text | confirmed |
| C-012 | M. K. Chan et al., Observation of the Yamaji effect in a cuprate superconductor, Nat. Phys. 21, 1753 (2025) | full_text | confirmed |
| C-013 | P. Wan et al., Orbital Fulde-Ferrell-Larkin-Ovchinnikov state in an Ising superconductor, Nature 619, 46 (2023) | full_text | confirmed |
| C-014 | C. Cho et al., Evidence for orbital Fulde-Ferrell-Larkin-Ovchinnikov state in the bulk limit of 2H-NbSe2, Nat. Commun. 16, 7599 (2025) | full_text | corrected |
| C-015 | Y. Choi et al., Superconductivity and quantized anomalous Hall effect in rhombohedral graphene, Nature 639, 342 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- All outside sources in Appendix B were opened and checked, but as arXiv preprints, not published versions, and mostly in the passages relevant to their use, located by search.
- Most references in the paper were not looked up; the correction on ref. 75 was not opened; ref. 73 was not checked.
- Values from plots were read from 300 dpi renders; the shift of the superconducting regions and the plateau values carry about ±0.02 in ν and ±0.03 h/e².
- The Ising critical fields are this review's own estimate (clean limit, no Rashba or intervalley scattering).
- The Hartree-Fock calculation was not re-run. Raw data were not available.
