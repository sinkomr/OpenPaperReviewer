# Review of "Phonon-dominated thermal conductivity of a superconducting amorphous MoSi thin film"

| | |
|---|---|
| Paper | arXiv:2610.26136v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports differential 3ω measurements on one 91 nm Mo0.78Si0.22 film from 54 to 294 K and concludes that heat is carried mainly by phonon-like excitations, so that Wiedemann–Franz-only device models are incomplete. A difference signal between film and reference stacks is clearly present, and, using the paper's resistivity, the apparent conductivity is well above the electronic estimate. The extracted values are not yet secured as properties of MoSi: the one raw data set shown has a film–reference offset that varies 1.6-fold with frequency although the model needs it constant, interface resistances are not separated, and no uncertainty is given. The peak of 16–19 W/mK near 90–110 K is unlike what amorphous solids show. The device-modelling implication is not supported at device temperatures: the paper's own low-temperature fit, extrapolated, puts the lattice term below the electronic one under about 10 K.

**In plain language.** The authors measured how well a thin superconducting-material film conducts heat above 50 K. The measurement suggests it conducts more than its electrons alone would, but the numbers have unquantified errors, and the unusual peak may be a measurement effect. Nothing here tells us how the film behaves at the very low temperatures where detectors work.

## 2. What the paper establishes

- The MoSi stack runs measurably warmer than the reference at 260 K (C-03).
- The film has Tc ≈ 7.2 K and a resistivity that falls slightly on warming (B-04, B-06, B-07); thickness and composition are stated by routine methods (B-01, B-03).
- The differential geometry, four-probe wiring and same-chip reference are sound choices (C-01).
- With the paper's resistivity, the electronic estimate LT/ρ is a minority of the apparent κ from 54 to 294 K. This survives in narrowed form (E-01, E-02).
- The call for direct measurements rather than inferring κ from ρ is reasonable (E-09).

## 3. Main problems

### 3.1 Critical

None. Every headline claim holds in some narrower form.

### 3.2 Major

#### I-1: The extracted κ(T) is not secured as the film's conductivity (C-02, C-04, D-01, D-02)

Eq. 3 needs a frequency-independent offset. In Fig. 2b it is 18 mK at 126 rad/s, 26 mK near 10³ rad/s and 17 mK at 1.26×10⁴ rad/s (vector data from the figure). The local slopes of the two curves differ by up to a factor of two. The fit window is not stated, so κ ≃ 4.8 W/mK could move by a factor of 1.56 with that choice. The paper fits Z, which it says corrects for wire differences; a constant rescaling of one wire still leaves at least a 1.36-fold variation, and the correction itself is in the unavailable supplement. At the lowest frequencies the paper's own condition √(D/2ω) ≪ ds is not met (assumed substrate D = 1×10⁻⁴ m²/s).

![Offset between the MoSi-stack and reference ΔT against frequency](figures/fig2b_offset.png)

*What to look at: the points should lie on a horizontal line. Redrawn from Fig. 2b of Piantanida Chiesa et al., arXiv:2610.26136v1; the plotted quantity is the difference of the two published data sets.*

The film's resistance df/κ is 2.2×10⁻⁸ m²K/W at 295 K and 5.7×10⁻⁹ at 90 K, comparable with or below the 10⁻⁸–10⁻⁷ m²K/W that a 3ω review gives for heater–film contacts (arXiv:1605.08469), used here only as a scale. The film stack has two interfaces where the reference has one, and one thickness cannot separate them. At the peak, a net interface term of a few 10⁻⁹ m²K/W changes κ by a factor of two. No error bars are given; neighbouring points near the peak differ by up to 4 W/mK. **Would resolve it:** a thickness series, stated fit windows, both wires' raw data, a reference–reference null and an uncertainty budget.

#### I-2: The Wiedemann–Franz and phonon conclusions depend on an unchecked resistivity and on a subtraction (B-05, D-09, E-01, E-02)

ρ ≈ 800 µΩ·cm (Fig. 1, separate van der Pauw sample) is above the 125–478 µΩ·cm of a later study of a-Mo1−xSix films of other compositions and thicknesses (arXiv:2611.28927). κe = LT/ρ at 295 K is 0.9 W/mK with 800, 1.8 with 400 and 3.6 with 200 µΩ·cm, against 4.13 measured (the two are equal near 174 µΩ·cm). A total above LT/ρ is not a failure of the Wiedemann–Franz law, which concerns the electronic part; it indicates another channel or an error. The shape of the total does not show that electrons contribute nothing. By the paper's own fit, extrapolated from 55–75 K, 2.8×10⁻⁵ T³ equals LT/ρ at 10 K, and at 7.2 K the values are 0.010 (lattice) and 0.022 W/mK (electrons). **Would resolve it:** ρ measured on a bar from the 3ω chip, and κ on the same film.

#### I-3: The temperature dependence does not show what it is said to show (D-03, D-04, D-07, E-07)

Above 130 K the points fall as T^−1.47, not 1/T; the fitted line is 2060/T − 3.0, which is not a 1/T law. The T³ law rests on five points from 55 to 75 K. A T³ rise, peak and fall is the pattern of a crystal. Glasses above about 50 K are described by a minimum conductivity (Cahill and Pohl 1987, abstract), and Allen et al. describe κ rising above the plateau toward a constant (arXiv:cond-mat/9907132). Those are insulators and a-Si, not a-MoSi. Structural disorder is itself a strong limit on phonons, and no estimate supports the statement that nothing would significantly shorten their path. The film's amorphous structure is not shown (B-02). **Would resolve it:** XRD or TEM, free-exponent fits, data below 20 K.

#### I-4: Implications and mechanism go beyond the data (E-03, E-04)

The measurement is cross-plane, on 91 nm, above 54 K. Superconducting devices involve in-plane transport in much thinner films near or below Tc, where the paper's own fit, extrapolated, favours electrons. The link to weak localization is hedged and untested: no sample of different disorder was measured. A high resistivity does make the electronic term small. **Would resolve it:** in-plane data on device-thickness films below 10 K, and samples with differing disorder.

## 4. Minor and cosmetic points

- E-05: reference [12] does not mention MoSi; it explains the Mooij rule by static disorder and electron–phonon dephasing and sets direct electron–electron scattering aside (it does note that the separate electron–electron interaction correction is often seen in such alloys).
- D-05: the kinetic-theory explanation of T³ is not shown to apply; the paper voices doubt and no conclusion rests on it.
- D-08: the electronic estimate is 22 % of κ at 295 K, which is not "insignificant".
- A-02: low carrier density is not shown.
- B-02: amorphous structure asserted.
- C-05, C-06, C-07: check data, PCB circuit and wire correction are not available.
- C-08: "parasitic effects are avoided" covers electrical parasitics only.
- A-01, D-06, E-06: cited passages were not reached.
- E-08: extrapolation to other materials is untested.
- The abstract says "films"; one film is shown. Wire length, drive power and dR/dT are not given.

## 6. References

[12] supports the weak-localization reading of the negative temperature coefficient but not the electron–electron attribution. [19] supports Wiedemann–Franz for electrons at low temperature. [17] (abstract) confirms the differential method. [13] (abstract) supports an ac technique, and its physical result for glasses argues against the peak being ordinary. [7], [8] and [22] were read only as abstracts, which do not settle what they are cited for. [21] was not reached.

## 7. Methods

Sound: same-chip reference, four-probe wires, AFM thickness, Tc determination. Gaps: non-parallel 3ω responses, one thickness and no interface term, no uncertainty or calibration description, resistivity on a different sample without comparison, restricted-range power-law fits, and unavailable supplement.

## 8. What would settle the open questions

The first two form the smallest set for I-1 and I-2.

1. A thickness series (three or more) with reference–reference null, fit windows and error bars.
2. ρ on a bar on the 3ω chip.
3. XRD or TEM of the film.
4. Raw in- and out-of-phase V3ω for both wires, and the wire correction.
5. κ below 20 K, and in-plane data on thin films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: direct measurement of κ(T) | established in part |
| D-02: rise, maximum near 95 K, fall | established in part |
| E-01: κ does not satisfy Wiedemann–Franz | established in part |
| E-02: phonon-like, not electron, transport dominates | established in part |
| E-03: WF-only electrothermal models are incomplete | established in part |
| E-04: possibly related to weak localization | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Electrothermal models assume Wiedemann–Franz | 1 | Cannot Evaluate | Minor | Low |
| A-02 | Disordered SNSPD materials and weak localization | 1 | Partially Supported | Minor | Medium |
| B-01 | Composition by EDX | 1 | Supported | none | Medium |
| B-02 | The film is amorphous | 1 | Unsupported | Minor | Medium |
| B-03 | Layer thickness by AFM | 1 | Supported | none | Medium |
| B-04 | Critical temperature | 1 | Supported | none | High |
| B-05 | Resistivity of the film | 2 | Partially Supported | Major | Medium |
| B-06 | RRR consistent with weak localization | 1 | Supported | none | Medium |
| B-07 | Use of ρ at 10 K | 1 | Supported | none | High |
| C-01 | Differential method for capped conducting films | 1 | Supported | none | Medium |
| C-02 | Offset gives the film conductivity | 2 | Partially Supported | Major | Medium |
| C-03 | Film stack lies above reference | 1 | Supported | none | High |
| C-04 | κ ≃ 4.8 W/mK from the offset | 2 | Partially Supported | Major | Medium |
| C-05 | Cubic scaling check of V3ω | 1 | Cannot Evaluate | Minor | High |
| C-06 | PCB subtraction across temperature | 1 | Cannot Evaluate | Minor | High |
| C-07 | Z corrects wire differences | 2 | Cannot Evaluate | Minor | High |
| C-08 | Parasitic effects are avoided | 2 | Partially Supported | Minor | Medium |
| D-01 | Direct measurement of κ(T) | 2 | Partially Supported | Major | Medium |
| D-02 | Peak in κ(T) | 3 | Partially Supported | Major | Medium |
| D-03 | 1/T at high temperature | 2 | Contradicted | Major | High |
| D-04 | T³ at low temperature | 3 | Partially Supported | Major | Medium |
| D-05 | Kinetic-theory explanation of T³ | 3 | Unsupported | Minor | Medium |
| D-06 | Continuum models also give 1/T | 2 | Cannot Evaluate | Minor | Low |
| D-07 | Temperature dependence agrees with phonon expectations | 3 | Unsupported | Major | Medium |
| D-08 | Wiedemann–Franz contribution is insignificant | 2 | Partially Supported | Minor | High |
| D-09 | Temperature dependence shows no electronic contribution | 3 | Unsupported | Major | High |
| E-01 | κ does not satisfy Wiedemann–Franz | 2 | Partially Supported | Major | Medium |
| E-02 | Phonon-dominated transport in MoSi | 3 | Partially Supported | Major | Medium |
| E-03 | Wiedemann–Franz-only electrothermal models are incomplete | 2 | Partially Supported | Major | Medium |
| E-04 | Relation to weak localization | 2 | Partially Supported | Major | Medium |
| E-05 | Weak localization from strong electron–electron scattering | 2 | Contradicted | Minor | Medium |
| E-06 | Makinson on ideal alloys | 1 | Cannot Evaluate | Minor | Low |
| E-07 | Nothing else shortens the phonon mean free path | 2 | Unsupported | Major | Medium |
| E-08 | Other disordered SNSPD materials may behave alike | 2 | Unsupported | Minor | High |
| E-09 | Direct measurements are needed | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | V. F. Gantmakher, Mooij rule and weak localization, JETP Letters 94, 626 (2011), doi:10.1134/S0021364011200033 | full_text | confirmed |
| C-002 | O. V. Zraichenko et al., Tuning of superconducting and physical properties of Mo1-xSix thin films for Superconducting Nanowire Single-Photon Detector Applications (preprint, 2026), arXiv:2611.28927 | full_text | confirmed |
| C-003 | D. Zhao, X. Qian, X. Gu, S. A. Jajja, R. Yang, Measurement Techniques for Thermal Conductivity and Interfacial Thermal Conductance of Bulk and Thin Film Materials (preprint, 2016), arXiv:1605.08469 | full_text | corrected |
| C-004 | J. K. W. Yang et al., Modeling the Electrical and Thermal Response of Superconducting Nanowire Single-Photon Detectors, IEEE Trans. Appl. Supercond. 17, 581 (2007), doi:10.1109/TASC.2007.898660 | abstract | confirmed |
| C-005 | W. J. Skocpol, M. R. Beasley, M. Tinkham, Self-heating hotspots in superconducting thin-film microbridges, J. Appl. Phys. 45, 4054 (1974), doi:10.1063/1.1663912 | abstract | confirmed |
| C-006 | G. Schwiete, A. M. Finkel'stein, Thermal transport and Wiedemann-Franz law in the disordered Fermi liquid, Phys. Rev. B 90, 060201(R) (2014), doi:10.1103/PhysRevB.90.060201 | full_text | confirmed |
| C-007 | D. W. Song et al., Thermal conductivity of skutterudite thin films and superlattices, Appl. Phys. Lett. 77, 3854 (2000), doi:10.1063/1.1329633 | abstract | confirmed |
| C-008 | D. G. Cahill, R. O. Pohl, Thermal conductivity of amorphous solids above the plateau, Phys. Rev. B 35, 4067 (1987), doi:10.1103/PhysRevB.35.4067 | abstract | confirmed |
| C-009 | P. B. Allen, J. L. Feldman, J. Fabian, F. Wooten, Diffusons, Locons, Propagons: Character of Atomic Vibrations in Amorphous Si (preprint, 1999), arXiv:cond-mat/9907132 | full_text | confirmed |
| C-010 | X. Zhang et al., Physical properties of amorphous molybdenum silicide films for single-photon detectors (preprint, 2021), arXiv:2104.06905 | full_text | confirmed |
| C-011 | Y. Xia et al., A unified understanding of minimum lattice thermal conductivity (preprint, 2023), arXiv:2306.11917 | full_text | confirmed |
| C-012 | R. E. B. Makinson, The thermal conductivity of metals, Math. Proc. Camb. Phil. Soc. 34, 474 (1938), doi:10.1017/S0305004100020442 | abstract | confirmed |
| C-013 | P. Debye, chapter in Vorträge über die kinetische Theorie der Materie und der Elektrizität (1914); paper’s [21]; nothing attributed to it | none | unverified |

## Appendix C: Limits of this review

- The supplemental information cited by the paper was not available.
- [21] was not reached; [7], [8], [13], [17], [22] only as abstracts. The Dames 3ω review and other repository copies were blocked by this session's network settings.
- Sources read as preprints: [12] and [19], on which E-05 rests in part.
- The resistivity and amorphous-conductivity benchmarks are for other compositions or materials.
- Data points were extracted from the vector graphics of Figs. 2b and 3; raw data were not available.
- The substrate diffusivity, SiO2 conductivity, heat capacity and sound velocity used in estimates are assumed values, not verified.
