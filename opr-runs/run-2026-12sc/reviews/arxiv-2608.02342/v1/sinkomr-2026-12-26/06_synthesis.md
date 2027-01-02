# Review of "Pressure-induced concurrent amorphization and superconductivity in topological material NbNiTe5"

| | |
|---|---|
| Paper | arXiv:2608.02342v1 |
| Notices on the paper | none found on arXiv; a journal version (doi:10.1007/s11433-026-3019-8) exists and could not be opened |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that compressing NbNiTe5 produces a low-pressure resistance anomaly and structural transition, then amorphization and superconductivity setting in together near 10 GPa, with Tc rising to 1.4 K at 45.7 GPa. Superconductivity at high pressure is well shown: resistance reaches zero from 25 GPa and the transition moves down in magnetic field. Diffraction shows that Bragg peaks are gone by about 20 GPa. The central word "concurrent" is not established: there are no sub-kelvin data between 3.1 and 9.5 GPa, the start of amorphization is not measured, and the two were measured under different or unstated pressure media. The stated contrast with earlier compounds is contradicted by three of the four works cited for it, which report the same concurrence. The second-order transition, the abrupt bulk-modulus jump and the disorder and soft-phonon interpretation are each weaker than written.

**In plain language.** When squeezed very hard, this crystal loses its orderly atomic structure and, at very low temperature, conducts with no resistance. Both things are seen. The data do not show that they start at the same pressure, or that the disorder is what controls the superconductivity. Some earlier studies that the paper contrasts itself with in fact reported the same kind of coincidence.

## 2. What the paper establishes

- NbNiTe5 is superconducting under pressure, with zero resistance at 25.2, 34.8 and 45.7 GPa and field suppression at 31.0 and 45.7 GPa (C-03, G-06). Onset temperatures rise from about 0.6 to 1.4 K (C-05), and the transitions sharpen with pressure (C-06).
- A resistance drop is visible already at 9.5 GPa (C-01).
- The normal state is metallic (B-01), and in the run shown the resistance rises and then falls between 0.7 and 5.1 GPa (B-02).
- The powder pattern is a single broad hump above 20 GPa, up to 48 GPa (D-10).
- The layer-stacking axis b is by far the most compressible (D-03). A single equation of state of second order fits poorly (D-05).
- New fitted Raman positions appear above 10 GPa (D-11).
- The cited background on bismuth, In2Te5 and the nodal lines holds (A-02, G-01, G-02).

The field-dependent transport at two pressures is a sound test of superconductivity, and the use of three structural and electronic probes is a good design.

## 3. Main problems

### 3.1 Critical

None. Each headline claim that falls short survives in a narrower form.

### 3.2 Major

#### I-1: The two onsets are not located, so concurrency is not shown (C-02, D-09, F-01)

Fig. 2d has no low-temperature curve between 3.1 GPa (flat) and 9.5 GPa (partial drop), and zero resistance first appears at 25.2 GPa. Superconducting signatures therefore begin somewhere above 3.1 GPa. In Fig. 3a weak Bragg peaks shrink gradually, with no visible break at 10 GPa, and persist to about 18 to 20 GPa, sharp Raman modes are fitted to 22.4 GPa (Fig. 3f), and no quantity marks a start of amorphization at 10 GPa. Transport, XRD and Raman were run with different or unstated media; Daphne 7373, used for Raman, is solid above 2.2 GPa [C-014]. What holds: loss of long-range order and the growth of superconductivity occur over overlapping ranges, and both are present above 20 GPa. Resolution: resistance and XRD onsets under one medium in small steps from 3 to 20 GPa.

#### I-2: Pressure and disorder are not separated (F-02)

No measure of disorder is defined, and XRD shows one broad hump from 20 GPa on while the 90% Tc roughly doubles between 19.3 and 45.7 GPa (Fig. 4). Pressure changes volume, phonons and electronic structure at the same time. Two-step transitions at 34.8 and 45.7 GPa also point to inhomogeneity. The data show a shared trend with pressure. Resolution: Tc on decompression, if the amorphous state is retained.

#### I-3: The low-frequency Raman change is not quantified, precedes amorphization and does not give the density of states (D-12, F-03)

Figs 3d and 3e show by eye that modes below 150 cm-1 become stronger relative to higher ones, which is the part that holds. It sets in by about 6 GPa, before the pressure at which the paper places amorphization. The fitted panel cited for pressures over 10 GPa ends at 9.9 GPa, no integrated or normalised intensity is given, the window starts at 100 cm-1, and the spectra lose intensity toward 31 GPa. Relative heights of fitted modes in a partly crystalline sample are not a vibrational density of states; the theory cited for that reading [C-010] concerns glasses and includes frequency-dependent coupling factors. Resolution: reduced, normalised spectra and integrated low-frequency weight at 3 to 31 GPa.

#### I-4: The transition near 4.5 GPa is weaker than described (D-02, D-04, D-07, D-08)

In Fig. 3b the drop of b between 4.5 and 6.1 GPa is 0.20 A, against 0.16 A expected from the slope below; the step in a is 0.012 A with no uncertainty. Refitting Fig. 3c reproduces B0 = 59 +/- 3 and 117 +/- 3 GPa, but a single third-order fit is as good (rms 0.11 GPa, B0' = 33, unusually large), so a jump is not distinguished from rapid smooth stiffening. Nothing shown fixes the order of a transition or the retained space group. The normal-state resistance series (Fig. 2c) has no point between 1.7 and 5.1 GPa, so it ties no resistance feature to 3 to 4.5 GPa; the 3.1 GPa curve of Fig. 2d, below 2 K only, is not comparable in absolute value. What holds: the sample stiffens strongly, and its Raman spectrum changes clearly between 3.0 and 4.2 GPa. Resolution: dense XRD and resistance points from 0.5 to 7 GPa under a stated medium, with fits shown.

#### I-5: The stated contrast with earlier compounds is contradicted by the cited works (G-04, G-05)

Page 3 says that in Pd3P2S8 and other examples superconductivity appears near 10 GPa before amorphization above 20 GPa. The Pd3P2S8 study reports XRD amorphization at 21 GPa but concludes that superconductivity accompanies the beginning of amorphization near 11 GPa [C-002]. PdTeI [C-001] and PdPSe [C-003] report the two together, near 15 and 25 GPa. The fourth, MoP4, could not be settled from its abstract [C-004]. So the contrast does not set NbNiTe5 apart. A few precedents do not by themselves refute "a rare case" (G-05); that sentence falls short mainly because concurrence is not established here (I-1). Resolution: rewrite the comparison with each source's own onsets.

## 4. Minor and cosmetic points

- A-01: one HRTEM projection does not determine the structure.
- B-03: at 10 K the resistance steps up and then plateaus; the fall is about 0.1 mOhm.
- C-04: Hc2(0) depends on the extrapolation (about 0.65 to 0.78 T at 45.7 GPa); the plotted fit meets the axis near 0.775 T, against 0.76 T in the text.
- D-01: no Le Bail fits or residuals are shown.
- D-06: the peaks named as new near 125 and 170 cm-1 do not match Fig. 3f, where the positions first appearing at 4.2 GPa differ.
- D-13: the assignment of new modes to local distortion is untested.
- E-02: a 2.6% change in calculated DOS does not account for a 43% change in room-temperature resistance.
- F-04: the cited theory allows Tc to fall as well as rise.
- G-03: the cited studies of Ta2Se8I and (NbSe4)2I report disorder of the iodine sublattice, not of Se [C-005, C-006].
- G-07: no evidence is offered for the Ta analogues.
- B-04, D-14, E-01: evidence is only in supplementary figures that were not available.
- Cosmetic: Fig. 2c legend shows resistivity symbols on a resistance axis, and its caption describes a grey line that is not visible; Fig. 4 has a line near 3.5 GPa while the text uses 4.5 GPa; "onset", 90% and 50% temperatures are not kept distinct.

## 6. References

[27], [12] and [9]-[11] support their use (abstracts or preprint). [39], [38] and [40]-[42] support in part. [25] and [26] do not support the statement about Se. [24], [28] and [29] contradict the contrast drawn on page 3. [30] could not be settled. [40]-[42] were read as abstracts. [42] carries a 2022 publisher correction whose content was not read.

## 7. Methods

Superconductivity at high pressure is tested soundly with zero resistance and field. The equation-of-state arithmetic reproduces. The gaps are different or unstated pressure media, no low-temperature points where the onset is claimed, no shown diffraction fits or uncertainties, Raman intensity arguments without a normalised measure, no control that separates disorder from pressure, and no data statement or supplement in the arXiv version.

## 8. What would settle the open questions

1. Sub-kelvin resistance with field, and XRD with quantified peak width and intensity, under one pressure medium in steps of 2 GPa or less from 3 to 20 GPa. This settles I-1.
2. Tc and XRD on decompression of the amorphized sample (I-2).
3. Normalised Raman spectra from 3 to 31 GPa with integrated low-frequency weight (I-3).
4. Dense XRD and resistance points from 0.5 to 7 GPa, with fits and uncertainties (I-4).
5. The supplementary figures and source data.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: non-monotonic resistance 0.7 to 5.1 GPa | established |
| C-02: superconductivity appears above 10 GPa | established in part |
| C-03: the drop near 1.4 K is superconducting | established |
| C-05: Tc from 0.6 to 1.4 K | established |
| D-04: bulk modulus jumps at 4.5 GPa | established in part |
| D-07: Cmcm kept through a transition | established in part |
| D-08: resistance trend accords with the transition | established in part |
| D-09: amorphization starts near 10 GPa | established in part |
| F-01: amorphization and superconductivity concurrent | established in part |
| F-02: superconductivity modulated by disorder | established in part |
| G-05: a rare case of concurrence | established in part |
| G-06: a new chalcogenide superconductor | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | HRTEM confirmation of structure | 1 | Partially Supported | Minor | Medium |
| A-02 | Dirac nodal lines at ambient pressure | 1 | Supported |  | Medium |
| B-01 | Metallic behaviour | 1 | Supported |  | High |
| B-02 | Non-monotonic normal-state resistance, 0.7 to 5.1 GPa | 1 | Supported |  | Medium |
| B-03 | Similar tendency at 10 K | 1 | Partially Supported | Minor | Medium |
| B-04 | Reproduction in Run 3 | 1 | Cannot Evaluate | Minor | High |
| C-01 | Low-temperature resistance drop at 9.5 GPa | 1 | Supported |  | High |
| C-02 | Superconductivity appears above 10 GPa | 2 | Partially Supported | Major | High |
| C-03 | The drop near 1.4 K is superconducting | 1 | Supported |  | High |
| C-04 | Upper critical fields | 1 | Partially Supported | Minor | Medium |
| C-05 | Tc from 0.6 K at 9.5 GPa to 1.4 K at 45.7 GPa | 1 | Supported |  | Medium |
| C-06 | Transition sharpens with compression | 1 | Supported |  | High |
| D-01 | Ambient structure indexed at 0.8 GPa; peaks move up | 1 | Partially Supported | Minor | Medium |
| D-02 | Lattice anomaly near 4.5 GPa | 2 | Partially Supported | Major | Medium |
| D-03 | Larger compression between layers | 1 | Supported |  | High |
| D-04 | Abrupt bulk-modulus jump at 4.5 GPa | 2 | Partially Supported | Major | Medium |
| D-05 | Single equation of state fits poorly | 1 | Supported |  | Medium |
| D-06 | Raman changes near 4.5 GPa | 1 | Partially Supported | Minor | Medium |
| D-07 | Isosymmetric second-order transition | 2 | Partially Supported | Major | Medium |
| D-08 | Resistance trend accords with that transition | 2 | Partially Supported | Major | High |
| D-09 | Amorphization starts at about 10 GPa | 2 | Partially Supported | Major | High |
| D-10 | Broad hump from 20 to 48 GPa indicates amorphization | 1 | Supported |  | High |
| D-11 | New Raman peaks above 10 GPa | 1 | Supported |  | Medium |
| D-12 | Low-frequency intensity enhanced above 10 GPa | 2 | Partially Supported | Major | Medium |
| D-13 | Short-range order kept; new modes from symmetry breaking | 2 | Partially Supported | Minor | Medium |
| D-14 | Raman changes reproduced in a second run | 1 | Cannot Evaluate | Minor | High |
| E-01 | Dirac nodal lines persist under pressure | 1 | Cannot Evaluate | Minor | High |
| E-02 | DOS change may contribute to the resistance trend | 2 | Unsupported | Minor | High |
| F-01 | Concurrent onset of amorphization and superconductivity | 2 | Partially Supported | Major | High |
| F-02 | Superconductivity modulated by degree of disorder | 2 | Partially Supported | Major | High |
| F-03 | Phonon DOS shifts to lower energy | 2 | Unsupported | Major | Medium |
| F-04 | Consistency with theories of damped soft modes | 2 | Partially Supported | Minor | Medium |
| G-01 | Bismuth crystalline and amorphous Tc | 1 | Supported |  | Medium |
| G-02 | In2Te5 comparison | 1 | Supported |  | Medium |
| G-03 | Se atoms disorder in (Ta/NbSe4)xI | 1 | Contradicted | Minor | High |
| G-04 | Contrast with compounds that superconduct before amorphizing | 2 | Contradicted | Major | High |
| G-05 | A rare case of concurrence | 2 | Partially Supported | Major | High |
| G-06 | New chalcogenide superconductor | 1 | Supported |  | High |
| G-07 | Analogues may behave similarly | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Zhao et al., Pressure-Induced Superconductivity in PdTeI with Quasi-One-Dimensional PdTe Chains, Crystals 12, 1833 (2022) | full_text | confirmed |
| C-002 | Y. Zhou et al., Pressure-induced superconductivity in kagome single crystal Pd3P2S8, Phys. Rev. B 106, 104512 (2022) | full_text | confirmed |
| C-003 | N. Qian et al., Pressure-induced superconductivity and enhanced optoelectronic property in the ternary pentagonal semiconductor PdPSe, Phys. Rev. B 109, 054517 (2024) | abstract | confirmed |
| C-004 | C. Zhang et al., Pressure-induced superconductivity, amorphization, and topological phase transitions in the topological semimetal MoP4, Phys. Rev. B 111, L140502 (2025) | abstract | confirmed |
| C-005 | Q.-G. Mu et al., Suppression of axionic charge density wave and onset of superconductivity in the chiral Weyl semimetal Ta2Se8I, Phys. Rev. Materials 5, 084201 (2021) | full_text | confirmed |
| C-006 | C. Pei et al., Pressure-induced a partial disorder and superconductivity in quasi-one-dimensional Weyl semimetal (NbSe4)2I, Mater. Today Phys. 21, 100509 (2021) | full_text | confirmed |
| C-007 | Y. Zhao et al., Disorder-broadened phase boundary with enhanced amorphous superconductivity in pressurized In2Te5, Adv. Mater. 36, 2401118 (2024) | full_text | confirmed |
| C-008 | W.-H. Jiao et al., Anisotropic transport and multiple topology in quasi-one-dimensional ternary telluride NbNiTe5, Phys. Rev. B 107, 195124 (2023) | abstract | confirmed |
| C-009 | M. Baggioli, C. Setty and A. Zaccone, Effective theory of superconductivity in strongly coupled amorphous materials, Phys. Rev. B 101, 214502 (2020) | full_text | confirmed |
| C-010 | R. Shuker and R. W. Gammon, Raman-Scattering Selection-Rule Breaking and the Density of States in Amorphous Materials, Phys. Rev. Lett. 25, 222 (1970) | abstract | confirmed |
| C-011 | O. Prakash et al., Evidence for bulk superconductivity in pure bismuth single crystals at ambient pressure, Science 355, 52 (2017) | abstract | confirmed |
| C-012 | J. S. Shier and D. M. Ginsberg, Superconducting Transitions of Amorphous Bismuth Alloys, Phys. Rev. 147, 384 (1966) | abstract | confirmed |
| C-013 | M. Tian et al., Observation of Superconductivity in Granular Bi Nanowires Fabricated by Electrodeposition, Nano Lett. 6, 2773 (2006) | abstract | confirmed |
| C-014 | K. Yokogawa et al., Solidification of High-Pressure Medium Daphne 7373, Jpn. J. Appl. Phys. 46, 3636 (2007) | abstract | confirmed |
| C-015 | Xi Zhang et al., Superconductivity and Fermi Surface Anisotropy in Transition Metal Dichalcogenide NbTe2, Chin. Phys. Lett. 36, 057402 (2019) | abstract | confirmed |
| C-016 | C. Setty et al., Anharmonic theory of superconductivity in the high-pressure materials, Phys. Rev. B 103, 094519 (2021) | abstract | confirmed |
| C-017 | C. Setty et al., Anharmonic theory of superconductivity and its applications to emerging quantum materials, J. Phys.: Condens. Matter 36, 173002 (2024) | abstract | confirmed |
| C-018 | C. Jiang et al., Possible enhancement of the superconducting Tc due to sharp Kohn-like soft phonon anomalies, J. Phys.: Condens. Matter 35, 164003 (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- Only arXiv v1 was reviewed. The journal version and its supplement could not be opened (publisher challenge page; hosts blocked by this session's network settings).
- Supplementary Figs S1-S3, S5 and S6 were not available.
- Values from figures were read from the embedded images, not from source data; refits inherit that reading error.
- [28], [24], [25], [26], [12] and [39] were read as preprints or accepted manuscripts. [29], [30], [38], [27], [9]-[11], [37], [40]-[42] and the Daphne 7373 study (C-014) were read as abstracts only.
- No raw data were available.
