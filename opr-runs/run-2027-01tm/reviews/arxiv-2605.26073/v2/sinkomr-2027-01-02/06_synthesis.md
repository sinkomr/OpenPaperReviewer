# Review of "Magneto-optic phonon resonances in magnetic topological EuCd2As2 via helical Raman spectroscopy"

| | |
|---|---|
| Paper | arXiv:2605.26073v2 |
| Notices on the paper | none found on the arXiv abstract page (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports polarization- and helicity-resolved Raman spectra of phonons in ferromagnetic (FM) and antiferromagnetic (AFM) EuCd2As2 crystals. The mode assignment holds, and in the FM crystal a c-axis field produces a clear helicity contrast that reverses with the field, large for the 12.5 meV mode. Two explanations do not hold. The small AFM contrast is attributed to almost no net magnetization, but published magnetometry shows the AFM phase already reaches a quarter to a third of its saturation magnetization along c at 0.5 T, 60% or more of the FM value. The low-temperature intensity rise is attributed to spin-phonon coupling, but it starts far below Tc and the cited theory's thermal factor is left out. The quoted 60% and the saturation are stronger than the data shown.

**In plain language.** The researchers shine circularly polarized laser light on a magnetic crystal and see that, in a magnetic field, one vibration of the atoms responds differently to left- and right-handed light. That effect is visible. The paper's account of why a sister crystal shows almost none of it does not agree with earlier magnetic measurements. Its evidence that magnetism strengthens the signals on cooling is also weaker than stated.

## 2. What the paper establishes

- **Mode spectrum and symmetry (B-01, B-02, B-03).** Peaks at 8.2, 12.5, 20.5 and about 21.9 meV, assigned Eg, A1g, A1g, Eg by circular selection rules, with DFT values 8 to 10 percent lower in the same order.
- **Smooth temperature dependence (C-01, C-03).** No new peaks and no resolved frequency or width anomaly at Tc.
- **Field-induced helicity contrast (D-03).** No contrast at zero field, reversal with field sign, a slope that falls on warming, and a much larger effect for the 12.5 meV mode than the 20.5 meV mode. The mode dependence argues against a simple optical artefact. Both A modes respond, and the E mode does not (D-11).
- **AFM null results (E-01, E-03, E-04).** Similar frequencies, no resolved intensity anomaly at TN, and a field response far below that of FM peak II.
- **Controls done.** Zero-field, high-temperature, E-mode and AFM comparisons are all shown.
- Also supported: two magnetic ground states exist (A-01), and no E-mode DCP trend is resolved (D-09).

## 3. Main problems

### 3.1 Critical

#### I-1: Magnetization does not explain the AFM null (E-05)

Page 8 argues that 0.5 T is far below the field that aligns the AFM spins, so net magnetization and DCP stay near zero. Below saturation along c the moments cant and M grows with field. The paper quotes the same 1.6 T for the FM crystal. Published saturation fields along c are 1.55 T (AFM, Rahn et al., C-002), about 2 T (including Sn-flux AFM crystals, Jo et al., C-003) and about 1.4 T (FM, ref. [13], C-001). Published M(H) curves at 0.5 T and 2 K give 1.8 to 2.45 muB for AFM crystals (C-002, C-003) and 2.9 muB for an FM crystal (C-003). If DCP of the 12.5 meV mode followed magnetization as in the FM crystal, the AFM value would be about 0.36 to 0.48; it is 0.01 ± 0.02. Even a fully saturated FM crystal would leave a prediction of about 0.16. The AFM null is then an interesting unexplained result, and it also shows that magnetization alone does not fix the FM response. This would be overturned if M(H) of these AFM crystals showed a far smaller c-axis moment.

#### I-2: The intensity rise and its attribution to spin-phonon coupling (C-05, C-06, C-07)

Fig. 2d shows peak II flat at about 0.45 from T/Tc = 2 to 0.3, and peak III flat at about 0.76 from 2.7 to 0.6. II rises only below about 0.3 Tc (8 K) and III below about 0.6 Tc (16 K), so the statement that the rapid rise is aligned with the transition at 26 K is contradicted by the figure. Peak I is too noisy to show a rise, and IV is not plotted. The cited theory gives S(T) = (n0+1)|R + M<S0·S1>|^2 (C-005); the paper drops (n0+1). Dividing it out removes most of the fall on cooling and leaves a rise of about 20 to 25 percent between 26 and 4.2 K for II and III. "Intensity" is not defined although II narrows about fourfold, and heating is not bounded. The AFM crystal shows no rise (Fig. S9), but it was measured only down to 0.47 TN. Spin-dependent scattering remains possible, but is not shown. It would be supported by Bose-corrected integrated areas that follow the spin correlation measured on the same crystal.

### 3.2 Major

#### I-3: 60% and saturation are stronger than the data (D-04, D-05)

Fig. 3d reaches about 0.55 to 0.56 for one field sign and 0.42 for the other; only the fit line reaches 0.60. Reversing the magnetization should only change the sign, and the 0.13 difference is far outside the 0.01 error bars. The plateau rests on one step, 400 to 500 mT (II at 10 K still rises slightly), of a permanent-magnet field whose value at the sample is not given. The cause offered, magnetization saturation, conflicts with the same page, which says 500 mT does not align the spins (above 1.6 T needed).

#### I-4: The mechanism is narrower than stated (D-01)

A field-induced, field-odd antisymmetric component is established for the FM crystal. That induced magnetization alone sets it is not (see I-1), and no M(H) is shown to compare with.

#### I-5: Comparison with calculations that were not made (B-04)

The DFT is harmonic and FM only: it gives no linewidths and no AFM phonons. The FM frequency comparison stands.

#### I-6: Isotropy does not exclude in-plane magnetic anisotropy (B-05)

The measured isotropy is what the paramagnetic D3d symmetry already gives. Averaging over in-plane domains, or a term below the unquoted noise floor, would look the same. An aligning in-plane field with a stated upper limit would test it.

#### I-7: Topological framing (F-01)

No result here probes band topology. The single-Weyl-pair proposal applies to moments along c (refs. [4], [13]), and Santos-Cottin et al. report a 0.77 eV gap in antiferromagnetic EuCd2As2 (C-004), which the paper does not discuss. The phonon results do not depend on it.

## 4. Minor and cosmetic points

- A-02: an inversion-preserving A-type order appears to forbid a linear magnetoelectric response.
- A-03: the single-Weyl-pair premise holds for c-aligned moments (stated on p. 2) and is disputed by a gap report on AFM crystals.
- A-04: 6 cm-1 is 0.74 meV, but fitted widths are 0.19 to 0.30 meV and the spectra resolve them; correct the figure or describe the deconvolution.
- A-05: heating is not bounded. Estimate for 0.3 mW absorbed in a 0.7 um spot: 107, 36, 11, 3.6 K at conductivity 1, 3, 10, 30 W/m K.
- A-06: a reported 30 degree moment canting (refs. [13], [16]) is omitted.
- B-06: no evidence assigns the broad bands to Eu electronic transitions.
- B-07: mode intensity ratios differ strongly between 532 and 785 nm, so a common fourth-power factor is not the explanation.
- C-02, E-02: some III points lie several error bars off the anharmonic curves.
- C-04: Tables S1, S2 reproduce the curves only if every x is multiplied by 26; the definition of x is dimensionally wrong.
- D-02: at 100 K and 500 mT a DCP of about 0.045 remains.
- D-06: refs. [29], [30] do not establish M proportional to B here.
- D-07: saturation is put down to magnetization saturation, although the same page says 500 mT is far below the 1.6 T needed.
- D-08: the tail above Tc follows field-induced, not residual, magnetization.
- D-10: the A-mode tensor is used to explain an E-mode result.
- D-12: peak heights in Fig. 3b,c give III DCP of +0.12 and -0.09; Fig. S7 gives about 0.07.
- D-13: ordering alone produces no contrast in Fig. 3a.
- F-02: no evidence is offered for the applications.
- Cosmetic: "1200 grooves/nm" should read /mm; Fig. S3 caption swaps the configurations; Fig. 2c caption and Table S1/S2 headings misnumber the modes; p. 7 writes "resonance II (A1g2)" for III.

## 5. Concerns raised at intake

None: standard review.

## 6. References

- Support their use: [15] (two ordering types), [16] (ferromagnetic state).
- Support in part: [4] (Weyl pair only with c-aligned moments), [13] (easy plane; saturation 1.4 T, canting), [25] (spin-dependent term, but with a thermal factor the paper drops; read as abstract only).
- Does not support: [29] for proportionality of Mz to field (read as preprint).
- Could not access: [30] (abstract only, different material). Refs. [21], [24], [31]-[34] and the rest were not opened.
- Not cited and relevant: Rahn et al. (C-002), Santos-Cottin et al. (C-004).

## 7. Methods

Mode assignment and the set of helicity controls are sound. The gaps that affect several results at once are: no M(H) for either crystal, no instrument response or intensity definition, no thermal-factor correction, uncalibrated permanent-magnet fields, no heating bound, no replicate counts, and data available only on request.

## 8. What would settle the open questions

The first two form the smallest set that resolves the Critical findings.

1. M(H) along c to saturation for the measured FM and AFM crystals, and DCP against M for both up to about 2 T (I-1, I-3, I-4).
2. Bose-corrected integrated intensities over a repeated cooldown with dense points from 4 to 40 K, fitted to the spin correlation (I-2).
3. Field measured at the sample, full loops at one spot, and a non-magnetic reference (I-3).
4. Measured instrument line shape and the fit procedure (A-04).
5. A laser power series at 4.2 K.
6. In-plane-field polarization scan (I-6); AFM and anharmonic calculations (I-5); gap and carrier density of these crystals (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: positions and linewidths agree with first principles | established in part |
| B-05: no in-plane magnetic anisotropy | established in part |
| C-05: intensities rise below Tc | established in part |
| C-06: rise due to spin-phonon coupling | not established |
| D-01: field-induced antisymmetric tensor from magnetization | established in part |
| D-04: DCP reaches 60% | established in part |
| D-05: saturation above 400 mT | established in part |
| D-11: A modes distinguished by helical magneto-Raman | established |
| E-03: hardly any spin-phonon coupling in AFM | established |
| E-04: negligible AFM DCP | established |
| E-05: because net magnetization is almost zero | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | two magnetic ground states | 1 | Supported |  | High |
| A-02 | magnetoelectric response of the AFM phase | 2 | Unsupported | Minor | Medium |
| A-03 | ideal Weyl candidate | 2 | Partially Supported | Minor | Medium |
| A-04 | 6 cm-1 resolution | 1 | Contradicted | Minor | High |
| A-05 | power avoids heating | 1 | Unsupported | Minor | Medium |
| A-06 | in-plane spins | 1 | Partially Supported | Minor | High |
| B-01 | resonance positions | 1 | Supported |  | High |
| B-02 | E and A assignment | 1 | Supported |  | High |
| B-03 | DFT underestimates but agrees | 1 | Supported |  | High |
| B-04 | positions and linewidths agree with first principles | 2 | Partially Supported | Major | High |
| B-05 | no in-plane magnetic anisotropy | 2 | Partially Supported | Major | Medium |
| B-06 | omega1 and omega2 as Eu electronic transitions | 2 | Unsupported | Minor | Medium |
| B-07 | weaker 785 nm signal from the fourth-power law | 1 | Unsupported | Minor | High |
| C-01 | no new resonances below Tc | 1 | Supported |  | High |
| C-02 | anharmonic model captures the widths | 1 | Partially Supported | Minor | High |
| C-03 | no frequency or width anomaly below Tc | 1 | Supported |  | Medium |
| C-04 | printed fit parameters | 1 | Contradicted | Minor | High |
| C-05 | intensity falls, then rises below Tc | 2 | Partially Supported | Major | High |
| C-06 | enhancement attributed to spin-phonon coupling | 2 | Unsupported | Critical | Medium |
| C-07 | rapid increase aligned with the FM transition | 2 | Contradicted | Major | High |
| D-01 | field-induced antisymmetric tensor | 2 | Partially Supported | Major | Medium |
| D-02 | equal intensities at zero field and at 100 K | 1 | Partially Supported | Minor | High |
| D-03 | contrast reverses with field | 2 | Supported |  | High |
| D-04 | DCP reaches 60% | 2 | Partially Supported | Major | High |
| D-05 | saturation after 400 mT | 2 | Partially Supported | Major | Medium |
| D-06 | linear because Mz follows the field | 2 | Partially Supported | Minor | Medium |
| D-07 | saturation because magnetization saturates | 2 | Contradicted | Minor | High |
| D-08 | tail above Tc from residual magnetization | 1 | Partially Supported | Minor | High |
| D-09 | flat cross-circular DCP for E modes | 1 | Supported |  | High |
| D-10 | why the cross-circular response vanishes | 1 | Unsupported | Minor | Medium |
| D-11 | A-mode peaks distinguished by field-dependent helical Raman | 2 | Supported |  | Medium |
| D-12 | the III DCP values | 2 | Partially Supported | Minor | Medium |
| D-13 | ordering alone makes the tensor antisymmetric | 2 | Unsupported | Minor | High |
| E-01 | similar positions | 1 | Supported |  | High |
| E-02 | AFM data follow the anharmonic model | 1 | Partially Supported | Minor | High |
| E-03 | no spin-phonon coupling seen in AFM | 1 | Supported |  | Medium |
| E-04 | negligible AFM DCP | 1 | Supported |  | Medium |
| E-05 | the cause is almost zero net magnetization | 2 | Contradicted | Critical | High |
| F-01 | understanding of topology and magnetism | 2 | Partially Supported | Major | High |
| F-02 | applications | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Roychowdhury et al., Anomalous Hall Conductivity and Nernst Effect of the Ideal Weyl Semimetallic Ferromagnet EuCd2As2, Advanced Science 10, 2207121 (2023); doi:10.1002/advs.202207121 | full_text | confirmed |
| C-002 | Rahn et al., Coupling of magnetic order and charge transport in the candidate Dirac semimetal EuCd2As2, Physical Review B 97, 214422 (2018); arXiv:1803.07061 | full_text | confirmed |
| C-003 | Jo et al., Manipulating magnetism in the topological semimetal EuCd2As2, Physical Review B 101, 140402 (2020); arXiv:2002.10485 | full_text | confirmed |
| C-004 | Santos-Cottin et al., EuCd2As2: a magnetic semiconductor (2023); arXiv:2301.08014 | full_text | confirmed |
| C-005 | Suzuki and Kamimura, Theory of Spin-Dependent Phonon Raman Scattering in Magnetic Crystals, J. Phys. Soc. Jpn. 35, 985 (1973); doi:10.1143/jpsj.35.985 | abstract | confirmed |
| C-006 | Taddei et al., Single pair of Weyl nodes in the spin-canted structure of EuCd2As2, Physical Review B 105, L140401 (2022); arXiv:2012.01555 | full_text | confirmed |
| C-007 | Soh et al., Ideal Weyl semimetal induced by magnetic exchange, Physical Review B 100, 201102 (2019); arXiv:1901.10022 | full_text | confirmed |
| C-008 | McCreary et al., Distinct magneto-Raman signatures of spin-flip phase transitions in CrI3, Nature Communications 11, 3879 (2020); arXiv:1910.01237 | full_text | confirmed |
| C-009 | Akbar et al., Low temperature Voigt effect in the terbium gallium garnet crystal, Optics Express 25, 30550 (2017); doi:10.1364/oe.25.030550 | abstract | confirmed |
| C-010 | Albrecht, On the Theory of Raman Intensities, J. Chem. Phys. 34, 1476 (1961); doi:10.1063/1.1701032 | metadata | unverified |
| C-011 | Balkanski et al., Anharmonic effects in light scattering due to optical phonons in silicon, Physical Review B 28, 1928 (1983); doi:10.1103/physrevb.28.1928 | metadata | unverified |
| C-012 | Anastassakis and Burstein, Morphic effects. V. Time reversal symmetry and the mode properties of long wavelength optical phonons, J. Phys. C 5, 2468 (1972); doi:10.1088/0022-3719/5/17/021 | metadata | unverified |

## Appendix C: Limits of this review

- Ref. [13] was read as published text without its figures; [4], [15], [16], [29] and both uncited papers as arXiv versions; [25] and [30] as abstracts. Refs. [21], [24], [31]-[34] and the background references were not opened.
- Values read from figures carry the reading uncertainties stated; no raw data were available.
- The inversion-symmetry argument (A-02), the Eu2+ level argument (B-06) and the selection-rule background rest on established physics with no source opened.
- Heating and DCP estimates are calculations with assumed parameters.
- No search was made for newer work on Raman scattering in EuCd2As2 beyond one arXiv query.
