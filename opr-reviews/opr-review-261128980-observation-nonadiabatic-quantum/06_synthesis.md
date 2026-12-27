# Review of "Observation of nonadiabatic quantum tunneling in a driven correlated insulator"

| | |
|---|---|
| Paper | arXiv:2611.28980, version v1 |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper pumps NiPS3 (gap 1.8 eV) with sub-gap pulses from 2 eV down to 0.35 eV, at fields up to 19 MV/cm. It uses transient reflectivity and a coherent acoustic phonon as measures of the photocarrier density. It reports three things. Perturbative two- and three-photon absorption at high photon energy. Photon-energy steps near Δ/3, Δ/5 and Δ/6 that persist at low photon energy, where the field dependence is far weaker than the perturbative laws. A blueshift of these steps consistent with a ponderomotive estimate. From this it claims to observe nonadiabatic quantum tunneling. The observations hold: the perturbative calibration, the steps, the strongly sub-perturbative field scaling and the size of the step offsets. The interpretation holds only in narrower form. The decisive reason is that each defining signature of tunneling is shown in a form that other mechanisms also produce:
- The "tunneling" field law is not distinguished from a free power law or from saturated sequential absorption through NiPS3's known d–d levels.
- The γK < 1 placement depends on which Keldysh definition is used.
- The ponderomotive origin of the shift is inferred from one field per resonance, not from a measured field dependence.

**In plain language.** When light whose photons are too weak to excite a material is made very intense, electrons can be freed either by absorbing several photons at once or by "tunneling" through the energy barrier. Theory says that between these limits the tunneling rate should still show bumps at photon energies where a whole number of photons would fit the gap. The authors see such bumps in a layered magnet, in a regime where the excitation grows much more slowly with intensity than multiphoton absorption would. That observation is solid. Whether it is tunneling specifically, rather than some other slow-growing process, is not yet pinned down.

## 2. What the paper establishes

- **Perturbative calibration.** At 0.97 and 0.71 eV, both proxies follow E⁴ and E⁶. There is a sharp step and a change of exponent across Δ/2, and an anisotropy consistent with 2/m symmetry (B-01 to B-04). Above-gap pumping gives E² (A-03). This is a clean multiphoton baseline against which the crossover is judged.
- **Steps at low photon energy.** Steps appear near Δ/3, Δ/5 and Δ/6 (C-01, C-02). Their total-energy offsets above NΔ grow with order and field: about 0.06, 0.2 and 0.3 eV (D-01). Offsets that grow in this way cannot be explained by a slightly misjudged gap. The ponderomotive arithmetic is correct and reproduces the step positions with the stated inputs (D-02, D-04).
- **Non-perturbative field scaling.** At 0.42 and 0.38 eV, n grows with effective exponents of about 2–2.6, against perturbative E¹⁰ and E¹². At 0.56 eV the exponent is about 5.6 against E⁸ (C-04, C-05, digitized fits). This alone shows the excitation is not in the perturbative multiphoton regime.
- **Polarization.** Polarization anisotropy is suppressed at 0.56 eV, and is below about 11–15% at 0.42 and 0.38 eV, with uncertainties and detection limits reported (C-08, C-09; Table I). This is a sound analysis.
- **Exclusion of alternatives.** Avalanche ionization is argued away by a clean energy balance (C-10). The magnetic transition and the 2.22 eV structure are excluded as controlling energies by measurement (C-11, D-07).
- **Theory.** Two independent theoretical treatments, a Hubbard simulation and a Keldysh toy model, show resonance persistence into the non-perturbative regime (E-03 to E-05, E-09).
- **Pulse characterization.** S2 is sound in its measurements (A-06, apart from the stated duration).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### 3.2.1 The tunneling field law is not distinguished from other sub-perturbative laws (C-04, C-05, A-05)

At 0.56 eV, a power law with a free exponent (5.6) fits the digitized Fig. 3c at least as well as the tunneling form; the best tunneling fit needs Eth ≈ 44 MV/cm. At 0.42 eV, the best tunneling fit tends to pure E², and the stated Eth,eff changes the exponential factor by only 1.8 across the range. E² is also the law of one-photon absorption, by in-gap states or by saturated sequential absorption.

NiPS3 has d–d levels near 1.1 and 1.7 eV ([22], read [C-002]). These coincide with 2 × 0.56, 3 × 0.38 and 4 × 0.42 eV, and the paper does not discuss them. The fitted Eth,eff (7.5–9 MV/cm) is also 5–6 times below the quasi-static threshold of the many-body theory the paper uses (about 50 MV/cm applied, from [C-008]).

The near-E² data at 0.42 and 0.38 eV come from the phonon proxy alone. That proxy is validated against n only in the perturbative regimes (A-05; Topic 1). The stated Eth,eff = 6.57 MV/cm for 0.56 eV does not reproduce Fig. 3c (C-06, Minor).

*Would resolve it:* field scans to Eth/E ≳ 3 with both proxies; tabulated data; and fits against a free power law and a sequential-absorption model with a selection criterion.

#### 3.2.2 Whether γK < 1 depends on the definition (C-03, F-05)

The paper uses the many-body form ħω/(eEξ), with ξ = 1.96a from a 1D Hubbard result [C-008], and obtains γK ≈ 0.78, 0.41 and 0.34 for Fig. 3a, d and g. Using the paper's own m* and Ep in the band form √(Δ/4Ep) [C-003] gives 2.9, 1.5 and 1.2. The ordering, and a decrease by a factor of about 2.4 across Fig. 3, survive either choice. The absolute placement below 1, and hence "robust down to at least γK ∼ 0.3", do not. The Hubbard simulation uses ξ = a, and the Fig. 2e γK axis does not follow from the stated formula (group B note).

*Would resolve it:* γK in both conventions, and a regime marker that does not depend on the definition.

#### 3.2.3 The ponderomotive origin of the blueshift is inferred, not measured (D-06, D-05)

Each resonance is measured at one field, and field and photon energy change together between datasets. The defining test of a ponderomotive shift is a step that moves with E² at fixed order, and that test is not made (P-58). The agreement in D-05 has no error budget. A 15% field error, plausible given the undeclared pulse durations (A-06: 75 and 125 fs measured, "∼100 fs" stated), changes Ep by about 30%. The choice of m* from a wide DFT range (D-03; ref_35) changes it by more.

*Would resolve it:* photon-energy scans across one resonance at three or more fields.

#### 3.2.4 The simulations do not reproduce the blueshift (E-08)

The abstract says the Hubbard simulations "qualitatively reproduce these features", where the features include the ponderomotive blueshift. The simulations show a redshift instead (E-06). The paper attributes this to gap suppression that it says is minor in NiPS3, without evidence (E-07). The cited source [36] does not discuss NiPS3 in the version read [C-005]. Only the separate Keldysh toy model gives a blueshift (E-09).

*Would resolve it:* restrict the statement to the features reproduced, or simulate with NiPS3 parameters including ponderomotive dressing.

#### 3.2.5 The headline interpretation holds in narrower form (F-01, F-02, F-03, F-10)

Given 3.2.1 to 3.2.3, the title, the abstract's "clear spectroscopic signature of adiabaticity breakdown", and "direct experimental evidence of nonadiabatic quantum tunneling" each hold in a narrower form. That form is: photon-order structure, offset upwards by a ponderomotive-size amount, coexists with strongly sub-perturbative field scaling. This coexistence is what Keldysh theory predicts for the nonadiabatic crossover [C-003], and the observation is valuable. Identifying the excitation as tunneling, and placing it at γK < 1, are not established. The CsPbBr3 study [13] had already reported a photon-energy-dependent threshold attributed to adiabaticity breakdown [C-006], which narrows the novelty claim (F-08, F-09).

*Would resolve it:* the measurements in 3.2.1 and 3.2.3 together.

## 4. Minor and cosmetic points

- C-06: Eth,eff = 6.57 MV/cm at 0.56 eV is inconsistent with Fig. 3c (best fit about 44 MV/cm). No uncertainties are given for any Eth,eff.
- C-07: the "frequency-dependent threshold aligns well with theory and literature" is not shown, and the literature values [C-006] are in a different convention.
- C-09: polarization isotropy at 0.42 and 0.38 eV coincides with three to four times higher noise.
- A-06: pulse duration "∼100 fs" against the 75 and 125 fs measured in S2.
- A-03: |ΔR/R|max is defined both "near time-zero" (Fig. 1) and "at 500 fs" (S3A).
- D-03: m* = 0.45 me is the light end of the DFT table, which describes masses of "9–10 me on average" [C-004]. The source record carries a 2022 correction whose content was not read.
- D-05: "quantitative agreement" without uncertainties.
- E-02: the square-lattice single-band Hubbard model is not a charge-transfer model of NiPS3.
- E-07: the weak-screening argument is unsupported.
- E-10: averaging biases fitted thresholds by about 25% even at γK,peak ≈ 0.35, by the paper's own toy model.
- F-04: "excellent agreement with Keldysh theory" is qualitative only.
- F-06: "completes the picture" is unsupported for one material over the measured range.
- F-07: no tunneling time is extracted, so the Keldysh-time statement is unsupported.
- F-08, F-09: the characterization of [12, 13] understates the prior work.
- Topic 5: the number of crystals is not stated, and each step rests on one scan.
- Topic 8: no data or code repository.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Read in full and supporting their use:
- Li et al. [12] [C-001]: Ca2RuO4 precedent and the ΔR ∝ n argument.
- Kim et al. [22] [C-002]: gap 1.8 eV and the 2.2 eV peak. It also reports the d–d levels the paper omits.
- Kruchinin et al. [7] [C-003]: Δ̃ = Δ + Ep. It also gives γK = √(Eg/4Up).
- Oka S[17] [C-008]: many-body γK, for a 1D model.
- Sahu et al. [26] [C-010] and Wright et al. [25] [C-009]: the 27 GHz LA phonon.

Supporting in part:
- Lane & Zhu [35] [C-004]: m* selected from a wide range.
- Andrei et al. [36] [C-005]: supports the method and the redshift. The arXiv version read has no NiPS3 screening argument.
- Zhang et al. [13] [C-006]: a different threshold convention. It already reports a frequency-dependent threshold.

Could not be read beyond the abstract or record:
- Rajeev et al. S[33] [C-007], abstract only: the 6 TW/cm² onset behind the "<1%" avalanche estimate is unverified.
- Keldysh [5] [C-011], record only.
- Thomsen et al. [C-013], record only.

Murakami et al. [C-012] (read in full) and Cao et al. [C-014] (abstract) were used as checklist benchmarks and relevant uncited work.

## 7. Methods

- **Topic 1, proxies.** Sound where calibrated; untested in the crossover regime.
- **Topic 2, field calibration.** Measured durations not used as stated; no uncertainties.
- **Topic 3, fitting.** No model-selection criterion and no Eth uncertainties. The polarization harmonic analysis is sound.
- **Topic 4, γK.** Placement depends on the convention.
- **Topic 5, samples.** Growth and cleaving standard; number of crystals not stated.
- **Topic 6, alternatives.** TN and avalanche handled; d–d sequential absorption not addressed.
- **Topic 7, simulations.** Qualitative match; no blueshift; different γK convention.
- **Topic 8, availability.** No repository.

## 8. What would settle the open questions

1. Photon-energy scans across one resonance (for example Δ̃/5) at three or more fields, showing the step moving as E² (D-05, D-06, F-01).
2. Field scans at 0.42 and 0.38 eV to larger fields, with both proxies, fitted against a free power law and a d–d-mediated sequential model with a selection criterion (C-04, C-05, A-05).
3. γK given in both conventions, with an explanation of the Fig. 2e axis (C-03, F-05).
4. A field error budget with the measured pulse durations, propagated to Ep (A-06, D-05).
5. Tabulated data, Eth,eff uncertainties and a corrected 0.56 eV value (C-06).
6. Simulations with NiPS3 parameters, or the abstract restricted to the features reproduced (E-08).
7. A sample table and one repeated frequency scan on a second crystal (Topic 5).

No Critical findings; items 1 and 2 are the smallest set that would resolve the Major findings on the headline.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: step near Δ/3 | established |
| C-02: steps near Δ/5 and Δ/6 | established |
| C-03: γK < 1 throughout Fig. 3 | established in part |
| C-04: 0.56 eV departs from E⁸, captured by tunneling form | established in part |
| C-05: 0.42, 0.38 eV follow tunneling form | established in part |
| D-01: resonances blue-shifted from Δ/N | established |
| D-06: shift arises from ponderomotive energy | established in part |
| E-04: simulated resonances persist into γK < 1 | established |
| E-08: simulations qualitatively reproduce these features | established in part |
| F-01: observation of nonadiabatic quantum tunneling (title) | established in part |
| F-02: clear spectroscopic signature of adiabaticity breakdown | established in part |
| F-03: direct experimental evidence of nonadiabatic tunneling | established in part |
| F-10: elucidate microscopic mechanisms; key ingredient | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal growth and characterization | 1 | Supported | – | Medium |
| A-02 | Gap of 1.8 eV | 1 | Supported | – | High |
| A-03 | ΔR/R ∝ n and E² scaling at 2 eV | 1 | Supported | – | High |
| A-04 | 27 GHz longitudinal acoustic phonon | 1 | Supported | – | High |
| A-05 | ΔR/R and Aphonon used interchangeably as relative probes of n | 2 | Partially Supported | Major | Medium |
| A-06 | Pump pulse duration "∼100 fs" | 1 | Partially Supported | Minor | High |
| A-07 | Internal field Eint = Ea/2 | 1 | Supported | – | Medium |
| B-01 | Two-photon scaling at 0.97 eV | 1 | Supported | – | High |
| B-02 | Three-photon scaling at 0.71 eV | 1 | Supported | – | High |
| B-03 | Step across Δ/2 and α from 3 to 2 | 1 | Supported | – | High |
| B-04 | Polarization anisotropy at 0.97 and 0.71 eV consistent with 2/m | 1 | Supported | – | High |
| C-01 | Step near Δ/3 | 2 | Supported | – | Medium |
| C-02 | Steps near Δ/5 and Δ/6 | 2 | Supported | – | Medium |
| C-03 | γK < 1 throughout the Fig. 3 range | 2 | Partially Supported | Major | High |
| C-04 | Field dependence at 0.56 eV departs from E⁸ and is captured by the tunneling form | 2 | Partially Supported | Major | Medium |
| C-05 | Field dependence at 0.42 and 0.38 eV follows the tunneling form, confirming non-perturbative origin | 2 | Partially Supported | Major | Medium |
| C-06 | Eth,eff = 6.57, 7.53, 9.02 MV/cm | 1 | Contradicted | Minor | Medium |
| C-07 | Frequency-dependent effective threshold "aligns well" with theory and literature | 2 | Unsupported | Minor | Medium |
| C-08 | Anisotropy suppressed at 0.56 eV | 1 | Supported | – | Medium |
| C-09 | Polarization insensitivity as evidence for tunneling | 2 | Partially Supported | Minor | Medium |
| C-10 | Avalanche contributes at most a minor part | 2 | Supported | – | Medium |
| C-11 | Signal persists above TN | 1 | Supported | – | Medium |
| D-01 | Resonances blue-shifted from Δ/N | 2 | Supported | – | Medium |
| D-02 | Δ̃ = Δ + Ep [7] | 1 | Supported | – | High |
| D-03 | m* ≈ 0.45 me from DFT [35] | 1 | Partially Supported | Minor | Medium |
| D-04 | Ep ≈ 54, 210, 312 meV | 1 | Supported | – | High |
| D-05 | Predicted resonances "in quantitative agreement" with observed thresholds | 2 | Partially Supported | Minor | Medium |
| D-06 | The shift arises from the ponderomotive energy | 2 | Partially Supported | Major | Medium |
| D-07 | Step energies scale with the dressed 1.8 eV onset, not the 2.22 eV peak | 1 | Supported | – | Medium |
| E-01 | Keldysh theory predicts photon-energy-dependent, multiphoton-like resonances near γK ∼ 1 [5] | 1 | Supported | – | Medium |
| E-02 | Single-band square-lattice Hubbard model captures the essential local interactions of NiPS3 | 2 | Partially Supported | Minor | Medium |
| E-03 | Simulated multiphoton peaks and power laws at γK > 1 | 1 | Supported | – | Medium |
| E-04 | Simulated resonances persist into γK < 1 and approach a near-plateau | 2 | Supported | – | Medium |
| E-05 | Simulated field dependences follow the tunneling law | 2 | Supported | – | Medium |
| E-06 | Simulated redshift from photocarrier-induced gap suppression | 1 | Supported | – | High |
| E-07 | Gap suppression is minor in NiPS3 because of weak dielectric screening | 2 | Unsupported | Minor | Medium |
| E-08 | Hubbard simulations "qualitatively reproduce these features" | 2 | Partially Supported | Major | High |
| E-09 | Keldysh toy calculation reproduces resonances, tunneling field dependence and blueshift | 1 | Supported | – | Medium |
| E-10 | Gaussian beam and pulse averaging negligible for γK,peak, ħω/Δ ≪ 1 | 1 | Partially Supported | Minor | High |
| F-01 | Observation of nonadiabatic quantum tunneling (title) | 3 | Partially Supported | Major | Medium |
| F-02 | Abstract: "a clear spectroscopic signature of adiabaticity breakdown" | 3 | Partially Supported | Major | Medium |
| F-03 | "direct experimental evidence of nonadiabatic quantum tunneling" | 3 | Partially Supported | Major | Medium |
| F-04 | "excellent agreement with Keldysh theory" | 2 | Partially Supported | Minor | High |
| F-05 | Robust down to at least γK ∼ 0.3 | 2 | Partially Supported | Major | High |
| F-06 | "completes the picture" | 2 | Unsupported | Minor | High |
| F-07 | Keldysh time as a physically relevant tunneling time | 2 | Unsupported | Minor | Medium |
| F-08 | Prior work identified tunneling-like or multiphoton-like scaling in separate regions | 1 | Partially Supported | Minor | High |
| F-09 | Crossover dynamics "remain almost uncharted" | 2 | Partially Supported | Minor | Medium |
| F-10 | Results elucidate mechanisms and identify a key ingredient | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Li, H. Ning, O. Mehio et al., Keldysh space control of charge dynamics in a strongly driven Mott insulator, Phys. Rev. Lett. 128, 187402 (2022) | full text | confirmed |
| C-002 | S. Y. Kim, T. Y. Kim, L. J. Sandilands et al., Charge-spin correlation in van der Waals antiferromagnet NiPS3, Phys. Rev. Lett. 120, 136402 (2018) | full text | confirmed |
| C-003 | S. Y. Kruchinin, F. Krausz, V. S. Yakovlev, Colloquium: Strong-field phenomena in periodic systems, Rev. Mod. Phys. 90, 021002 (2018) | full text | confirmed |
| C-004 | C. Lane, J.-X. Zhu, Thickness dependence of electronic structure and optical properties of a correlated van der Waals antiferromagnetic NiPS3 thin film, Phys. Rev. B 102, 075124 (2020) | full text | confirmed |
| C-005 | R. Andrei, M. Guo, M. G. Ali et al., Subgap pumping of antiferromagnetic Mott insulators: photoexcitation mechanisms and applications, Rep. Prog. Phys. 89, 068004 (2026) | full text | confirmed |
| C-006 | Z. Zhang, H. Ning, Z.-J. Liu et al., Keldysh tuning of photoluminescence in a lead halide perovskite crystal, Proc. Natl. Acad. Sci. USA 122, e2426253122 (2025) | full text | confirmed |
| C-007 | P. P. Rajeev, M. Gertsvolf, P. B. Corkum, D. M. Rayner, Field dependent avalanche ionization rates in dielectrics, Phys. Rev. Lett. 102, 083001 (2009) | abstract | unverified |
| C-008 | T. Oka, Nonlinear doublon production in a Mott insulator: Landau-Dykhne method applied to an integrable model, Phys. Rev. B 86, 075148 (2012) | full text | confirmed |
| C-009 | D. Wright, Z. Ebrahim Nataj, E. Guzman et al., Acoustic and optical phonons in quasi-two-dimensional MPS3 antiferromagnetic semiconductors, Appl. Phys. Lett. 124, 161903 (2024) | full text | confirmed |
| C-010 | S. Sahu, A. Chauhan, P. Ghosh et al., Ultrafast dynamics of spin-orbit entangled excitons and magnetic correlations in the van der Waals antiferromagnet NiPS3, Phys. Rev. B 114, 014413 (2026) | full text | confirmed |
| C-011 | L. V. Keldysh, Ionization in the field of a strong electromagnetic wave, Zh. Eksp. Teor. Fiz. 47, 1945 (1964) | metadata | unverified |
| C-012 | Y. Murakami, D. Golež, M. Eckstein, P. Werner, Photo-induced nonequilibrium states in Mott insulators, Rev. Mod. Phys. 97, 035001 (2025) | full text | confirmed |
| C-013 | C. Thomsen, H. T. Grahn, H. J. Maris, J. Tauc, Surface generation and detection of phonons by picosecond light pulses, Phys. Rev. B 34, 4129 (1986) | metadata | unverified |
| C-014 | Y. Cao et al., Spectral evidence for NiPS3 as a Mott-Hubbard insulator, arXiv:2407.01881 (2024) | abstract | confirmed |

## Appendix C: Limits of this review

- The whole method was run in one agent, without a sub-agent or a fresh context for Phase 7.
- Figure data were digitized from rendered figures, not tabulated values, so the fit numbers carry digitizing error. They are used to compare models, not as precise parameters.
- Published versions of [7], [12], [13], [22], [35] and [36] were not opened; their arXiv versions were read. The Lane & Zhu correction (2022) was not read.
- Rajeev et al. was reached at abstract level only. Keldysh (1964) and Thomsen et al. (1986) were reached at record level only.
- APS pages were refused by the network, and one author site was blocked.
- Kozák et al. (S[15]), Yan (S7) and other low-priority references were checked at most for their record.
- No data or code were available to rerun the analysis or simulations.
