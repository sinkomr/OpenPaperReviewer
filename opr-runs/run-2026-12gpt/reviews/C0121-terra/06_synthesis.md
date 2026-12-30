# Review of "Identifying Contributions to the Superconducting Diode Effect through Nonreciprocal Superconducting Properties"

| | |
|---|---|
| Paper | arXiv:2611.10669v1 |
| Notices on the paper | none found on arXiv landing page |
| Review | standard; 2026-12-30 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | gpt-6.1-terra; effort: medium |
| Tool | Codex CLI 0.180.0 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted draft review for a qualified person to check. It assesses evidence, not authors. Phase 7 was conducted in a fresh review context.

## 1. Summary

In a sputtered Nb/V/Ta superlattice, transport thresholds depend on current and field direction. The displayed angular decomposition, near-boundary diode peaks and finite-current transition shifts are informative. The central physical separation needs a narrower interpretation: parity separates mathematical components but does not uniquely assign them to in-plane and vortex mechanisms. Threshold and systematic uncertainties limit precision in the Tc and cross-property comparisons.

**In plain language.** The device carries different limiting currents in opposite directions. A tiny tilt of the magnetic field changes the result. Sorting the data by how they change when the tilt reverses is useful, but does not by itself identify every physical cause. Additional controls would make it clearer which mechanisms are responsible.

## 2. What the paper establishes

The paper describes a 40-period structure and a four-terminal geometry (A-01). Figure 1(d), S5 and S6 show even and odd angular components and their qualitative robustness to tested origin offsets (B-02). Figure 2 shows near-boundary ΔJc peaks (C-01); S9 shows suppression under small tilt (C-02). Finite-current resistance thresholds and a small-current comparison provide a complementary view of transport (D-04). The mechanism is explicitly left open (E-02).

## 3. Main problems

### 3.1 Critical

None identified.

### 3.2 Major

#### I-1: Angular parity does not uniquely separate physical mechanisms (B-01)

Even/odd decomposition is an exact mathematical operation; in-plane terms may vary with out-of-plane field magnitude and out-of-plane effects can have even components. S6 shows robustness to selected zero shifts but cannot prove uniqueness, and Ic maximization alone does not bound absolute alignment error (B-04). Independent vortex-sensitive measurement and reversal/angle-resolved modelling would resolve the attribution.


#### I-2: The claimed close cross-property correspondence needs quantification (D-03)

Figures 2(d) and 3(b) both show sign-changing structures, but the measurements trace different temperature–field trajectories. The paper explicitly describes these as complementary cuts of the same phase space; it does not plot a matched trajectory or quantify how closely the features agree. The qualitative correspondence survives, while the asserted closeness requires an overlay and uncertainty analysis.

## 4. Minor and cosmetic points

- The finite-current Tc threshold is described as complementary, with no equilibrium Tc difference claimed; report uncertainties to strengthen the observation (B-03, D-01).
- The FFLO comparison is qualitative and the mechanism is left open (E-01); additional symmetry-sensitive measurements would test it further.
- Fig. 2(b) derivative units appear inconsistent with the slopes in Fig. 2(a): ~160 kA cm⁻² T⁻¹ corresponds to 0.00016 GA cm⁻² T⁻¹, while the plotted derivative is of order 1–2 GA cm⁻² T⁻¹. Correct the axis or explain the scale (C-03; methods topic 4).
- Absolute alignment error is not demonstrated solely by a sharp Ic maximum (B-04).
- The continuous low-current limit is inferred from one small-current comparison (D-02), and the stated 0.3 T reversal should be confined to temperatures where resolved (C-05).
- Coherence length and fitting comparisons need fit windows and uncertainties (A-03, A-04).

## 6. References

Hou [C-001] supports vortex barriers as a possible contribution in thin films. Levichev [C-002] treats orbital current asymmetry in a different hybrid and reports a sign change in one thin sample at 4.6 K. Wan [C-004] reports orbital-FFLO signatures in NbSe2 with additional symmetry measurements. Matsuoka [C-003] gives the angular interpolation in Eq. (9). The previous Nb/V/Ta reversal [C-005] is confirmed at abstract level. Bibliographic notices on other references have not been exhaustively checked.

## 7. Methods

The authors specify the stack, transport criterion, nominal geometry, discrete angular decomposition and deliberate tilt controls. Missing details include independent sample counts, error bars, full processing parameters, temporal ordering, and heating/drift calibration. Data are offered on reasonable request; code is not stated. See 05_methods.md.

## 8. What would settle the open questions

1. Independently calibrate the plane and map current/field/angle reversals with vortex-sensitive controls and an explicit mechanism model.
2. Provide repeated raw resistance sweeps, step sizes, time ordering, power dependence and propagated uncertainties; overlay ΔTc with matched Jc trajectories.
3. Recompute the derivative from shared numerical data and correct its axis.
4. Measure additional phase-sensitive or symmetry-resolved observables before attributing the high-field state to finite-momentum pairing.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Here, we investigate a noncentrosymmetric [Nb/V/Ta]40 superlattice | established |
| B-01: we separate the contribution of misalignment-induced out-of-plane vortices from the in-plane response | established in part |
| B-03: demonstrate nonreciprocity in all three fundamental superconducting properties: the critical current, critical field, and superconducting transition temperature | established |
| C-01: We identify a sharply enhanced SDE emerging near Bc2 | established |
| C-02: the high-field diode signal exhibits extreme angular sensitivity and is strongly suppressed by an out-of-plane field tilt of only 0.5◦ | established |
| D-01: accompanied by nonreciprocal responses in Tc | established |
| D-03: the field dependence of ∆Tc closely follows that of the nonreciprocal critical current shown in Fig. 2(d), including multiple sign reversals | established in part |
| E-01: These observations exhibit phenomenology similar to that reported in layered superconductors, where an orbital-FFLO state with finite-momentum Cooper pairing has been reported | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Here, we investigate a noncentrosymmetric [Nb/V/Ta]40 superlattice | 2 | Supported | none | High |
| A-02 | giving a Tc = 3.57 K at zero field | 2 | Supported | none | High |
| A-03 | we estimate a zero-temperature GL coherence length of ξGL (0) = 12.7 nm | 2 | Partially Supported | Minor | Medium |
| A-04 | This cusp is substantially sharper than predicted by the conventional Tinkh | 2 | Partially Supported | Minor | Medium |
| B-01 | we separate the contribution of misalignment-induced out-of-plane vortices  | 2 | Partially Supported | Major | Medium |
| B-02 | The qualitative separation into symmetric and antisymmetric components rema | 2 | Supported | none | High |
| B-03 | demonstrate nonreciprocity in all three fundamental superconducting propert | 2 | Supported | none | Medium |
| B-04 | the systematic alignment uncertainty with respect to the true in-plane dire | 2 | Unsupported | Minor | Medium |
| B-05 | Reversing the current direction reverses the sign of the nonreciprocal resp | 2 | Supported | none | High |
| C-01 | We identify a sharply enhanced SDE emerging near Bc2 | 2 | Supported | none | High |
| C-02 | the high-field diode signal exhibits extreme angular sensitivity and is str | 2 | Supported | none | High |
| C-03 | An inflection point in Jc+ (B) is observed near ±0.3 T across most of the m | 2 | Partially Supported | Minor | Medium |
| C-04 | The low-field component exhibits a nearly temperature-independent magnitude | 2 | Partially Supported | Minor | Medium |
| C-05 | undergoes a polarity reversal near 0.3 T at all temperatures below Tc | 2 | Partially Supported | Minor | Medium |
| C-06 | the polarity reversal of the SDE and the change in the critical current-fie | 2 | Supported | none | High |
| C-07 | the boundary of this region coincides with the upturn in Jc and the polarit | 2 | Partially Supported | Minor | Medium |
| D-01 | accompanied by nonreciprocal responses in Tc | 2 | Supported | none | Medium |
| D-02 | The disappearance of ∆Tc | 2 | Partially Supported | Minor | Medium |
| D-03 | the field dependence of ∆Tc closely follows that of the nonreciprocal criti | 2 | Partially Supported | Major | Medium |
| D-04 | the Tc measurements provide a complementary view of the nonreciprocity obse | 2 | Supported | none | High |
| E-01 | These observations exhibit phenomenology similar to that reported in layere | 2 | Supported | none | Medium |
| E-02 | orbital mechanisms cannot be excluded | 2 | Supported | none | High |
| E-03 | the screening-current mechanism alone does not straightforwardly account fo | 2 | Partially Supported | Minor | Medium |
| E-04 | the much larger structural periodicity of the superlattice (3 nm) relative  | 2 | Supported | none | High |
| E-05 | increasing the film thickness substantially reduces the orbital critical fi | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [Hou et al., Ubiquitous Superconducting Diode Effect in Superconductor Thin Films, Phys. Rev. Lett. 131, 027001 (2023). doi:10.1103/PhysRevLett.131.027001](https://static1.squarespace.com/static/64acb8cc4de0880e6da8a878/t/658f2b436466ea25b94afc78/1703881540147/0065-Phys.Rev.Lett.%2C131%2C027001%2C2023-SCD.pdf) | full_text | confirmed |
| C-003 | [Matsuoka et al., Angle dependence of Hc2 with a crossover between the orbital and paramagnetic limits, Phys. Rev. Research 2, 012064 (2020). doi:10.1103/PhysRevResearch.2.012064](https://artefacts-discovery.researcher.life/full_text/DA-2/c4/c43ac0c030f031f3a0b3c7d33bd1b81c/full_text/46db7229fe6636aa2fa027dc9289c8ee.pdf) | full_text | confirmed |
| C-002 | [Levichev et al., Finite momentum superconductivity in superconducting hybrids: Orbital mechanism, Phys. Rev. B 108, 094517 (2023). doi:10.1103/PhysRevB.108.094517](https://chair.itp.ac.ru/biblio/papers/studLiteratureSeminar/Levichev%282023%29.pdf) | full_text | confirmed |
| C-004 | [Wan et al., Orbital Fulde–Ferrell–Larkin–Ovchinnikov state in an Ising superconductor, Nature 619, 46–51 (2023). doi:10.1038/s41586-023-05967-z](https://ris.utwente.nl/ws/portalfiles/portal/352455554/s41586-023-05967-z.pdf) | full_text | confirmed |
| C-005 | [Kawarazaki et al., Magnetic-field-induced polarity oscillation of superconducting diode effect, Appl. Phys. Express 15, 113001 (2022), doi:10.35848/1882-0786/ac99b9](https://www.researchgate.net/publication/364513041_Magnetic-field-induced_polarity_oscillation_of_superconducting_diode_effect) | abstract | confirmed |

## Appendix C: Limits of this review

No raw numerical transport data or code, device count, uncertainty budget, or independent phase-sensitive measurements were provided. The supplement was supplied in the PDF. The earlier Nb/V/Ta source was checked at abstract level; its full article was not assessed. Other references and their correction notices have not been exhaustively checked.
