# Review of "Electronically driven ultrafast polarization in charge-ordered ferroelectric YbFe2O4"

| | |
|---|---|
| Paper | arXiv:2612.07065, v1 (4 Dec 2026), with the Supplementary Information bound into the PDF |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-17; no ancillary files) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0 to 6); Phase 7 by a separate agent on the same model and effort |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial (15 of 19 sources confirmed; the 4 others, an erratum, two corrections and ref. 37, were not read beyond their records; see Appendix B and 07_verification.md) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phase 7 (verification) was done by a separate agent that had the files but not the reasoning behind them; its log is 07_verification.md.

## 1. Summary

The paper combines femtosecond-to-nanosecond X-ray diffraction (XFEL and synchrotron) and time-resolved second-harmonic generation (SHG) on one ~100-nm YbFe2O4 film excited at 1.55 eV. It reports that the SHG signal and the (1/3 1/3 14.5) charge-order superlattice intensity fall promptly (within the instrument response), that the c-axis lattice constant rises over ~15 ps as an acoustic strain wave, that a ~1.4 THz coherent oscillation appears in the superlattice intensity, and that the superlattice intensity keeps falling for ~1 ns. From this it concludes that the initial polarization response of an electronic ferroelectric is electronic and that the lattice cannot rate-limit charge-order melting. The measurements are carefully made and richly documented, and the main observations hold: a prompt partial drop of SHG and of the superlattice, a delayed rigid c-axis shift, a damped oscillation near 1.4 THz, and a slow superlattice decay to ~1 ns. The interpretations are weaker than the abstract says. The prompt "collapse" of the superlattice is about 10% of its intensity; the oscillation is assigned to an in-plane shear phonon by analogy and without a test of the alternatives; SHG is assumed to track the charge-order amplitude and not the displacement; the polarization components that matter most are not measured; and the ~1-ns decay is attributed to charge hopping without excluding lattice heating, which the paper's own numbers suggest could produce it. The most important reason: the paper compares the electronic response only with the long-wavelength acoustic strain, which cannot respond quickly by construction, and does not show that the ionic coordinates or the lattice temperature are not involved.

**In plain language.** The authors flash a thin film of a material whose electric polarization comes from the arrangement of electrons, and watch how fast the electron arrangement, the electric response and the crystal's size change. The electron-related signals change within a fraction of a picosecond, while the crystal expands only after ~15 ps; they conclude the electrons act first. That is plausible and the timing is real, but the claim that the lattice plays no role is not shown: atoms move too (the paper itself sees a fast atomic vibration), and the slow later change may simply be the film heating up. The paper also never measures the main part of the polarization.

## 2. What the paper establishes

- **The sample and set-up are sound.** The film is epitaxial, charge ordered and SHG-active (A-02; A-01 in the narrower form); the pump is reasonable for exciting the Fe2+ to Fe3+ band (A-03); the two X-ray responses scale linearly with fluence in the fs-ps range (A-04 in that range).
- **Lattice response (B-01, B-02, B-03).** The (0 0 9) peak shifts rigidly to lower q with onset ~3 ps and maximum ~15-16 ps in the XFEL data, Δc/c ≈ +0.05% (recomputed: 0.049%). The delay is consistent with a sound transit through ~100 nm (100 nm / 5.88 nm ps^-1 ≈ 17 ps), although the velocity came from an unread source on a different compound (B-04).
- **Prompt responses (C-01, C-05).** In-plane (d11) SHG intensity falls by ~25-35% within the 100-fs resolution and stays at ~75% of its static value to 50 ps, as in the same group's bulk LuFe2O4 study (ref. [22], opened, C-001).
- **Oscillation (D-01, D-03, D-07).** A damped oscillation near 1.4 THz is present in the superlattice intensity and is not a film-thickness acoustic mode (~0.03 THz). Its cosine-like phase (27°, statistical error only) shows step-like driving.
- **Slow decay (E-01, E-02, E-06).** The superlattice intensity keeps falling after the strain wave has crossed the film, reaching ≈ -0.6 at ~1 ns, then recovers over tens of ns; the equilibrium analogue (loss of c-axis correlation above ~400 K) is as ref. [25] describes.
- **Documentation.** The Supplementary Information (all fit channels of both reflections, fluence series, static characterization) is more complete than is usual, and made this review possible.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

**M1. "The lattice cannot rate-limit charge-order melting": heating is not excluded (E-04, E-05, E-03, F-05).** The ~1-ns superlattice decay is called independent of the lattice, and attributed to charge hopping. The independence is argued from the timing of the c-axis strain alone. An order-of-magnitude estimate from the paper's own numbers (energy deposited ≈ 110-260 J cm^-3 for 30-70% absorption; Dulong-Petit heat capacity ≈ 3.4 J cm^-3 K^-1; ΔT ≈ 30-80 K) overlaps the ≈ 55 K that the static superlattice curve (SI Fig. 2b) gives for ΔI/I = -0.65, and the static SHG changes little over that range (ref. [25], C-002): the same pattern as the SHG plateau. The paper estimates neither temperature nor absorbed fluence, and shows no fluence or base-temperature dependence of the ns decay. The lattice "following" is measured only through the q → 0 acoustic strain; heat in the phonon bath is also lattice dynamics. Resolution: absorbed-fluence measurement; 1-ns ΔI/I versus fluence; a low-base-temperature run (static intensity flat below ~140 K).

**M2. The paper's own two timescales do not support an order-of-magnitude hierarchy (B-05, E-03).** The XFEL Δq peaks at ~15 ps and is -0.73e-3 Å^-1 at 50 ps; the SR Δq (same stated fluence) reaches -1.3e-3 by ~0.2 ns and is -1.15e-3 at 1 ns, still ~88% of maximum when the charge order peaks. Both then recover over 10-100 ns. The text calls the lattice maximum "~15 ps" while citing Fig. 2d for it. The ordering (lattice before charge order) holds by a factor ~2.5-5 on the SR data, not "more than an order of magnitude". The datasets may differ in absorbed fluence (pump incidence 1° versus 15°). Resolution: overlap measurements with a common amplitude calibration.

**M3. The "collapse within ~100 fs" is ~10% of the superlattice suppression and rests on an unreported fit (C-02).** The prompt drop is ≈ -0.09 in ΔI/I at 3.7 mJ cm^-2 against ≈ -0.6 at 1 ns; the 100-fs time constant is from a background fit whose parameters (τ_bg, A_bg, window) are not reported. Resolution: report fits with uncertainties and robustness to the background model.

**M4. SHG is assumed to measure the same charge-order amplitude and not the displacement (C-03, C-04, D-06).** The prompt SHG fall (-0.25 to -0.35 in intensity) is larger than the superlattice's (-0.09), SHG saturates at ≳ 3 mJ cm^-2 whereas the X-ray signals stay linear, and pump-induced changes of the optical response at 1300 or 650 nm are not measured. The paper's statement that SHG is "comparatively insensitive to uIS(t) alone" rests on the lack of a visible oscillation at ±0.02 noise, against a superlattice oscillation of ±0.035; the cited static work (ref. [25]) ties SHG to the c-axis correlation length, which conflicts with the premise used for the ns decay (E-05). Without this, the separation of the charge-order amplitude η from the displacement uIS in the superlattice (D-06), and the electronic-versus-ionic attribution of the polarization response (C-04, F-05), do not follow. Resolution: probe-wavelength pump-probe reflectivity; calculated sensitivities; resonant (Fe K-edge) diffraction; SHG with finer sampling and error bars.

**M5. The 1.4-THz mode is assigned to an Fe-sheet in-plane shear phonon by analogy, and the key exclusion is not shown (D-04, D-05, D-08).** The assignment rests on a frequency match to graphite and MoS2 and a THz mode of LuFe2O4 that the cited source (ref. [46], abstract) attributes to an electronic collective excitation and places at 0.85 THz at room temperature. No YbFe2O4 phonon data, calculation, polarization or temperature dependence are given. The exclusion of breathing motion uses the (0 0 9) channel; the proper channel (intensity and width) is sampled every ~1-2 ps (SI Fig. 4), longer than the 0.72-ps period, so it cannot show the oscillation, and the plotted scatter is ~10 times below the stated uncertainty. "Follows, not drives" cannot be distinguished from a direct force of the electronic excitation on the lattice (D-08): the prompt drops precede the first quarter-period, which is all the data establish. Resolution: phonon spectroscopy/calculation; (0 0 9) intensity at ≤ 50-fs steps; amplitude versus temperature through the charge-order transition.

**M6. The polarization itself is not measured, and the conclusion that it circumvents the lattice speed limit is not tested (F-05, F-06; F-03 and F-04 are Minor).** The SHG measured is the in-plane component, which is ≈ 28% of |P| for a 16.5° tilt (12.9 sin 16.5° ≈ 3.7 µC cm^-2); the rotation toward c "with magnitude unchanged" (F-03) and the later orientational cancellation (F-04) are inferences with no c-axis SHG or any measurement beyond 50 ps; the paper labels them as inferred and leaves the test to future work (p. 22), and no headline conclusion depends on them, so Phase 7 rated them Minor. The statement that the electronic ferroelectric "can circumvent the fundamental speed limit" (F-06) is not tested by a switching experiment or a comparison with a conventional ferroelectric, and ref. [8] (opened, C-003) reports a prompt electron-driven polarization change in BaTiO3. The abstract's "These results establish that the initial polarization response ... is driven by electronic processes" (F-05) goes beyond what the evidence supports; what is established is a prompt response ahead of the acoustic strain. Resolution: ac-plane (c-component) SHG, SHG to 1 ns, local-valence probes, and a comparison material.

## 4. Minor and cosmetic points

- A-01: the SHG amplitude ratio d11 : d12 : d26 ≈ 1 : -1.05 : 1.01 is also the in-plane ratio of a three-fold tensor, so the claim that it excludes three-fold symmetry does not follow; the SI compares it with 1 : -1.1 : 1.5 from refs. [36], [37] while ref. [25] reports 1.2 for d26 (not compared against each other here).
- F-03, F-04: the rotation of P toward c and the later orientational cancellation are inferences without a c-axis or late-time polarization measurement (Unsupported); the paper marks them as inferred (p. 21, Fig. 4b caption, p. 22), so they are Minor.
- A-04: fluence linearity is shown for the fs-ps superlattice and Δq at 15 ps, not for the ps-ns data.
- B-04: the sound velocity of LuFe2O4 from ref. [42] could not be checked beyond the abstract.
- D-02: the Fourier transform shows a broad maximum near 1.5 THz with side features at ~60% of its height, not a "single, well-defined frequency".
- D-01: error bars on f, τ, φ are statistical and conditional on one background form.
- The introduction says both responses collapse "within our ~100-fs instrument response"; the XFEL IRF is 30 fs.
- The first minimum of the 3.7 mJ cm^-2 superlattice trace is ≈ -0.095 in Fig. 2b and ≈ -0.08 in SI Fig. 7a; the number of scans behind each trace is not stated.
- The quoted uncertainty bands in Fig. 2a and SI Fig. 4 are about ten times wider than the point-to-point scatter; the reason is not explained.
- SHG fluence saturation (SI Fig. 6c) has no per-point uncertainties.
- Secondary phases (Fe3O4, YbFeO3) and a minority twin are present and not quantified (SI pp. 4-5).
- A sentence on p. 7 giving the 12.9 µC cm^-2 and 16.5° values has no citation; they come from ref. [25].
- A published Comment exists on ref. [11] and an erratum on ref. [37]; neither was read, and no claim rests on them.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Ten references behind headline or tier-3 claims were opened (full text for refs. [22], [25] and [8]; abstract only for [42], [44], [46], [47], [48], [28], [45]).
- Supports: [22] for the prompt in-plane SHG collapse and the excitation scheme (bulk LuFe2O4); [25] for the polar Cm state, the 12.9 µC cm^-2 and 16.5° values and the equilibrium decorrelation analogue; [8] for polarization reduced by charge transfer faster than strain in BaTiO3; [47] for the cosine phase of a displacively driven mode.
- Supports in part: [25] for the claim that SHG is insensitive to inter-layer decorrelation (it ties SHG to the c-axis correlation length: C-04, E-05); [46] for the 1.4-THz assignment (a nearby mode, assigned to an electronic collective excitation, 0.85 THz at 300 K); [48] for the separation of charge order from lattice (done with resonant diffraction, which the paper does not use); [28] for a purely electronic origin (its abstract includes ordered Tm3+ displacements); [45] for the shear-mode analogy.
- Could not access: [42] (the value 5.88 nm ps^-1). Ref. [44]'s abstract gives ~43 cm^-1 for bulk graphite, as the paper says. Ref. [47] and others were read at the abstract level only, so no verdict rests on them as Contradicted.

## 7. Methods

Eight topics (05_methods.md). Sound: the XFEL timing (jitter-corrected to ~7 fs, interleaved pump-on/off), the static structural characterization, and the unusually full supplementary documentation. Gaps: pump absorption and heating (the largest, M1); SHG sensitivity and calibration; background-model parameters and robustness of the oscillation fit; uncertainties that do not match the data scatter; XFEL and SR amplitudes not on a common scale; data on request only.

## 8. What would settle the open questions

Most decisive first; the smallest set that would resolve the main interpretive problems is marked (*).
1. (*) Pump reflectivity and absorption at 1.55 eV, an absorbed energy density, the 1-ns superlattice ΔI/I against fluence and from a 100-140 K base temperature (M1).
2. (*) Δq and ΔI/I from 10 ps to 1 ns in one experiment on a common amplitude scale (M2).
3. (*) SHG of the c-axis component (ac-plane geometry) and SHG of the in-plane component out to 1 ns, with error bars (M4, M6).
4. (*) (0 0 9) intensity and width at ≤ 50-fs steps over 0-3 ps with calculated structure-factor sensitivities to breathing and shear (M5).
5. Raman or THz spectra of YbFe2O4 films with a lattice-dynamics calculation near 46 cm^-1, and the oscillation amplitude against temperature through the charge-order transition (M5).
6. Resonant Fe K-edge diffraction to separate η from displacement; femtosecond diffuse X-ray scattering to follow the lost superlattice intensity (M4, M6).
7. Full fit-parameter tables with covariance, alternative background forms, and a noise-floor spectrum (M3, M5).
8. Pump-probe reflectivity at 650 and 1300 nm; analyzer-free SHG polarimetry (M4; A-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: lattice distortion is an acoustic strain wave developing over ~15 ps | established |
| B-05: lattice maximum within ~15 ps, more than an order of magnitude before the charge-order maximum at ~1 ns | established in part |
| C-01: SHG intensity collapses within ~100 fs | established |
| C-02: the superlattice collapses within ~100 fs | established in part |
| C-03: SHG probes the in-plane polarization; its collapse is partial melting of the same η | established in part |
| C-04: SHG is insensitive to uIS, so the polarization response is electronic | established in part |
| D-04: the 1.4-THz oscillation is an in-plane shear phonon of the Fe sheets | established in part |
| D-08: the phonon follows, not drives, charge-order melting | established in part |
| E-04: charge-order melting continues independently of the lattice | established in part |
| E-05: the slow decay is inter-layer randomization (charge hopping) | established in part |
| F-05: the initial polarization response is electronic, lattice following hierarchically | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film retains Cm symmetry (SHG polarimetry) | 1 | Partially Supported | Minor | Medium |
| A-02 | Axes locked to substrate | 1 | Supported | none | High |
| A-03 | Pump at the Fe2+ → Fe3+ transfer energy | 1 | Supported | none | Medium |
| A-04 | X-ray responses are linear in fluence with unchanged dynamics | 1 | Partially Supported | Minor | High |
| B-01 | (0 0 9) shift develops over ~15 ps | 1 | Supported | none | High |
| B-02 | The lattice distortion is an acoustic strain wave | 1 | Supported | none | Medium |
| B-03 | Δc/c ≈ +0.05% | 1 | Supported | none | High |
| B-04 | Strain velocity matches the c-axis sound velocity | 1 | Cannot Evaluate | Minor | Low |
| B-05 | Lattice distortion maximal and relaxing by ~15 ps, >10× before the charge-order maximum | 2 | Partially Supported | Major | Medium |
| C-01 | SHG falls within ~100 fs | 1 | Supported | none | High |
| C-02 | The superlattice reflection collapses within ~100 fs | 2 | Partially Supported | Major | Medium |
| C-03 | SHG probes the in-plane polarization, and its collapse is partial melting of the same η | 2 | Partially Supported | Major | Medium |
| C-04 | SHG is insensitive to uIS, so the polarization response is electronic and not ionic | 3 | Partially Supported | Major | Medium |
| C-05 | SHG plateau | 1 | Supported | none | High |
| C-06 | SHG saturates above ~3 mJ cm^-2 | 1 | Supported | none | Medium |
| D-01 | Fit parameters of the oscillation | 1 | Supported | none | Medium |
| D-02 | The Fourier transform is dominated by a single, well-defined frequency | 1 | Partially Supported | Minor | High |
| D-03 | Acoustic deformations cannot account for 1.4 THz | 1 | Supported | none | High |
| D-04 | The oscillation is an in-plane shear phonon of the Fe sheets | 2 | Partially Supported | Major | Medium |
| D-05 | (0 0 9) excludes breathing and identifies in-plane shear | 2 | Unsupported | Major | Medium |
| D-06 | The oscillation reflects uIS alone, without an oscillation of η | 2 | Unsupported | Major | Medium |
| D-07 | The fitted phase is close to cosine | 2 | Supported | none | Medium |
| D-08 | The phonon follows, not drives, charge-order melting | 3 | Partially Supported | Major | Medium |
| E-01 | Decay over tens of ps does not follow the lattice shape | 1 | Supported | none | High |
| E-02 | Maximum suppression at ~1 ns, then slow recovery | 1 | Supported | none | High |
| E-03 | Lattice and charge order evolve on different timescales, uncorrelated | 2 | Partially Supported | Major | Medium |
| E-04 | Charge-order melting continues independently of the lattice | 3 | Partially Supported | Major | Medium |
| E-05 | The slow decay is inter-layer randomization, consistent with charge hopping | 3 | Partially Supported | Major | Medium |
| E-06 | Equilibrium analogue of c-axis decorrelation | 1 | Supported | none | High |
| F-01 | Electronic ferroelectrics proposed for ultrafast switching | 1 | Supported | none | Medium |
| F-02 | Photoexcitation reduces conventional polarization faster than ions move | 1 | Supported | none | Medium |
| F-03 | Polarization rotates toward c with unchanged magnitude | 3 | Unsupported | Minor | Medium |
| F-04 | Macroscopic polarization lost by orientational cancellation, local dipoles kept | 3 | Unsupported | Minor | Medium |
| F-05 | The initial polarization response is electronic, with the lattice following hierarchically | 3 | Partially Supported | Major | Medium |
| F-06 | An electronic ferroelectric circumvents the speed limit of displacive ferroelectrics | 3 | Unsupported | Major | Medium |
| F-07 | YbFe2O4 films as a model system for time-domain studies | 1 | Supported | none | Medium |

Counts: 17 Supported, 13 Partially Supported, 5 Unsupported, 0 Contradicted, 1 Cannot Evaluate (36 claims). Severities: 0 Critical, 13 Major, 6 Minor, 0 Cosmetic, 17 none.

## Appendix B: Sources

Statuses set in Phase 7 (details and quotations in citations.json). "Confirmed" means the source was opened at the access level shown and supports what this review attaches to it; for abstract-only sources, what it does not show (for example the sound velocity in C-005) stays marked in the claim blocks.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yu et al., Ultrafast anisotropic polarization dynamics of electronic ferroelectric LuFe2O4, Phys. Rev. Mater. 8, 064402 (2024) (ref. 22); arXiv:2405.06243 read | full_text (arXiv preprint version) | confirmed |
| C-002 | Fujiwara et al., Direct evidence of electronic ferroelectricity in YbFe2O4 ..., Sci. Rep. 11, 4277 (2021) (ref. 25) | full_text | confirmed |
| C-003 | Hoang et al., Ultrafast decoupling of polarization and strain in ferroelectric BaTiO3, Nat. Commun. 16, 7966 (2025) (ref. 8) | full_text | confirmed |
| C-004 | Rettig et al., Disentangling transient charge order from structural dynamics ..., Phys. Rev. B 99, 134302 (2019) (ref. 48); the 2020 correction (added affiliation) read on the APS page | abstract | confirmed |
| C-005 | Lee et al., The influence of charge and magnetic order on polaron and acoustic phonon dynamics in LuFe2O4, Appl. Phys. Lett. 107, 042906 (2015) (ref. 42) | abstract | confirmed (abstract only; the velocity 5.88 nm ps^-1 is not in it) |
| C-006 | Liu et al., Terahertz spectra revealing the collective excitation mode in charge-density-wave single crystal LuFe2O4, Phys. Status Solidi RRL 11, 1700177 (2017) (ref. 46) | abstract | confirmed |
| C-007 | Zeiger et al., Theory for displacive excitation of coherent phonons, Phys. Rev. B 45, 768 (1992) (ref. 47) | abstract | confirmed |
| C-008 | Konishi et al., Confirmation of ferroelectricity, piezoelectricity, and crystal structure of the electronic dielectric TmFe2O4, Phys. Rev. B 108, 014105 (2023) (ref. 28) | abstract | confirmed |
| C-009 | Tan et al., The shear mode of multilayer graphene, Nat. Mater. 11, 294 (2012) (ref. 44) | abstract (opened in Phase 7) | confirmed |
| C-010 | Zhao et al., Interlayer breathing and shear modes in few-trilayer MoS2 and WSe2, Nano Lett. 13, 1007 (2013) (ref. 45) | abstract | confirmed |
| C-011 | Thomsen et al., Surface generation and detection of phonons by picosecond light pulses, Phys. Rev. B 34, 4129 (1986) | abstract (opened in Phase 7) | confirmed |
| C-012 | Erratum to Wang et al. (ref. 37), J. Phys. Soc. Jpn. 94, 118001 (2025); the content was not read (publisher site not reachable) | metadata | unverified |
| C-013 | Durbin, Comment on "Ultrafast terahertz-field-driven ionic response in ferroelectric BaTiO3", Phys. Rev. B 97, 226101 (2018); abstract read in Phase 7 | abstract | confirmed |
| C-014 | Yu et al., Nonlinear optical properties in an epitaxial YbFe2O4 film probed by second harmonic and terahertz generation, Materials 16, 1989 (2023) (ref. 36) | abstract | confirmed |
| C-015 | Publisher Correction to Amano et al. (ref. 51), Nat. Phys. 20, 1840 (2024), doi:10.1038/s41567-024-02699-3; named in Phase 1, not read | metadata | unverified |
| C-016 | Publisher Correction to Buzzi et al. (ref. 31), Nat. Rev. Mater. 3, 354 (2018), doi:10.1038/s41578-018-0028-5; named in Phase 1, not read | metadata | unverified |
| C-017 | Wilkinson et al., The FAIR Guiding Principles ..., Sci. Data 3, 160018 (2016); named in Phase 5 as a data-availability benchmark | abstract | confirmed |
| C-018 | Munafo et al., A manifesto for reproducible science, Nat. Hum. Behav. 1, 0021 (2017); named in Phase 5 as a benchmark | abstract | confirmed |
| C-019 | Wang et al., Polarization structure probed by incident angle dependence of second harmonic generation in electronic ferroelectric YbFe2O4, J. Phys. Soc. Jpn. 94, 094802 (2025) (ref. 37); named in A-01 as one of two sources for the SI's ratio; record only | metadata | unverified |

## Appendix C: Limits of this review

- Phase 7 was done by a separate agent on the same model and effort as the other phases; it re-opened the sources and checked the numbers, quotations and figure readings listed in 07_verification.md. It did not repeat every reading of every plot.
- Only refs. [22], [25] and [8] were read in full. Refs. [42], [44], [46], [47], [48], [28], [45] were read at the abstract level; publisher sites for AIP, Warwick, MDPI, JPS Japan and APS full text were not reachable. Refs. [7], [9]-[15], [18]-[21] and others behind background claims were not opened.
- The erratum to ref. [37] and the corrections to refs. [31] and [51] were not read; only the abstract of the Comment on ref. [11] was.
- No raw time-resolved data or fit residuals are available (data on request), so scatter and fit-robustness statements rest on values read from plots (reading uncertainties are given where used).
- The thermal estimate in E-04 uses assumptions that are mine (absorbed fraction 30-70%, Dulong-Petit heat capacity, a typical oxide expansion coefficient); it is an order-of-magnitude check, not a result.
- The statement in A-01 that the amplitude ratio is also a three-fold-tensor ratio rests on the Cm tensor given in ref. [25] and a symmetry argument of mine.
- No author information was searched, and no existing review of the paper was looked for.
