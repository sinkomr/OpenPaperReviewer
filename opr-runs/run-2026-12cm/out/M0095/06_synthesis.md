# Review of "Optical Signatures of Charge-Density-Wave Depinning and Sliding in Quasi-One-Dimensional Nanowires"

| | |
|---|---|
| Paper | arXiv:2612.33483v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures Raman spectra of o-TaS3, (TaSe4)2I and NbSe3 wires under DC bias. The clearest result is in o-TaS3: in two devices the mode near 290 cm-1 moves up by about 1-2 cm-1 just above threshold and back down at higher bias, and Joule heating does not explain it. In NbSe3 the Si-normalised intensities rise sharply above threshold. The interpretation is weaker than the data. The Si-signal evidence for an optical contribution is in supplementary figures that are not available; the ratio to Si cannot separate a change of Raman susceptibility from optics or small sample motion; in (TaSe4)2I the intensity changes about as much well below threshold as near it; and the explanation of why the materials differ is untested. The most important gap is the lack of repeated, reversed bias sweeps with a position and focus control.

**In plain language.** The authors shine a laser on very thin wires while driving current through them, to see how the atoms' vibrations change when a frozen electron wave starts to slide. One material shows a small, believable shift in vibration frequency. The other two show changes in brightness, but the data do not yet show what causes them. Repeating the voltage sweeps and checking that the wire did not move under the laser would settle much of this.

## 2. What the paper establishes

- All three materials show current rising above the low-bias line (A-03), with thresholds measured under the Raman laser (A-04).
- In two o-TaS3 devices the ~290 cm-1 mode hardens then softens with bias (B-01), and the paper's Joule-heating estimate (about 0.12 K on recomputation) excludes self-heating as the cause (A-05, E-03). No earlier report of the hardening was found in a limited search (B-03).
- (TaSe4)2I peak positions are stable within about 0.5 cm-1 in the spectra shown (C-01), while its Si-normalised intensities vary by about 30 % (C-02).
- The NbSe3 peak positions show no systematic shift (D-01), bounded to about 0.5 cm-1 for the 218 cm-1 mode and about 1 cm-1 for the 144 cm-1 mode.
- In the NbSe3 device both Si-normalised intensities rise by factors of about 1.7-2.4 above threshold, where estimated heating is below 1 K (D-02).
- Normalising to the Si peak, and stating openly that the microscopic mechanism is not established, are sound practice.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The split into optical and material contributions is not yet demonstrated (E-01, E-02)

The optical contribution rests on the Si signal's bias dependence, shown only in Figs. S9 and S10, which were not supplied (E-01). The material contribution rests on I_CDW/I_Si not being constant (E-02). That rules out one common factor, but the wire and the substrate have different interference and collection factors, which the paper itself lists on p. 18; the Abstract states the material-specific change without this alternative. A 0.3-0.7 um wire under a 0.5-1 um spot also changes the ratio if it moves. Current above threshold is known to twist o-TaS3 whiskers that have one end free [C-007]; this was not shown for supported wires or for the other two materials. In (TaSe4)2I the ratios also change far below threshold: I273/ISi rises from 0.258 at zero bias to 0.338 at 0.47 Vth and falls to 0.249 near 1.25 Vth (E-08). Resolution: bias-dependent reflectivity with an interference model, line scans across the wire at each bias, repeated up and down sweeps, and the supplementary figures.

![Fig. 4c,d of the paper: Si-normalised intensities of (TaSe4)2I against bias](figures/fig4cd.png)

*What to look at: the values at zero bias are about as low as those just above the dashed threshold line, and the rise below threshold is nearly as large as the fall at it. From Fig. 4 of Nataj et al., arXiv:2612.33483v1; cropped to panels c and d and resized.*

#### I-2: The reason the materials differ is a hypothesis (E-07)

Material is confounded with temperature (100, 180, 100 K), laser wavelength (488, 633, 488 nm), contact geometry and device count (2, 1, 1). Nothing varies gap, carrier density or screening. p. 5 says "We attribute"; the Discussion more cautiously says "may" and the Conclusions "qualitatively consistent", but the confounds are not stated as a limit. Resolution: matched wavelength, contacts and T/TP with several devices per material.

## 4. Minor and cosmetic points

- D-01: no systematic NbSe3 shift is visible, as stated, but the 144 cm-1 centres scatter over about 1.1 cm-1, so the Abstract's "negligible" is bounded only to that level; Fig. S10a was not supplied.
- E-08: "the strongest intensity changes occur near the depinning regime" is clear for NbSe3; in (TaSe4)2I the rise well below threshold is nearly as large as the change near it, and no repeated or reversed sweep is shown.
- D-05: the Fig. 5b curves are Gaussian-shaped, not Lorentzian (traced 218 cm-1 curve: rms 1.2 px Gaussian against 8.1 px Lorentzian). State which function gave the Fig. 5 intensities.
- B-05: "maxima at V ≈ 1.5-2 Vth" (p. 15) should read about 1.5-2.6 Vth; device 2 is highest near 2.6 Vth, though its points from 2.1 Vth agree within error.
- B-04: only device 1 softens below its zero-bias value.
- C-03: the (TaSe4)2I low near threshold is no deeper than the zero-bias value.
- E-05: competing monotonic terms of opposite sign can give a maximum.
- E-04: Eq. (1) has free coefficients and nothing in it is measured; the paper says the mechanism is not established.
- A-07: constant incident power is not constant absorbed power.
- NbSe3 heating at the highest biases (about 1.5 V) is not estimated; the paper's own model gives roughly 16-46 K there (12-27 K with oxide spreading).
- A-02: the room-temperature NbSe3 spectrum is too noisy to support all nine fitted components.
- E-11: the (TaSe4)2I elastic comparison could not be checked; the abstract of ref. 55 [C-006] suggests a larger low-frequency anomaly than implied.
- F-03: threshold-specific signatures are clear in o-TaS3 and NbSe3 only.
- Cannot Evaluate for missing supplement: A-01, A-06, B-02, C-04, D-03, D-04.
- References [5] and [51] have garbled author strings; the range [35-38] includes a theory paper; error bars are undefined.

## 6. References

The 1985 o-TaS3 Raman study [C-001] (abstract) supports the softening comparison and reports no hardening. Ref. 29 [C-005] supports the paper's description. Ref. 38 [C-004] supports the two-orders-of-magnitude figure. Refs. 54 and 55 [C-008, C-006] could be read only as abstracts and do not settle the comparison in E-11. A work not cited, on torsional strain of free-ended o-TaS3 whiskers at depinning [C-007], bears on the control measurements. Ref. 40 [C-015] (abstract) reports an electro-optic response of TaS3 and blue bronze; ref. 36 [C-014] (abstract) is a model calculation. The paper's naming of the C2/m phase as o-TaS3 matches a related preprint [C-013].

## 7. Methods

- **Frequencies:** error bars undefined, no Si calibration trace; the two o-TaS3 devices differ by about 0.8 cm-1 at zero bias.
- **Protocol:** no sweep order, repeats or hysteresis check.
- **Heating:** sound for o-TaS3; not done for NbSe3 at high bias.
- **Intensity optics:** no focus, position or interference control.
- **Fits:** no raw biased spectra; line shape inconsistent in Fig. 5b.
- **Transport:** nonlinearity is clear; no threshold criterion or contact estimate.
- **Availability:** no supplement or data statement.

## 8. What would settle the open questions

1. Repeated up and down bias sweeps with return-to-zero points, on more than one device per material.
2. Line scans and focus check at each bias; Si intensity beside the wire.
3. Post Figs. S1-S12 and raw spectra with fits.
4. Bias-dependent reflectivity at 488 and 633 nm with an interference model.
5. Matched wavelength, contact geometry and reduced temperature across materials.

No Critical finding was made. Items 1-4 address I-1 and item 5 addresses I-2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: nonlinear I-V in all three | established |
| B-01: o-TaS3 hardening then softening | established |
| C-01: (TaSe4)2I frequencies unchanged | established |
| C-02: (TaSe4)2I intensity depends on bias | established |
| D-01: NbSe3 frequencies unchanged | established |
| D-02: NbSe3 ratios rise after depinning | established |
| E-01: optical coupling contributes | not established |
| E-02: material-specific susceptibility change | established in part |
| E-07: contrast explained by screening and gap | established in part |

"Established" for the single-device results (C-02, D-01, D-02) means established for that device. E-01 is "not established" because its evidence was not supplied (verdict Cannot Evaluate).

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | PXRD/EDS confirm samples | 1 | Cannot Evaluate | Minor | High |
| A-02 | Raman modes confirm crystallinity | 1 | Partially Supported | Minor | Medium |
| A-03 | Nonlinear I-V in all three | 1 | Supported |  | High |
| A-04 | Vth measured under laser | 1 | Supported |  | Medium |
| A-05 | Joule heating negligible (o-TaS3) | 1 | Supported |  | High |
| A-06 | Laser heating about 6 K | 1 | Cannot Evaluate | Minor | High |
| A-07 | Laser heating is bias-independent | 2 | Partially Supported | Minor | Medium |
| B-01 | o-TaS3 hardening then softening | 2 | Supported |  | Medium |
| B-02 | o-TaS3 intensity/FWHM no trend | 1 | Cannot Evaluate | Minor | High |
| B-03 | Hardening not reported before | 2 | Supported |  | Low |
| B-04 | Softening consistent with ref. 28 | 1 | Partially Supported | Minor | High |
| B-05 | Maxima at 1.5-2 Vth | 1 | Partially Supported | Minor | High |
| C-01 | (TaSe4)2I frequencies unchanged | 1 | Supported |  | Medium |
| C-02 | (TaSe4)2I intensity bias-dependent | 2 | Supported |  | Medium |
| C-03 | (TaSe4)2I minimum near Vth | 2 | Partially Supported | Minor | Medium |
| C-04 | (TaSe4)2I absolute and Si fall | 1 | Cannot Evaluate | Minor | High |
| D-01 | NbSe3 frequencies unchanged | 1 | Supported |  | Medium |
| D-02 | NbSe3 ratios rise after depinning | 2 | Supported |  | Medium |
| D-03 | NbSe3 absolute and Si fall | 1 | Cannot Evaluate | Minor | High |
| D-04 | No linewidth trend | 1 | Cannot Evaluate | Minor | High |
| D-05 | Curves are Lorentzian fits | 1 | Contradicted | Minor | High |
| E-01 | Optical factor changes | 2 | Cannot Evaluate | Major | High |
| E-02 | Intrinsic susceptibility changes | 2 | Partially Supported | Major | Medium |
| E-03 | Driven CDW changes restoring forces | 2 | Supported |  | Medium |
| E-04 | Phase distortions explain maximum | 2 | Partially Supported | Minor | Medium |
| E-05 | Contact terms cannot give maximum | 1 | Unsupported | Minor | High |
| E-06 | Phonon follows adiabatically | 1 | Supported |  | High |
| E-07 | Contrast due to gap, carriers, screening | 2 | Partially Supported | Major | Medium |
| E-08 | Strongest changes near depinning | 2 | Partially Supported | Minor | Medium |
| E-09 | o-TaS3 elastic anomaly | 1 | Supported |  | Medium |
| E-10 | NbSe3 anomaly 100x smaller | 1 | Supported |  | Medium |
| E-11 | (TaSe4)2I anomaly like NbSe3 | 1 | Cannot Evaluate | Minor | Low |
| F-01 | No prior systematic study | 2 | Supported |  | Low |
| F-02 | Ref. 29 interpretation | 1 | Supported |  | High |
| F-03 | Raman is a sensitive probe | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. K. Sood, G. Gruner, Electric field dependence of the Raman phonon in the charge-density-wave state of TaS3, Phys. Rev. B 32, 2711 (1985) | abstract | confirmed |
| C-002 | J. C. Tsang, C. Hermann, M. W. Shafer, Raman Spectroscopy of the Charge-Density-Wave State in TaS3, Phys. Rev. Lett. 40, 1528 (1978) | abstract | corrected |
| C-003 | S. Sugai, Effect of the charge-density-wave gap on the Raman spectra in orthorhombic TaS3, Phys. Rev. B 29, 953 (1984) | abstract | corrected |
| C-004 | X. D. Xiang, J. W. Brill, Effects of charge-density-wave depinning on the elastic properties of NbSe3, Phys. Rev. B 39, 1290 (1989) | abstract | confirmed |
| C-005 | J. Li et al., The Influence of Dimensionality on the Charge-Density-Wave Transition and its Application on Mid-Infrared Photodetection, Adv. Opt. Mater. 11, 2300720 (2023) | full_text | confirmed |
| C-006 | R. Britel, M. Saint-Paul, P. Monceau, F. Levy, Softening of the shear modulus C44 in (TaSe4)2I due to sliding charge density waves, J. Phys. IV 3, C2-75 (1993) | abstract | confirmed |
| C-007 | V. Ya. Pokrovskii, S. G. Zybtsev, I. G. Gorlova, Torsional strain of TaS3 whiskers on the charge-density wave depinning, Phys. Rev. Lett. 98, 206404 (2007) | full_text | confirmed |
| C-008 | A. Suzuki, H. Mizubayashi, S. Okuda, Effects of CDW Motion on the Electric and Elastic Properties of (TaSe4)2I, J. Phys. Soc. Jpn. 57, 4322 (1988) | abstract | confirmed |
| C-009 | R. C. Rai, J. W. Brill, Dynamics of the electroreflective response of TaS3, Phys. Rev. B 70, 235126 (2004) | full_text | confirmed |
| C-010 | J. W. Brill, W. Roark, G. Minton, Effects of charge-density-wave depinning on the elastic properties of orthorhombic TaS3, Phys. Rev. B 33, 6831 (1986) | abstract | confirmed |
| C-011 | J. W. Brill, W. Roark, Electric Field Dependence of Elastic Properties of TaS3, Phys. Rev. Lett. 53, 846 (1984) | abstract | confirmed |
| C-012 | X. D. Xiang, J. W. Brill, Shear modulus of TaS3, Phys. Rev. B 36, 2969 (1987) | abstract | confirmed |
| C-013 | M. Taheri et al., Giant gate response of the charge in an electron-lattice condensate, Nat. Electron. 9, 738 (2026) | full_text | confirmed |
| C-014 | L. Sneddon, Electromechanical Properties of Charge-Density-Wave Conductors, Phys. Rev. Lett. 56, 1194 (1986) | abstract | confirmed |
| C-015 | J. W. Brill et al., Dynamics of the electro-optic response of charge-density-wave conductors, J. Phys. IV 131, 135 (2005) | abstract | corrected |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S12 were not available.
- Refs. C-001 to C-004, C-006, C-008, C-010 to C-012, C-014 and C-015 were read as abstracts only. A HAL copy of ref. 55 was refused by the session's network policy.
- Sources read as arXiv versions: C-005, C-007, C-009, C-013.
- Novelty statements (B-03, F-01) rest on a short web search.
- Values read from plots carry about +/-0.1 cm-1 (Fig. 3) and +/-0.2 cm-1 (Fig. 5b) reading error.
- The paper's remaining background references were not checked.
