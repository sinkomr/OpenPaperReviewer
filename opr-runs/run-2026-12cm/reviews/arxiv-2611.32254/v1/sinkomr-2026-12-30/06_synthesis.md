# Review of "Symmetry-dependent field-induced elastic renormalization in the quantum-critical medium-entropy alloy NiCoCr0.8"

| | |
|---|---|
| Paper | arXiv:2611.32254v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-30 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ultrasound measurements of C11, Ct = (C11 − C12)/2 and C44 in NiCoCr0.8. The zero-field stiffening on cooling stands. So does a softening of the Ct mode in a field along [110], of about 31, 49 and 66 ppm at 3 K and 3, 5 and 7 T, although no reproducibility or uncertainty is given. The second half of the headline, an opposite hardening of the bulk (A1g) modulus, is established only in part. The main reason: the plotted bulk response in Fig. 4(b) is exactly the Ct data multiplied by −0.404, so the measured C11 field differences of Fig. 3(a) do not enter it. Using them, the hardening at 3 K and 3 T drops from 13 to about 2 ppm, and the sign reverses at higher temperatures at 3 and 5 T. In addition, a [110] field breaks the cubic symmetry on which the bulk/tetragonal split rests.

**In plain language.** The researchers timed sound waves in a metal alloy while applying a magnetic field. One kind of shear stiffness gets very slightly softer in the field, and the data show this. The claim that the resistance to uniform compression gets stiffer is a calculation from two measurements, and the calculation shown does not include the changes seen in one of them.

## 2. What the paper establishes

- All three zero-field moduli harden on cooling to 3 K, with no pronounced softening (B-01, B-02). There is no localized-moment elastic instability (B-03).
- The Ct mode softens in field, ordered by field, fading toward 30 K (C-03, C-04, C-05, C-06). C11 changes little and without the same ordering (C-01, C-02).
- The Ct change is smooth through the crossover temperatures of Ref. [5] (E-05, E-06); the T* values and the Ct values there are reproduced (E-01, E-02).
- Showing absolute curves, ratio plots for both measured modes and the statement that CB is not an independent measurement made it possible to check the derivation.
- Background statements match the sources opened (A-02 to A-07, A-09, A-10, F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measured C11 field dependence is missing from the derived bulk response (D-01, D-03, D-04, E-03)

The paper says CB was formed from C11 and Ct using smooth fits to C11(T) at each field. Algebraically ΔCB/CB = 1.404 ΔC11/C11 − 0.404 ΔCt/Ct. Marker positions read from the vector figures show that Fig. 4(b) equals the second term alone at all 108 points (to within 0.3 ppm), including outliers. The C11 differences in Fig. 3(a), up to −15 ppm, are absent. With them: at 3 K the hardening is about 2, 19 and 27 ppm (printed: 13, 20, 27); at 3 T and 5 T ΔCB/CB turns negative in the upper part of the range; at T* the values are about 15, 6 and 10 ppm (printed: 8.7, 9.8, 11.4). Fig. 4(a) differs in the same way from C11 − (4/3)Ct computed from Fig. 2. The 7 T result is essentially unaffected, and the printed 5 T value at 3 K nearly so; it is the 3 T value and the positive, monotonic temperature dependence at 3 and 5 T that fail. If the authors regard the C11 excursions as noise, that noise, multiplied by 1.4, has to appear as an uncertainty on CB of the same size as the effect.

![ΔCB/CB as plotted, compared with the value from the Fig. 3 data](figures/bulk_modulus_check.png)

*Black squares: Fig. 4(b). Orange: computed from the markers of Fig. 3(a) and 3(b). Blue line: Fig. 3(b) alone times −0.404, which runs through every black square. Redrawn from Figs. 3 and 4 of Watanabe et al., arXiv:2611.32254v1; values extracted from the vector graphics and recombined by this review.*

Resolution: publish the fitted C11 curves and recompute Fig. 4 and the T* values with uncertainties.

#### I-2: The bulk/tetragonal interpretation assumes cubic symmetry in a [110] field (D-02, D-05, D-06, F-02)

With H ∥ [110] the field-induced stiffness is no longer cubic. The measured C11 (k ∥ [001]) and Ct (k ∥ [110]) modes are two independent constants of an orthorhombic frame, and C11 − (4/3)Ct need not be the bulk modulus, nor Ct a pure Eg channel. The changes at issue are of order 10⁻⁵, the scale on which induced anisotropy acts. One direction-dependent term can be estimated: Lorentz-force stiffening of about 9 ppm for the C11 mode and 2 ppm for Ct at 7 T (calculation, Section 7). The narrower statement that stands: the two measured modes respond differently. The opposite sign of CB and Ct follows automatically once ΔC11 is taken as zero. Resolution: a direct bulk measurement in field (magnetostriction or compressibility), or enough modes and field directions to separate the tensor components.

#### I-3: ppm reliability between sweeps is not demonstrated (A-01, F-05)

No uncertainty, noise figure or repeat is given. The H = 0 data of the Fig. 1 insets and Fig. 2 differ at 3 K by 146 ppm in C11 and 285 ppm in Ct while agreeing at 29.5 K, which is several times the field effect. The field ordering of Ct argues that the Fig. 2–3 series is internally consistent, so C-03 stands, but how consistent is not shown. Resolution: repeated sweeps and a field sweep at fixed temperature; explain the Fig. 1/Fig. 2 difference.

## 4. Minor and cosmetic points

- A-08: cold working is plastic deformation; it does not show elastic-strain coupling.
- D-07: the "partial cancellation" in C11 is the definition of CB rearranged.
- F-01: Lorentz-force and length-change terms are not separated from the free-energy response.
- E-04, E-07: the link to the quantum-critical crossover is not shown. The signal is smooth and finite over the whole window that contains T*, which any field- and temperature-dependent magnetoelastic coupling would give; the near-constant ΔCB at T* rests on the values in I-1, and "same order" is equally true of ΔCt. The paper words both statements cautiously and its abstract and Summary do not rely on them. Resolution: test the H/T^1.5 scaling of Ref. [5] on the Ct data.
- F-03: the local-environment mechanism has no data behind it; the paper calls it only possible.
- The exponent in T* = 5.62 H^0.67 carries ±0.05 in Ref. [5]; at 7 T this alone spans about 18.8–22.8 K.
- C44 (and C11) show small steps near 27–43 K at H = 0 that are not discussed.
- Ref. [7] could not be opened.

## 6. References

Refs. [4], [5] and [18] were read in full and support their use, except that [5] supports the strain-coupling inference (A-08) only in part. The background ultrasound references opened support the statements made; two were read as abstracts only. Ref. [7] was not opened.

## 7. Methods

Sound: single crystals with a documented growth route; a ppm-capable technique; raw moduli and ratios both shown; C11 and Ct fields compared at the same temperatures. Gaps: no reproducibility or uncertainty; the C11 fits are not shown and the plotted result does not reflect the measured C11 differences; cubic symmetry is assumed in field; no statement on length-change or Lorentz-force terms; no data statement. The Lorentz-force estimate is (B²/µ0)/(1+β²) with β = ωρ0/(µ0v²), using ρ0 of order 80 µΩ cm from Ref. [5]; it stiffens, so it cannot produce the Ct softening.

## 8. What would settle the open questions

1. Recompute Fig. 4 from the measured C11(T,H), with fits and uncertainties shown. No new measurement needed. (Smallest set for I-1.)
2. Repeated zero-field and in-field sweeps, and field sweeps at fixed temperature. (I-3, and the error bar for I-1.)
3. Magnetostriction or another direct bulk probe, or further modes and field directions. (I-2.)
4. State the length-change and Lorentz-force corrections.
5. Scaling test of ΔCt against H/T^1.5. (E-04, E-07.)

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: zero-field moduli harden monotonically | established |
| B-02: no pronounced zero-field softening | established |
| C-06: a renormalization of order 10⁻⁵ is resolved | established |
| C-03: Ct softens with field | established |
| D-02: the derived bulk modulus hardens | established in part |
| D-06: opposite responses of the two symmetry channels | established in part |
| E-05: develops in the QC regime, continuous across the crossover | established |
| F-05: symmetry-resolved ultrasound is a sensitive probe | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ppm precision | 2 | Partially Supported | Major | Medium |
| A-02 | 300 K velocities | 1 | Supported | none | High |
| A-03 | Homogeneous fcc solid solution | 1 | Supported | none | High |
| A-04 | Quantum-critical region near x = 1 | 1 | Supported | none | High |
| A-05 | Ferromagnetic QCP near x = 0.8 | 1 | Supported | none | High |
| A-06 | Cr frustration | 1 | Supported | none | High |
| A-07 | Field-tuned Fermi liquid | 1 | Supported | none | High |
| A-08 | Strain sensitivity implies lattice coupling | 1 | Partially Supported | Minor | High |
| A-09 | Ultrasound anomalies in other metals | 1 | Supported | none | Medium |
| A-10 | Earlier magnetoelastic studies | 1 | Supported | none | High |
| B-01 | Monotonic zero-field hardening | 1 | Supported | none | High |
| B-02 | No zero-field softening | 1 | Supported | none | Medium |
| B-03 | Not a localized-moment instability | 1 | Supported | none | Medium |
| C-01 | C11 curves overlap | 1 | Supported | none | High |
| C-02 | No comparable field dependence in C11 | 1 | Supported | none | High |
| C-03 | Ct softens with field | 2 | Supported | none | Medium |
| C-04 | Ct values at 3 K | 2 | Supported | none | Medium |
| C-05 | Temperature dependence of softening | 1 | Supported | none | High |
| C-06 | Renormalization of order 10^-5 resolved | 2 | Supported | none | Medium |
| D-01 | Stated construction of CB | 2 | Contradicted | Major | High |
| D-02 | CB hardens | 2 | Partially Supported | Major | High |
| D-03 | CB positive and monotonic | 2 | Contradicted | Major | High |
| D-04 | CB hardening values at 3 K | 2 | Partially Supported | Major | High |
| D-05 | Cubic decomposition in a [110] field | 2 | Unsupported | Major | Medium |
| D-06 | Opposite responses of two channels | 2 | Partially Supported | Major | High |
| D-07 | C11 weak by cancellation | 1 | Partially Supported | Minor | High |
| E-01 | Crossover temperatures | 1 | Supported | none | High |
| E-02 | Ct at T* | 1 | Supported | none | High |
| E-03 | CB at T* | 2 | Contradicted | Major | High |
| E-04 | Common degree of renormalization at T* | 2 | Unsupported | Minor | Medium |
| E-05 | Continuous across the crossover | 2 | Supported | none | Medium |
| E-06 | Consistent with a crossover | 1 | Supported | none | Medium |
| E-07 | Close connection to the crossover | 2 | Unsupported | Minor | Medium |
| F-01 | Field dependence from free-energy strain dependence | 1 | Partially Supported | Minor | Medium |
| F-02 | Not a uniform suppression | 2 | Unsupported | Major | Medium |
| F-03 | Reorganization of correlations | 2 | Unsupported | Minor | Medium |
| F-04 | Local-environment dependence of Cr moments | 1 | Supported | none | High |
| F-05 | Sensitive symmetry-resolved probe | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | B. C. Sales et al., Quantum critical behavior in the asymptotic limit of high disorder in the medium entropy alloy NiCoCr0.8, npj Quantum Materials 2, 33 (2017) | full_text | confirmed |
| C-002 | B. C. Sales et al., Quantum Critical Behavior in a Concentrated Ternary Solid Solution, Scientific Reports 6, 26179 (2016) | full_text | confirmed |
| C-007 | A. E. Petrova, S. M. Stishov, Field evolution of the magnetic phase transition in the helical magnet MnSi inferred from ultrasound studies, Phys. Rev. B 91, 214402 (2015) | full_text | confirmed |
| C-008 | G. Bruls et al., Phonon effects at the metamagnetic transition in CeRu2Si2, Phys. Rev. B 42, 4329 (1990) | abstract | confirmed |
| C-009 | M. Yoshizawa et al., Emergence of Elastic Softening Featuring Ultra-Slow Dynamics Around Magnetic Critical Endpoint in UCoAl, J. Phys. Soc. Jpn. 92, 104603 (2023) | full_text | confirmed |
| C-010 | Y. Nakanishi et al., Elastic property of the Yb-based heavy fermion compound YbPtSb, Phys. Status Solidi B 247, 754 (2010) | abstract | confirmed |
| C-012 | T. Watanabe et al., Observation of elastic anomalies driven by coexisting dynamical spin Jahn-Teller effect and dynamical molecular-spin state in MgCr2O4, Phys. Rev. B 86, 144413 (2012) | full_text | confirmed |
| C-013 | T. Watanabe et al., Multiple lattice instabilities resolved by magnetic-field and disorder sensitivities in MgV2O4, Phys. Rev. B 90, 100407 (2014) | full_text | confirmed |
| C-014 | T. Watanabe et al., Softening of breathing elastic mode and trigonal elastic mode in the disordered pyrochlore magnet NaCaCo2F7, Phys. Rev. B 101, 214425 (2020) | full_text | confirmed |
| C-015 | T. Watanabe et al., Elastic softness of low-symmetry frustrated ATi2O5 (A = Co, Fe), Phys. Rev. B 111, 024426 (2025) | full_text | confirmed |
| C-017 | C. Niu et al., Magnetically-driven phase transformation strengthening in high entropy alloys, Nat. Commun. 9, 1363 (2018) | full_text | confirmed |
| C-018 | B. Lüthi, Physical Acoustics in the Solid State, Springer (2005) | metadata | unverified |

## Appendix C: Limits of this review

- Values were read from the vector graphics of the PDF, not from the authors' data.
- The smooth C11 fits are not given, so why they remove the field differences cannot be determined.
- Ref. [7] was not opened; the four ad hoc checklist items are unverified judgement.
- Refs. [9] and [11] were read as abstracts. Most background references were read as arXiv versions.
- References [1]–[3], [6], [12], [16], [17] had their records checked, but their content was not assessed.
- The supplementary figures of Ref. [5] were not opened.
