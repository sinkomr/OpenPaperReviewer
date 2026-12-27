# Review of "Spectroscopic signatures of mode-selective electron-phonon coupling in transient reflectivity change on charge-density-wave TiSe2"

| | |
|---|---|
| Paper | arXiv:2609.10348v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures spectrally resolved transient reflectivity of TiSe2 between 1.40 and 1.58 eV at a cryostat temperature of 4.8 K. It reports a sign change of the slowly varying signal near 1.52 eV, attributes it to a redshift of the M-point transition, and argues from different probe-energy profiles of the coherent modes that the phonons couple selectively. The sign change and the coherent modes are clearly observed. The coupling argument is not established: the paper's own supplementary traces show that, at a fixed probe wavelength, the A1g oscillation amplitude changes by up to about five times when the laser spectrum is changed, so the profiles in Fig. 5 cannot yet be read as properties of the material. In addition, the panel presented as an independent ZFP1 profile matches the amplitude-mode panel point for point, and the statement that the A1g minimum coincides with a reduced carrier response is contradicted by Fig. 4(a).

**In plain language.** The researchers hit a crystal with very short laser flashes and watched how its reflectivity rang afterwards at different colours. The ringing clearly happens. They conclude that different vibrations talk to different electronic states, but their own extra measurements suggest that the colour pattern depends partly on which laser colours were used. That has to be ruled out first.

## 2. What the paper establishes

- A slowly decaying ΔR/R that is positive below and negative above about 1.51 eV (B-04), reproduced at 1–5 ps with other pulse spectra (Fig. S4c). Lifetimes of order 0.6 and 6 ps fit the integrated data (B-03).
- A long-lived coherent response with a short-lived mode near 3.46 THz that softens on warming and a long-lived one at 3.40 THz, separated cleanly by time window and temperature (D-02; D-01 for the assignment), together with an A1g mode near 6.15 THz.
- With the main laser pulse, the A1g and amplitude-mode intensities have visibly different probe-energy profiles (E-02; E-03 in its narrow form).
- The equilibrium optics and transition assignment rest on adequate support (A-03, A-04, A-05); the fluence used does not destroy the CDW (A-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Mode-selective coupling is not separated from the probe pulse spectrum (E-09, E-03, E-06)

The title claim rests only on the contrast of FFT-intensity profiles measured with one 50 nm pulse spectrum. From the vector traces of Fig. S4(b), the reviewer fitted the A1g amplitude at 800–845 nm probe for pulses centred at five wavelengths. With the 800 nm pulse it rises from 0.09 to 0.47 × 10^-4 between 800 and 834 nm; with the 835 nm pulse it falls from 0.40 to 0.19 × 10^-4. A second analysis in verification (matrix pencil, free frequencies and damping) reproduces both trends (0.10 to 0.45 and 0.31 to 0.17). A property of the sample's optical transitions would not reverse with the laser spectrum. Filtering a phonon-modulated probe is a known route to such dependence [C-012, derived for a transparent medium]. Each tuned pulse also changes the pump, so the mechanism is a hypothesis; the dependence on the pulse is in the paper's data. The further inference that the CDW modes are weakly coupled to the M-point transition (E-06) has a second gap: a mode that modulates the width or strength of that resonance, not its energy, would peak near resonance. Resolution: repeat Fig. 5 with a second pulse spectrum or a white-light probe and report phase. Confidence: Medium.

### 3.2 Major

#### I-2: The ZFP1 profile is not shown independently (E-01, E-08)

The 20 points of Fig. 5(c), described as from the FFT after 10 ps, equal those of Fig. 5(b) (all-time amplitude mode) to within 0.6% of the peak, although the late signal is much weaker and has a 40% background. ZFP2 (Fig. 5d) is mostly background (0.72 of 0.99 at the peak). The statement that all CDW-derived modes share one profile, and the coupling drawn from it, therefore rest mainly on the amplitude mode. Resolution: the numerical spectra and windows.

#### I-3: The A1g interpretation rests on a coincidence the data do not show (E-04, E-05)

At 1.477 eV the fast carrier amplitude is at 85% of its maximum (Fig. 4a), not reduced; it vanishes near 1.51 eV. A1g sits at its noise floor from 1.45 to 1.50 eV. No coherent phase is shown, which a derivative line shape would fix. Resolution: overlay signed A1g amplitude, with phase, on the carrier spectrum.

#### I-4: The redshift is asserted qualitatively (C-01)

Figure 4(d)'s two curves cross at 1.63 eV, which would make ΔR positive over the whole probe window. The 10 K reflectance model peaks at 1.575 eV, so a small rigid redshift of it predicts no sign change near 1.51 eV (only above about 1.57 eV, at the edge of the window); the 297 K ellipsometry peaks near 1.51 eV, where the change is seen. A shift-like response remains possible if the 4.8 K maximum of this crystal is near 1.51 eV; broadening, strength change or a Drude contribution are not tested. Resolution: measure R(E) at low temperature and fit ΔR/R(E).

## 4. Minor and cosmetic points

- A-02: 4.8 K is the cryostat value; heating at 80 MHz is not estimated (Fig. 2 caption says 4.7 K).
- B-02: 825 − 800 nm is 25 nm (47 meV), not 35 nm (65 meV).
- B-05: A2 peaks at 1.42 eV, not about 1.45 eV; zero crossings differ by about 0.02 eV.
- B-06: τ1 falls from about 1.0 to 0.36 ps across 1.40–1.49 eV; it is not "almost independent".
- B-07: the 800 nm comparison with ref. 18 could not be checked.
- C-04: the WTe2 source used argues against the Auger option.
- D-01, D-03: ZFP2 is weak, has no temperature data, and its Raman sources were not opened.
- E-07: coupling to CDW-phase transitions is a proposal without data.
- E-10: the control implication is too general to test.
- F-01: the 3.46 THz amplitude at 140 K is still half its 4.8 K value (Fig. S3a).
- F-02: absolute frequencies differ from the plotted Raman values by 0.07–0.15 THz.
- F-03: cross-phase modulation does not explain pulse-dependent differences lasting to 500 fs.
- Figure 5 caption says "ZFP1 in (d)" for panel (c) and describes a background that panel (b) lacks; "FTT" appears in the Fig. 2(c) legend.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs. 10, 21, 28 and 32 support their use. Refs. 23, 26, 27, 33, 34 and 37 support it in part: ref. 34 concerns Ti M-edge core-level shifts, not the 1.5 eV transition [C-007]; ref. 26's arXiv version does not list Lorentz parameters [C-004]; ref. 37 disfavours Auger recombination [C-008]. Refs. 18, 29 and 30 were not opened beyond their records [C-002, C-013, C-014], so the 800 nm comparison and the Raman values rest unverified. Refs. 22, 24 and 25, mentioned under D-03 and A-05, were also not opened [C-015, C-016, C-017]. The paper does not cite work on how spectrally resolved coherent-phonon signals depend on the probe spectrum, for example Nakamura et al. [C-012].

## 7. Methods

Sound: fits that follow the data; separation of the two 3.4 THz modes by time window and temperature; an internal test with tuned pulses. Gaps: no control of the pulse-spectrum dependence of the mode profiles (Topic 1); FFT windows, backgrounds, phases and uncertainties not given (Topic 2); no fit of ΔR/R(E) and no low-temperature reflectance of this crystal (Topic 3); laser heating not estimated, and SM and main-text oscillation amplitudes differ about threefold (Topic 4); one crystal, no stated repeats (Topic 5).

## 8. What would settle the open questions

1. Mode amplitude and phase spectra measured with a second pulse spectrum or a broadband probe (smallest set for I-1).
2. The numerical spectra behind Fig. 5(b) and (c) (I-2).
3. R(E) of the crystal near 4.8 K and a fit of ΔR/R(E) and of the signed coherent amplitudes (I-3, I-4).
4. Repeats and error bars on Fig. 5; a fluence or repetition-rate series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: sign reversal near 1.52 eV | established |
| C-01: sign reversal explained by a redshift of the M-point transition | established in part |
| E-03: distinct spectral dependences of optical phonon and CDW modes | established in part |
| E-09: mode-selective coupling | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pump fluence below melting | 1 | Supported | none | Medium |
| A-02 | Temperature of 4.8 K | 1 | Partially Supported | Minor | Medium |
| A-03 | Reflectance agreement | 1 | Supported | none | High |
| A-04 | Broad reflectance maximum | 1 | Supported | none | High |
| A-05 | M-point transition assignment | 1 | Supported | none | Medium |
| B-01 | Integrated signal shape | 1 | Supported | none | High |
| B-02 | Wavelength offset from 800 nm | 1 | Contradicted | Minor | High |
| B-07 | Earlier 800 nm report | 1 | Cannot Evaluate | Minor | Low |
| B-03 | Integrated lifetimes | 2 | Supported | none | High |
| B-04 | Sign reversal near 1.52 eV | 1 | Supported | none | High |
| B-05 | Common spectral shape | 2 | Partially Supported | Minor | High |
| B-06 | Lifetimes independent of wavelength | 2 | Contradicted | Minor | High |
| C-01 | Redshift of the M-point transition | 2 | Partially Supported | Major | Medium |
| C-02 | Carrier-induced redshift | 1 | Supported | none | Medium |
| C-03 | Derivative line shape | 1 | Supported | none | High |
| C-04 | Two relaxation channels | 2 | Partially Supported | Minor | Medium |
| C-05 | Offset from lattice heating | 2 | Supported | none | Medium |
| D-01 | Mode assignment | 2 | Partially Supported | Minor | Medium |
| D-02 | Isolating ZFP1 after 10 ps | 2 | Supported | none | High |
| D-03 | Four modes resolved | 2 | Partially Supported | Minor | Medium |
| E-01 | CDW modes peak at 1.48 eV | 2 | Partially Supported | Major | High |
| E-02 | A1g profile | 2 | Supported | none | Medium |
| E-03 | Distinct spectral dependences | 2 | Partially Supported | Major | Medium |
| E-04 | A1g minimum matches carrier minimum | 2 | Contradicted | Major | Medium |
| E-05 | A1g, carriers and heating share a mechanism | 2 | Unsupported | Major | Medium |
| E-06 | CDW modes weakly coupled to M point | 2 | Unsupported | Major | Medium |
| E-07 | Coupling to CDW-phase transitions | 2 | Unsupported | Minor | High |
| E-08 | Zone-folded modes like the AM | 2 | Unsupported | Major | Medium |
| E-09 | Mode-selective coupling | 2 | Unsupported | Critical | Medium |
| E-10 | Relevance to ultrafast control | 2 | Unsupported | Minor | High |
| F-01 | Amplitudes near Tc | 1 | Partially Supported | Minor | Medium |
| F-02 | Frequencies against Raman | 1 | Partially Supported | Minor | Medium |
| F-03 | XPM explains peak-time differences | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Monney, Puppin, Nicholson et al., Revealing the role of electrons and phonons in the ultrafast recovery of charge density wave correlations in 1T-TiSe2, Phys. Rev. B 94, 165165 (2016) | full_text | confirmed |
| C-002 | Möhr-Vorobeva, Johnson, Beaud et al., Nonthermal melting of a charge density wave in TiSe2, Phys. Rev. Lett. 107, 036403 (2011) | metadata | unverified |
| C-003 | Sayers, Dal Conte, Wolverson et al., Spectrally resolving the phase and amplitude of coherent phonons in the charge density wave state of 1T-TaSe2, Adv. Opt. Mater. 10, 2200362 (2022) | full_text | confirmed |
| C-004 | Li, Hu, Qian et al., Semimetal-to-semimetal charge density wave transition in 1T-TiSe2, Phys. Rev. Lett. 99, 027404 (2007) | full_text | confirmed |
| C-005 | Tyulnev, Zhang, Vamos et al., High harmonic spectroscopy reveals anisotropy of the charge-density-wave phase transition in TiSe2, Commun. Mater. 6 (2025) | full_text | confirmed |
| C-006 | Novko, Excitons and optical response in the excitonic insulator candidate TiSe2, Phys. Rev. B 112, L241114 (2025) | full_text | confirmed |
| C-007 | Heinrich, Chang, Zayko et al., Electronic and structural fingerprints of charge-density-wave excitations in extreme ultraviolet transient absorption spectroscopy, Phys. Rev. X 13, 021033 (2023) | full_text | confirmed |
| C-008 | Dai, Bowlan, Li et al., Ultrafast carrier dynamics in the large-magnetoresistance material WTe2, Phys. Rev. B 92, 161104 (2015) | full_text | confirmed |
| C-009 | Kirby, Ferrenti, Weinberg et al., Transient Drude response dominates near-infrared pump-probe reflectivity in nodal-line semimetals ZrSiS and ZrSiSe, J. Phys. Chem. Lett. 11, 6105 (2020) | full_text | confirmed |
| C-010 | Snow, Karpus, Cooper, Kidd, Chiang, Quantum melting of the charge-density-wave state in 1T-TiSe2, Phys. Rev. Lett. 91, 136402 (2003) | full_text | confirmed |
| C-011 | Hedayat, Sayers, Bugini et al., Excitonic and lattice contributions to the charge density wave in 1T-TiSe2 revealed by a phonon bottleneck, Phys. Rev. Research 1, 023029 (2019) | full_text | confirmed |
| C-012 | Nakamura, Ohya, Takahashi et al., Spectrally resolved detection in transient-reflectivity measurements of coherent optical phonons in diamond, arXiv:1603.06023 (2016) | full_text | confirmed |
| C-013 | Holy, Woo, Klein, Brown, Raman and infrared studies of superlattice formation in TiSe2, Phys. Rev. B 16, 3628 (1977) | metadata | unverified |
| C-014 | Sugai, Murase, Uchida, Tanaka, Raman studies of lattice dynamics in 1T-TiSe2, Solid State Commun. 35, 433 (1980) | metadata | unverified |
| C-015 | Hedayat, Sayers, Ceraso et al., Investigation of the non-equilibrium state of strongly correlated materials by complementary ultrafast spectroscopy techniques, New J. Phys. 23, 033025 (2021) | metadata | unverified |
| C-016 | Bayliss, Liang, Reflectivity, joint density of states and band structure of group IVb transition-metal dichalcogenides, J. Phys. C 18, 3327 (1985) | metadata | unverified |
| C-017 | Buslaps, Johnson, Jungk, Spectroscopic ellipsometry on 1T-TiSe2, Thin Solid Films 234, 549 (1993) | metadata | unverified |

## Appendix C: Limits of this review

- Refs. 18, 22, 24, 25, 29 and 30 were not opened; most other references were read as arXiv versions, in the passages located by search. Background references were not read, and most were not record-checked.
- No raw data: numbers attributed to figures were read from the vector paths in the PDF. The Fig. S4 reanalysis is the reviewer's own fit, without uncertainties from repeated runs.
- The one paper version reviewed is arXiv v1; the supplement in the same file was read.
