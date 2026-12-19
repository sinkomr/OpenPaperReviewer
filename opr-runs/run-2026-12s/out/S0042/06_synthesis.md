# Review of "Generalized Helicity-Dependent Magnetization Switching via Substrate Phonons"

| | |
|---|---|
| Paper | arXiv:2609.05064, version v1 (4 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page, 2026-12-18) |
| Review | standard; 2026-12-19 (started 2026-12-18) |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0-6); Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed (Phase 7, separate sub-agent) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures helicity-dependent switching of a 20 nm Gd24FeCo layer on seven oxide substrates (TiO2, α-SiO2, LiNbO3, KTaO3, ZnO, MgO, Al2O3) pumped with a mid-infrared free-electron laser, and compares the switching-efficiency spectra with substrate absorption and with transfer-matrix power-loss maps. What holds: switching occurs on all seven substrates (strongly on five), the spectral windows lie within the substrates' Reststrahlen intervals, the efficiency is not a monotonic function of the substrate's bulk absorption coefficient (it falls at the absorption peak and is high where absorption is zero or small), and the loss in the substrate is concentrated within about 100-250 nm of the interface. What does not hold as written: the shift of the maxima is called systematic but is quantified nowhere and is unresolved for two substrates; the positive claim that the heterostructure's optical response governs the efficiency is not tested; and the phononic origin of the switching, and its generality as a mechanism, are inferred from spectral overlap with no control in this study, while the paper itself reports switching of up to about 90% where the substrate does not absorb. The most important single reason is that excitation conditions (pulse energy, spot size, repetition rate) are not reported per wavelength although the earlier papers show that they change the efficiency, so the spectral positions and the magnitude comparisons cannot be checked.

**In plain language.** A magnetic film on top of a crystal can be flipped by a pulse of infrared light whose circular polarisation sets the direction, and earlier work attributed this to the crystal's vibrations. This paper shows the effect on seven different crystals, so it is not special to sapphire. It then argues that the strongest flipping happens slightly away from the crystal's strongest light absorption, perhaps because the surface of the crystal gets too hot there. The data show the effect clearly on several crystals, but the paper does not report how strong the laser pulses were at each colour, did not test the heating idea, and also finds flipping where the crystals absorb nothing, which it cannot explain.

## 2. What the paper establishes

- Helicity-dependent switching of GdFeCo/Si3N4 on all seven substrates, in six distinct point groups, with efficiencies of about 76-98% on MgO, TiO2, Al2O3, ZnO and LiNbO3, about 51% (TO window) and 92-98% (≈ 29 µm) on KTaO3, and about 27-30% on α-SiO2 (B-01, Figs. 2a, 3, S1-S7).
- A clear ≈ 2 µm shift of the MgO maximum below the TO resonance, by more than the laser bandwidth (C-01), and comparable 1-2 µm shifts on ZnO, Al2O3 and (within its error bars) TiO2 (C-02, partly).
- The efficiency is not set by the bulk absorption coefficient: it collapses at the MgO absorption peak and is high at wavelengths where α is near zero or small (Al2O3 > 28 µm; KTaO3 ≈ 29 µm, α ≈ 1.2 µm⁻¹) (C-03, E-01; the Table II rank correlation of peak absorption and maximum efficiency is ρ = 0.41, n = 11).
- Power absorbed in the substrate near a resonance is deposited within about 100-250 nm of the interface (D-02: 1/α = 88 nm for MgO at α = 11.4 µm⁻¹); the field |E| in the substrate cannot by itself produce the rise and fall (D-04).
- The switching windows lie inside the LO-TO intervals of Table I with low-level and long-wavelength exceptions (F-02, B-02), and the paper reports its unexplained out-of-band recovery candidly (F-08, F-01).
- Methods done well: a single stack design with the substrate as the main variable; raw magneto-optical images shown for every wavelength (Figs. S1-S7); the simulation code is printed; limitations on α-SiO2 and LiNbO3 comparability are stated.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The position and size of the spectral maxima are unquantified and measured under unreported excitation conditions (A-05, C-02)

The abstract says the maxima are "systematically shifted" below the TO resonances. No table of maximum positions is given. Reading Fig. 3, the shift is ≈ 2.2 µm for MgO, 1.4 µm for ZnO, 0.9 µm for the Al2O3 22.8 µm mode, 0.3-2.3 µm for TiO2 (plateau within error bars), ≈ 1 µm (one point spacing, single values) for each of two LiNbO3 modes and unresolved for the third, and 0.3 µm or less for α-SiO2 and KTaO3, which is within the 0.11-0.5 µm laser bandwidth (C-02). The global maxima of KTaO3 and Al2O3 are not on the short side of a TO position at all (F-01). The comparison is made without reporting the pulse energy, spot size or temperature at any wavelength, or the repetition rate beyond the facility's nominal 25 MHz (p. 2) (A-05); the authors' own Ref. [12] shows that these changed across the spectrum of the same Al2O3 sample, with the laser power too low at 25 MHz between 17 and 20.75 µm, and that repetition rate and 400 K heating change the maximum efficiency [C-002], while Ref. [11] shows near-independence of fluence only at one wavelength [C-001]. The paper's own explanation of the fall-off (overheating) makes the position of the fall-off depend on the dose. Resolution: a table of λ_max and λ_TO with uncertainties, the excitation parameters per point, and fluence series at three wavelengths per sample.

#### I-2: The claim that the heterostructure's optical response governs the efficiency is untested (D-06)

The negative half of the abstract's last sentence is supported (C-03). The positive half is not: efficiency is compared by eye with P_loss maps, with no fit or correlation to a computed quantity (D-06). The heating account rests on earlier same-group results (F-07) and is hedged by the paper (D-03, D-05: Partially Supported and Unsupported, both Minor); the substrate's loss near the interface and the film's own absorption are of the same order in Fig. 2c, whose colour scale saturates in the film, and no thermal calculation, spacer series or temperature series is given. The simulated reflectance exceeds the measured one by 0.15-0.2 (Fig. S8), so the absorbed fraction at the MgO peak is ≈ 0.08 simulated against ≈ 0.25 measured (D-01). Resolution: plot efficiency against absorbed power in the first 100-200 nm (or a film temperature rise) for all substrates, or measure the spectrum near one TO mode at two or three spacer thicknesses.

#### I-3: Phononic origin and generality are inferred, not shown (F-03, F-04)

The conclusions that substrate-mediated phononic switching "is not restricted to a specific point group" and is "a broadly general mechanism … in adjacent magnetic layers" rest on spectral association with the Reststrahlen bands (F-02) and on the mechanism established in Refs. [11] and [12] for sapphire and glass-ceramic only. No sample without a pumped phonon mode is measured here; the silicon null exists in Ref. [11] [C-001]. The paper's data include switching of ≈ 90% in KTaO3 and Al2O3 at 28-30 µm where α ≈ 0 (Al2O3) or ≈ 1.2 µm⁻¹ (KTaO3) and ≈ 20% in MgO below the LO frequency, and the authors state that the response "cannot be described solely by direct resonant excitation of the identified TO mode" (F-08). Only one magnetic layer is used. The narrower statement that stands: helicity-dependent switching of one GdFeCo/Si3N4 stack is observed on seven oxide substrates spanning six point groups. Resolution: a phonon-free substrate under the same conditions, an ellipticity series on one new substrate, and a second magnetic layer on two substrates.

## 4. Minor and cosmetic points

- A-02: the efficiency estimator is a peak-to-valley contrast with a positive floor; values of 13-33% appear at wavelengths where the substrate is transparent (MgO 12.8-13.4 µm, KTaO3 8-12 µm); no null level is given.
- A-04: error bars are standard deviations across a handful of tracks in one sweep (number not given); run-to-run variation is larger (A-06: ≈ 45-50 points at 17 µm for the same Al2O3 sample).
- C-04: the α-SiO2/TiO2 contrast compares peak coefficients of a narrow and a broad line and uses a sample measured at a different sweep speed.
- D-03, D-05: the heating account is hedged and untested; alternatives such as a reduced phonon-active layer thickness are not excluded.
- E-02: the LO-TO tendency is not present in Table II (Spearman ρ = 0.12, n = 12); E-03: the per-mode LO-TO splitting is not a per-mode Born-charge measure in multi-mode crystals; E-04 and E-06: LiNbO3 and α-SiO2 efficiencies come from different measurement schemes, and the substrate effect on the magnitudes cannot be separated from sample differences.
- F-05: the cited "20 mT [11]" was not found in the preprint of Ref. [11], which gives "on the order of a milli-Tesla" [C-001]; the published version was not read in full. F-06: "shows" overstates the single-wavelength spacer result of Ref. [11].
- Cosmetic: the Fig. 1 caption does not name its sample (it is MgO); Table II gives two values (59, 63) for what Fig. 3 shows as one peak of Al2O3 at ≈ 16 µm; the KTaO3 "92" belongs to the ≈ 29 µm recovery, which the LiNbO3-versus-KTaO3 discussion (p. 4) does not mention; the title of Ref. [12] on arXiv differs from the cited journal title.
- Ref. [8] (Soriano and Chudnovsky) is cited with refs. [6, 7] for predicted phonon-driven effective fields "exceeding tens of tesla"; its abstract describes dislocation-induced magnetisation reversal in cobalt via the Barnett effect and does not mention such a field [C-003]. Only the abstract was read, so this is flagged for a check, not judged.

## 5. Concerns raised at intake

Not applicable (standard review; the run was automated and no intake question could be asked).

## 6. References

Two references were read in full: Ref. [11] (preprint version; supports in part: the "20 mT" value was not found there) and Ref. [12] (supports; it does not explain the missing switching above 23 µm in its earlier dataset). Ref. [8] was read at abstract level only (see Section 4). The Crossref/arXiv records of 30 references (the four in Appendix B among them) were confirmed to match as cited; apart from Refs. [11], [12] and the abstract of [8], their content was not read: refs. [1]-[4], [6]-[10], [14], [15], [17], [19], [20], [22], [23], [25]-[27], [29], [31], [33]-[35], [37], [39]-[41]. Ref. [5], [32], [36], [38] and the Materials Project reports [13, 16, 18, 21, 24, 28, 30] were not checked (no identifier or not found). Statements that rest on unread sources (the standard phonon data of Table I, Eq. (2), the pyGTM method [C-004]) remain unverified.

## 7. Methods

Nine topics were reviewed (05_methods.md). Sound: a single stack with the substrate as the main variable; raw images for every wavelength; Table II values reproducible from Fig. 3 within the reading uncertainty (±3 points); the depth profile of the substrate loss follows from 1/α. Gaps: excitation conditions per wavelength; an efficiency null level; replication (one sample per substrate); film characterisation; control without phonons; the optical model's validation against measured reflectance (0.15-0.2 offset); data deposition ("on request").

## 8. What would settle the open questions

1. The smallest set that resolves the three Major findings: (a) a table of pulse energy, spot size, repetition rate and temperature per point, with fluence series at three wavelengths per sample (I-1); (b) the same GdFeCo/Si3N4 stack on a substrate without a phonon mode in 8-30 µm, with an ellipticity series on one new substrate (I-3); (c) the spectrum near one TO mode at three spacer thicknesses, which also tests the heating account (I-2).
2. A table of fitted λ_max and λ_TO with uncertainties for every mode, with replicate samples (I-1).
3. Efficiency against a computed per-wavelength quantity (absorbed power in the first 100-200 nm; film temperature rise) for all substrates, with a sensitivity test on the Drude parameters (I-2).
4. The estimator applied to unswitched images (null level), and ROI and extrema sensitivity.
5. A second magnetic layer on two substrates (I-3).
6. The published version of Ref. [11] for the 20 mT value; deposit of the images and the substrate permittivity file.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Switching is observed for all investigated substrates | established |
| F-02: The switching spectra broadly overlap with the Reststrahlen bands | established |
| C-02: The maxima are systematically shifted to shorter wavelengths than the TO resonances | established in part |
| C-03: The mismatch shows that substrate absorption alone does not determine the efficiency | established |
| D-02: Transfer-matrix calculations show that strong absorption concentrates energy near the interface | established |
| D-06: The efficiency is governed by the full optical response of the heterostructure | established in part |
| F-03: Substrate-mediated phononic switching is not restricted to a specific point group | established in part |
| F-04: The results establish substrate-mediated phononic switching as a broadly general mechanism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | multilayer samples consisting of a 60-nm Si3 N4 capping layer, a 20-nm… | 1 | Supported | — | Medium |
| A-02 | The switching efficiency is then determined by comparing the peak-to-valley contrast with… | 2 | Partially Supported | Minor | Medium |
| A-03 | At λ = 20.8 µm, this analysis yields a switching efficiency of… | 1 | Supported | — | High |
| A-04 | Error bars represent the standard deviation across the measured tracks. | 1 | Partially Supported | Minor | Medium |
| A-05 | A standard sweeping speed of 20 µm/s was therefore applied to maintain… | 2 | Partially Supported | Major | Medium |
| A-06 | Compared with the earlier dataset, the re-optimized measurements yield a lower switching… | 1 | Supported | — | Medium |
| B-01 | Switching is observed for all investigated substrates, spanning six point groups and… | 2 | Supported | — | Medium |
| B-02 | Helicity-dependent switching is observed from 12.75 to 25.0 µm, broadly coinciding with… | 1 | Supported | — | Medium |
| C-01 | the switching-efficiency maximum is shifted to shorter wavelengths than the doubly-degenerate TO… | 2 | Supported | — | Medium |
| C-02 | their maxima are systematically shifted to wavelengths shorter than the corresponding transverse-optical… | 2 | Partially Supported | Major | Medium |
| C-03 | This spectral mismatch shows that substrate absorption alone does not determine the… | 2 | Supported | — | Medium |
| C-04 | In contrast, the α-SiO2 based sample exhibits only weak switching despite having… | 2 | Partially Supported | Minor | Medium |
| D-01 | These parameters were varied to obtain qualitative agreement between the simulated reflectance… | 1 | Supported | — | High |
| D-02 | Transfer-matrix calculations show that strong absorption concentrates energy deposition near the substrate… | 1 | Supported | — | High |
| D-03 | providing a possible source of local heating that could suppress magnetization reversal. | 2 | Partially Supported | Minor | Medium |
| D-04 | The wavelength dependence of the internal field alone, however, does not reproduce… | 2 | Supported | — | Medium |
| D-05 | The observed spectral optimum may therefore reflect a balance between efficient phonon… | 2 | Unsupported | Minor | Medium |
| D-06 | its efficiency is governed by the full optical response of the heterostructure… | 2 | Partially Supported | Major | Medium |
| E-01 | Across the relevant TO modes, the maximum switching efficiency does not appear… | 1 | Supported | — | Medium |
| E-02 | For several of the investigated substrates, Table II shows a corresponding tendency… | 2 | Unsupported | Minor | Medium |
| E-03 | Because the Born effective charges and ionic masses enter both the LO–TO… | 2 | Partially Supported | Minor | Medium |
| E-04 | Despite having comparable peak absorption coefficients, switching in LiNbO3 is substantially stronger… | 1 | Partially Supported | Minor | Medium |
| E-05 | Compared with the other monoxide, MgO, the ZnO sample exhibits lower and… | 1 | Supported | — | Medium |
| E-06 | the substantial variation in switching efficiency across substrates indicates that additional substrate-dependent… | 2 | Partially Supported | Minor | Medium |
| F-01 | Notably, switching reappears above 26 µm, where no corresponding TO-phonon resonance is… | 2 | Supported | — | Medium |
| F-02 | While the switching spectra broadly overlap with the Reststrahlen bands | 2 | Supported | — | Medium |
| F-03 | This shows that substrate-mediated phononic switching is not restricted to a specific… | 2 | Partially Supported | Major | Medium |
| F-04 | Overall, these results establish substrate-mediated phononic switching as a broadly general mechanism… | 2 | Partially Supported | Major | Medium |
| F-05 | the effective magnetic field associated with the circularly-polarized phonons at the position… | 1 | Cannot Evaluate | Minor | Low |
| F-06 | Importantly, the persistence of deterministic switching across a 50-nm-thick Si3 N4 interlayer… | 2 | Partially Supported | Minor | Medium |
| F-07 | In our previous work [11, 12], increased sample heating was found to… | 1 | Supported | — | Medium |
| F-08 | The origin of this recovery remains unclear and shows that the spectral… | 2 | Supported | — | Medium |
| F-09 | To date, magnetization switching induced by circular phonons has only been reported… | 1 | Supported | — | Medium |
| F-10 | our results establish the substrate as an active component of the heterostructure… | 1 | Supported | — | Medium |
| F-11 | Coherent excitation of circularly-polarized substrate phonons can drive deterministic reversal of magnetization… | 2 | Supported | — | Medium |

Counts: 19 Supported, 13 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate. Severity: 5 Major, 11 Minor, 0 Critical. The Major findings are A-05 and C-02 (I-1), D-06 (I-2), and F-03 and F-04 (I-3).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. [11]: C. S. Davies et al., Phononic switching of magnetization by the ultrafast Barnett effect, Nature 628, 540 (2024), arXiv:2305.11551 | full text (arXiv preprint) | corrected (two statements about it fixed in Phase 7) |
| C-002 | Ref. [12]: F. G. N. Fennema et al., Appl. Phys. Lett. 128, 112403 (2026), arXiv:2509.01480 | full text (arXiv preprint) | corrected (one statement about it fixed in Phase 7) |
| C-003 | Ref. [8]: J. F. Soriano and E. M. Chudnovsky, Europhys. Lett. 153, 26002 (2026) | abstract | confirmed (abstract only; no judgement on the full text) |
| C-004 | Ref. [33]: N. C. Passler and A. Paarmann, J. Opt. Soc. Am. B 34, 2128 (2017) | metadata | unverified |

## Appendix C: Limits of this review

- Refs. [11] and [12] were read as arXiv preprints. The published version of Ref. [11] (Nature) could not be read in full, so the "20 mT" value is unverified (F-05).
- The pyGTM method paper, the standard phonon-data references of Table I, Eq. (1)-(2) sources [2, 38, 39] and the introductory references were not opened; statements that rest on them are unverified.
- Values read from Figs. 2a and 3 carry a reading uncertainty of ±0.3 µm in wavelength and ±3 points in efficiency (including the upper error-bar cap); the pulse energies, spot sizes, repetition rates and temperatures needed to check the excitation conditions are not in the paper.
- The substrate permittivity file used in the simulations (EpsSub.txt) and the raw magneto-optical data were not available.
- The statement that no other report of circular-phonon switching exists (F-09) was checked by two title searches, not exhaustively.
- No author or outside work on the authors was searched, in line with the method's rules.
