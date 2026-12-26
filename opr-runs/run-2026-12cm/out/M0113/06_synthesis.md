# Review of "Spin-orbital liquid state and liquid-gas metamagnetic transition on a pyrochlore lattice"

| | |
|---|---|
| Paper | arXiv:2612.30567v1 (Tang et al.; listed journal reference Nature Physics 19, 92, 2023; journal text not opened) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, magnetostriction, ultrasound, dielectric and specific-heat data on new Pr2Zr2O7 crystals and argues for a liquid-gas metamagnetic transition in a [111] field, strong lattice softening, a dynamical Jahn-Teller effect and a spin-orbital liquid. The main observations hold: a [111]-only metamagnetic anomaly with a sharp length step, hysteresis below 80 mK, a large softening of the (c11−c12)/2 mode and no sharp ordering anomaly down to about 0.1 K. The interpretations go further than the data. The most important reason is that no measurement on these crystals probes dynamics or separates quantum fluctuations from freezing or disorder. In addition, the ultrasound anomaly lies about 0.6 T above the transition seen by the other probes, and the T1/τ argument is inconsistent with the paper's own specific-heat fit. No claim is rated Critical: each headline claim stands in a narrower form.

**In plain language.** The authors made better crystals of a magnetic material and saw it become unusually soft when a magnetic field is applied in one direction. That is a solid and interesting observation. The stronger idea, that the material stays in a constantly fluctuating quantum liquid down to the lowest temperatures, is plausible but has not been shown by these measurements.

## 2. What the paper establishes

- Percent-level structural quality of the best crystals (A-01).
- A metamagnetic anomaly near 2.0-2.2 T only for field along [111], seen in magnetization and as a sharpening length step (B-01, B-02, B-04). The controls with other field directions and the temperature scans at 3 and 5 T (B-08) are well chosen.
- A large field-induced softening of the (c11−c12)/2 mode that grows on cooling (C-01); a zero-field minimum near 0.4 K with low-temperature hysteresis (C-03); a sign change of thermal expansion at 0.3 K removed by small fields (C-07).
- Dielectric anomalies near the transition field (D-01).
- That the Landau-Ginzburg expressions allow a common temperature dependence of length and sound velocity (E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Equilibrium first-order transition and end point are not demonstrated (B-05, B-07)

Hysteresis in λ(B) appears below 80 mK (Fig. 3a; Fig. 3b inset), but no sweep rate, rate dependence or equilibration protocol is given. Earlier work on this compound reports ac-susceptibility freezing below about 0.3 K [C-001] and equilibration times of about 500 s below 200 mK [C-002], on other, probably lower-quality, samples; the paper does not discuss this. Symmetry allows a liquid-gas transition and the anomaly grows on cooling, so the interpretation is reasonable, but a kinetic origin of the hysteresis is not excluded. Resolution: λ(B) at 30 and 50 mK at sweep rates spanning a factor of ten or more.

#### I-2: The ultrasound anomaly sits about 0.6 T above the transition and the stated cause is untested (B-10)

Fig. 2c places the 15 mK minimum of ∆v/v near 2.7 T; magnetostriction and magnetization give 2.0-2.2 T. The text calls the minimum close to Bc; the Fig. 1c caption attributes a 35 % shift to frequency dependence and divides the ultrasound points by 1.36 before overlaying them. Only one ultrasound frequency is used. Resolution: a frequency series, and magnetization and ultrasound on the same crystal. Until then the identification of the softening minimum with the transition is an assumption.

#### I-3: Persistent quantum dynamics is inferred without a dynamical measurement (C-04, C-06, C-12)

Smooth ∆v/v(T), ∆L(T) and specific heat show no sharp ordering to about 0.1 K. That does not show what fraction of doublets fluctuates, at what rate, or whether the fluctuations are quantum. The statement that the majority remains dynamic down to 15 mK rests on the softening being about ten times that of Dy2Ti2O7, a comparison across different acoustic modes (C-05). Disorder-split doublets [C-011, C-012] and freezing [C-001, C-002] are not excluded. Resolution: ac susceptibility, µSR or neutron scattering on the new crystals.

#### I-4: The hyperfine analysis does not support the fluctuation argument (C-09, C-10)

The fitted amplitude is f = 0.99 ± 0.02. The factor 1/(1+2T1/τ) is introduced as a reduction of the Schottky anomaly [C-008], yet it is equated with (µhyp/µeff)² ≈ 0.27. Far above the peak the two reductions look alike, but the data reach near it: an amplitude of 0.27 would limit the specific heat to about 1.9 J/K mole-Pr; the data of ED Fig. 6c reach about 6.7. A reduced hyperfine splitting is measured; static causes (split doublets) are not excluded. Resolution: an independent static moment, and a restated model.

#### I-5: The missing magnetization plateau does not show quantum fluctuations (E-01)

The cited calculation [C-004] keeps the 2/3 plateau with transverse exchange J⊥ = −0.15J. It omits J±± and lattice coupling, so it does not rule out the paper's idea, but it does not support it. Broad random transverse fields, reported for an earlier sample [C-011], are an alternative. Resolution: M(B) computed for the proposed model and for a disorder model.

#### I-6: The theory is not compared quantitatively with the data (E-03)

The Landau-Ginzburg expressions have undetermined coefficients and no computed curve is shown, so the statement that the theory reproduces the strong softening means that symmetry allows it. Resolution: computed ∆v/v(B,T) against Fig. 2c.

#### I-7: The spin-orbital-liquid and dynamical Jahn-Teller conclusions are suggestions, not demonstrations (F-01, F-02, F-03, F-04, F-05)

The data show a strong, anisotropic magnetoelastic response of a doublet with no sharp ordering down to about 0.1 K. Degeneracy to millikelvin temperatures, a dynamical (not static or disorder-driven) Jahn-Teller effect, a spin-orbital liquid and spin-ice correlations over 80-400 mK are not measured on these crystals. Earlier neutron work supports fluctuations in an earlier sample [C-014]. Resolution: neutron scattering and µSR on the new crystals.

## 4. Minor and cosmetic points

- A-02: Sharpness is shown against sample 3 and, in ref. 31, Pr2Hf2O7; samples 1 and 2 have near-equal NQR widths.
- A-03: The paper's own table lists a previous report of -0.05 K, and that source states -0.1 to -0.2 K.
- A-04: The fit gives f near 1, but data stop at 0.11 K, above the fitted peak, and the single-gap model is assumed.
- B-03: M rises from about 0.93 at 2.5 T to 1.14 at 7 T against a saturation of 1.25 muB per Pr.
- B-06: The value assumes an exponent of 1; other exponents move it by more than the quoted error.
- B-09: The 15 mK hysteresis is shown, but its minimum (near 2.7 T) is not close to 2.0-2.2 T; the Fig. 1c caption states the shift.
- B-11: The formula gives 0.6 K, and the later 12 kB Jeff/Bc expression gives 6 muB rather than 2.5.
- B-12: M near the kink is 0.8 to 0.9 muB; without a plateau this is consistency, not independent evidence of first order.
- C-02: Softening is visible; no Curie-Weiss fit or parameters are shown.
- C-05: Ref. 50 measured other acoustic modes; against its transverse mode the ratio is roughly five.
- C-08: Curves are smooth, but sample 1 data begin near 0.11 K, not 80 mK.
- C-11: An opened study shows Ho2Ti2O7 softening in its transverse mode; the cited abstract reports no low-temperature anomaly.
- D-02: Anomalies sharpen on cooling, but the peak moves from 0.8 to 2.4 T, unlike the metamagnetic field elsewhere.
- D-03: The plateau is absent, but the cited Dy2Ti2O7 study relates its permittivity to tetrahedral correlations, not to M squared.
- D-04: No model or control isolates a transverse contribution; disorder and sample quality are alternatives.
- E-02: A linear coupling is symmetry allowed for this doublet; its size is not determined from data.
- E-04: Plausible from the symmetry analysis but no independent measure of monopole density is given.
- E-06: Dipole freezing or a split doublet could also produce the upturn; no decomposition is made.
- E-07: The topology matches, but the theory places the end point at T of order Jzz, about ten times 60 mK.
- E-08: The account is qualitative and is not compared with a disorder model.
- F-06: A reasonable proposal; assistance of tunnelling by the Jahn-Teller effect is not shown.
- Reference numbering: "Ref. 1" is cited in the text and Methods for items that belong to ref. 26, and "Yb2Ti2O7 ...10" and "CdCr2O4 4" point to the wrong entries.
- The Fig. 1c caption gives error bars as peak width at 90 %, while Methods describes 1σ Lorentzian fits.

## 6. References

- [26] Supports in part (abstract; C-014): It supports fluctuations in an earlier sample, not the field and temperature range stated for the present crystals.
- [68] Supports (full text; C-001): The value used is the one reported.
- [28] Supports (full text; C-002): The value used is the one reported in the preprint.
- [30] Supports in part (full text; C-003): The preprint gives a different Weiss temperature from the one the paper attributes to it.
- [41] Does not support (full text; C-004): The calculation keeps the plateau with quantum fluctuations included.
- [47] Supports in part (full text; C-005): Supports the plateau difference, not the M squared contrast as a classical benchmark.
- [50] Supports in part (full text; C-006): The anomalies are smaller, but in other modes, and Ho2Ti2O7 does soften.
- [63] Could not access (abstract; C-013): The abstract does not settle whether the transverse modes flatten at millikelvin temperatures.
- [65] Supports in part (full text; C-008): Supports the formula as an amplitude reduction, not the paper's use of it against a moment ratio while the amplitude is 0.99.
- [31] Supports (full text; C-009): The derivative peak shown there is much broader.
- [29] Supports (full text; C-011): It reports disorder effects as cited.
- [39] Supports (full text; C-012): It is cited for the role of disorder, which it discusses.
- [40] Supports (abstract; C-010): The source reports the transition it is cited for.
- [66] Supports in part (full text; C-015): Vibronic coupling is shown for an excited doublet, not a low-temperature dynamical state.

## 7. Methods

Sample grading by XRD, NQR and magnetization is sound, as are the directional and high-field controls and the idea of fitting amplitude and splitting of the nuclear anomaly separately. Gaps: no sweep rates; one ultrasound frequency; dielectric data on a lower grade of crystal; specific heat of sample 1 joined from two sources and not reaching the nuclear peak; no computed theory curves; no dynamical probe; no deposited data.

## 8. What would settle the open questions

The first two form the smallest set that would address the most consequential Major findings.

1. ac susceptibility and µSR (or inelastic neutron scattering) on sample 1 down to 50 mK or below.
2. Hysteresis against sweep rate, and ultrasound at several frequencies on a crystal whose magnetization is measured.
3. A neutron bound on the transverse-field width of the new crystals.
4. Specific heat of sample 1 to 40 mK with an independent static moment.
5. Computed M(B), ∆v/v and ∆L from the proposed model and from a disorder model.
6. Deposit of raw sweeps.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: hysteresis shows first-order transition | established in part |
| B-07: liquid-gas transition without symmetry breaking | established in part |
| C-01: strong softening accompanies the transition | established |
| F-01: orbital degeneracy to millikelvin by spin-orbital interplay | established in part |
| F-02: comprehensive evidence for enhanced quantum dynamics | established in part |
| F-03: dynamical Jahn-Teller effect | established in part |
| F-04: spin-orbital liquid forms | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pr-Zr mixing and stoichiometry | 1 | Supported | — | Medium |
| A-02 | Sharper NQR and magnetic anomaly in the new crystals | 2 | Partially Supported | Minor | Medium |
| A-03 | Weiss temperature an order of magnitude below earlier reports | 2 | Contradicted | Minor | High |
| A-04 | Nuclear Schottky fit shows the clean limit | 2 | Partially Supported | Minor | Medium |
| B-01 | Kink in M(H) at about 2.2 T | 2 | Supported | — | High |
| B-02 | Anomaly only for field along [111] | 2 | Supported | — | High |
| B-03 | Essentially polarized above the kink | 2 | Contradicted | Minor | High |
| B-04 | Sharp, direction-dependent length anomaly | 2 | Supported | — | High |
| B-05 | Peak hysteresis indicates first order | 2 | Partially Supported | Major | Medium |
| B-06 | Critical end point at 60 ± 10 mK | 2 | Partially Supported | Minor | Medium |
| B-07 | Liquid-gas transition without symmetry breaking | 2 | Partially Supported | Major | Medium |
| B-08 | No phase transition at high field | 1 | Supported | — | High |
| B-09 | Ultrasound hysteresis located close to Bc | 2 | Partially Supported | Minor | High |
| B-10 | The field offset is a frequency dependence | 2 | Unsupported | Major | Medium |
| B-11 | Jeff, monopole energy and moment from Bc | 1 | Partially Supported | Minor | High |
| B-12 | Critical magnetization supports monopole condensation | 2 | Partially Supported | Minor | Medium |
| C-01 | Strong lattice softening at the transition | 2 | Supported | — | High |
| C-02 | Curie-Weiss-like softening at zero field | 1 | Partially Supported | Minor | Medium |
| C-03 | Smooth minimum and saturation with hysteresis | 1 | Supported | — | Medium |
| C-04 | No phase transition in the softening | 2 | Partially Supported | Major | Medium |
| C-05 | Softening ten times that of Dy2Ti2O7 | 2 | Partially Supported | Minor | Medium |
| C-06 | Majority of doublets dynamic to 15 mK | 3 | Unsupported | Major | Medium |
| C-07 | Length change mirrors sound velocity; sign change | 1 | Supported | — | High |
| C-08 | No specific-heat anomaly in any sample to 80 mK | 2 | Partially Supported | Minor | High |
| C-09 | Reduced hyperfine moment from electronic fluctuations | 2 | Partially Supported | Major | Medium |
| C-10 | T1/tau of order one | 2 | Contradicted | Major | Medium |
| C-11 | Transverse-mode softening absent in classical spin ices | 1 | Partially Supported | Minor | Medium |
| C-12 | Degrees of freedom remain dynamic down to 80 mK | 3 | Partially Supported | Major | Medium |
| D-01 | Dielectric anomalies centred on Bc | 1 | Supported | — | Medium |
| D-02 | Metamagnetic signatures develop and sharpen | 2 | Partially Supported | Minor | Medium |
| D-03 | Dielectric response unlike a classical spin ice | 2 | Partially Supported | Minor | Medium |
| D-04 | Dielectric data reveal transverse contributions | 2 | Unsupported | Minor | Medium |
| E-01 | Missing plateau attributed to quantum fluctuations | 2 | Unsupported | Major | Medium |
| E-02 | Enhanced coupling reflects a linear quadrupole-strain term | 2 | Partially Supported | Minor | Medium |
| E-03 | Landau-Ginzburg theory reproduces the softening | 2 | Partially Supported | Major | High |
| E-04 | Lattice jump tracks monopole density | 2 | Partially Supported | Minor | Low |
| E-05 | Similar temperature dependence from shared susceptibilities | 1 | Supported | — | Medium |
| E-06 | Upturn ascribed to quadrupole susceptibility | 2 | Unsupported | Minor | Medium |
| E-07 | Theoretical phase diagram matches experiment | 2 | Partially Supported | Minor | Medium |
| E-08 | Gradual hardening explained by quantum spin ice phenomenology | 2 | Partially Supported | Minor | Medium |
| F-01 | Degeneracy survives to millikelvin by spin-orbital interplay | 3 | Partially Supported | Major | Medium |
| F-02 | Comprehensive evidence for enhanced quantum dynamics | 3 | Partially Supported | Major | Medium |
| F-03 | Dynamical Jahn-Teller effect | 3 | Partially Supported | Major | Medium |
| F-04 | A spin-orbital liquid forms at low T and field | 3 | Partially Supported | Major | Medium |
| F-05 | Spin-ice correlations over 80-400 mK | 2 | Unsupported | Major | Medium |
| F-06 | Route to quantum spin-orbital liquid and strain control | 3 | Partially Supported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Matsuhira et al., Spin freezing in the pyrochlore antiferromagnet Pr2Zr2O7, J. Phys.: Conf. Ser. 145, 012031 (2009) | full text | confirmed |
| C-002 | Petit et al., Antiferroquadrupolar correlations in the quantum spin ice candidate Pr2Zr2O7, Phys. Rev. B 94, 165153 (2016) | full text | confirmed |
| C-003 | Tokiwa et al., Discovery of emergent photon and monopoles in a quantum spin liquid, J. Phys. Soc. Jpn. 87, 064702 (2018) | full text | confirmed |
| C-004 | Bojesen and Onoda, Quantum spin ice under a [111] magnetic field, Phys. Rev. Lett. 119, 227204 (2017) | full text | confirmed |
| C-005 | Saito et al., Magnetodielectric response of the spin-ice Dy2Ti2O7, Phys. Rev. B 72, 144422 (2005) | full text | confirmed |
| C-006 | Erfanifam et al., Ultrasonic investigations of the spin ices Dy2Ti2O7 and Ho2Ti2O7, Phys. Rev. B 90, 064409 (2014) | full text | confirmed |
| C-007 | Wilkinson et al., The FAIR Guiding Principles, Sci. Data 3, 160018 (2016), doi:10.1038/sdata.2016.18 | full text | confirmed |
| C-008 | Mirebeau et al., Ordered spin ice state and magnetic fluctuations in Tb2Sn2O7, Phys. Rev. Lett. 94, 246402 (2005) | full text | confirmed |
| C-009 | Sibille et al., Candidate quantum spin ice in the pyrochlore Pr2Hf2O7, Phys. Rev. B 94, 024436 (2016) | full text | confirmed |
| C-010 | Sakakibara et al., Observation of a liquid-gas-type transition in Dy2Ti2O7, Phys. Rev. Lett. 90, 207205 (2003) | abstract | confirmed |
| C-011 | Wen et al., Disordered route to the Coulomb quantum spin liquid, Phys. Rev. Lett. 118, 107206 (2017) | full text | confirmed |
| C-012 | Benton, Instabilities of a U(1) quantum spin liquid in disordered non-Kramers pyrochlores, Phys. Rev. Lett. 121, 037203 (2018) | full text | confirmed |
| C-013 | Nakanishi et al., Elastic properties of the rare-earth dititanates R2Ti2O7, Phys. Rev. B 83, 184434 (2011) | abstract | confirmed |
| C-014 | Kimura et al., Quantum fluctuations in spin-ice-like Pr2Zr2O7, Nat. Commun. 4, 1934 (2013) | abstract | confirmed |
| C-015 | Xu et al., Importance of dynamic lattice effects for crystal field excitations in Pr2Zr2O7, Phys. Rev. B 104, 075125 (2021) | full text | confirmed |
| C-016 | JCGM 100:2008, Guide to the expression of uncertainty in measurement, doi:10.59161/JCGM100-2008E | full text | confirmed |

## Appendix C: Limits of this review

- The published journal version was not opened; this review is of arXiv v1.
- Ref. 25 and the other references outside the reading list were not read.
- Refs. 28, 29, 30, 31, 39, 41, 47, 50, 65 and 66 were read as arXiv preprints.
- No raw data were available; values from figures carry reading uncertainties.
- Extrapolating the relaxation time of ref. 28 to lower temperature is this review's hypothesis, on a different sample.
- Three sources (refs. 26, 40, 63; C-014, C-010, C-013) are confirmed from abstracts only; statements resting on them are limited to what the abstracts say.
- The two methodological sources (C-007, C-016) were opened during verification and are cited for standard practice only.
