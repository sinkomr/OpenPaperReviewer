# Review of "Electronically driven ultrafast polarization in charge-ordered ferroelectric YbFe2O4"

| | |
|---|---|
| Paper | arXiv:2612.07065, version v1 (submitted 4 Dec 2026) |
| Notices on the paper | none found on the arXiv landing page (read 17 Dec 2026); no ancillary files |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Phase 7 (verification) was done by a separate agent that had the phase files but not the reasoning behind them. Every outside source was either opened at the access level given in Appendix B or marked unverified; four were read at abstract level only and one (ref. 42) is unverified for the statement it is cited for.

## 1. Summary

The paper combines femtosecond-to-nanosecond X-ray diffraction (XFEL and synchrotron) with time-resolved second-harmonic generation (SHG) on one epitaxial YbFe2O4 film and concludes that the initial polarization response of an electronic ferroelectric is driven by electronic processes, with lattice dynamics following. What holds is the timing: in this film the in-plane SHG (about -0.25 to -0.35 in intensity) and the charge-order superlattice intensity (about -0.07 to -0.10) respond within the instrument response, tens to a few hundred femtoseconds, while the c-axis strain wave develops over about 15 ps and the superlattice suppression keeps growing to about -0.65 at about 1 ns. What does not follow from the data as shown is the assignment: SHG is treated as a direct measure of the electronic order parameter, a 1.4-THz oscillation is assigned to an inter-sheet shear phonon that "follows" the electronic change, the nanosecond decay is assigned to charge hopping, and the paper concludes that the polarization response is electronic. Each step is argued in words from a second probe that is not calibrated against the first, the oscillation rests on about one and a half cycles of one trace, and the heating of the film (not estimated, in a sample about 100 K below its ordering temperature) is not excluded as the origin of the nanosecond decay. No finding is Critical; many are Major because headline claims need narrowing.

**In plain language.** The authors hit a crystal with a very short laser pulse and watch, with X-rays and with a second laser beam, how fast it changes. Two signals change almost at once, long before the crystal lattice has had time to expand, which shows that the first response does not wait for the lattice to expand. The paper goes further and says the first response is caused by electrons rather than atoms, and that a vibration at 1.4 THz comes after, not before. The data are consistent with that story but do not prove it, because the same signals could also carry a small atomic motion, because some of the slower changes could simply be heating, and because the key vibration is seen as a single short wiggle.

## 2. What the paper establishes

- **Sample and static characterization (A-01, A-04, A-05, B-01, H-04).** The film is predominantly c-axis-oriented, charge-ordered and polar with Cm-type SHG polarimetry (A-01); the (0 0 9) shift gives the c-axis lattice constant by Bragg's law, recomputed and consistent with Fig. 1d (B-01); the prior LuFe2O4 SHG result is described correctly from the opened preprint (A-04); the film is a usable measurement platform (H-04).
- **Lattice response (C-01, C-02, C-03, C-05).** The (0 0 9) peak shows no shift within the noise for about 3 ps, shifts to a maximum at about 15-16 ps and partly recovers; Δc/c ≈ +0.05% recomputes (C-05); the timing fits a strain wave crossing the 100-nm film (C-03), with the velocity check only order-of-magnitude (C-04).
- **Charge-order and SHG traces (D-03, D-04, G-01).** The superlattice intensity keeps falling over tens of picoseconds with a shape unlike the lattice trace (D-03); the SHG sits on a plateau (D-04); the superlattice suppression reaches about -0.65 near 1 ns and partly recovers to 100 ns (G-01).
- **Oscillation (E-02, E-04, F-02, F-05).** Film acoustic modes lie in the tens-of-GHz range, far from 1.4 THz (E-02); the (0 0 9) channels show no oscillation at the 2-3% per-point level (F-02); the shifted equilibrium of the Landau model follows from its free energy (F-05); a dip and a rebound at about 0.25 and 0.6 ps are reproduced at three fluences (E-01 evidence; SI Fig. 7b).
- **Strongest combined reading of the headline (H-01).** In this film the first few hundred femtoseconds of the in-plane SHG and superlattice responses precede the c-axis strain wave by more than an order of magnitude, and the c-axis strain does not pace the growth of the superlattice suppression to 1 ns.
- **Methods done well.** The XFEL timing system (about 7 fs rms timing correction) and the 30-fs pump; the (0 0 9) fit channels shown in full (position, height, width) from 50 ps to 100 ns; linear fluence scaling of the X-ray responses at fixed delays with intercepts consistent with zero; a complete supplementary section with static XRD, T dependence of the superlattice reflection and SHG polarimetry; and open statement of limits such as the unresolved ns-state (p. 22) and the saturation of the SHG response (SI Note 4).

## 3. Main problems

### 3.1 Critical

None. For each headline claim that does not stand as written a narrower form stands, so none reaches Critical.

### 3.2 Major

**M-1. The electronic-versus-ionic assignment rests on an unestablished mapping of SHG to the electronic order parameter (B-04, B-05, F-04, F-06, F-09, H-01).** The abstract says the SHG "directly probes the in-plane polarization"; the text says its collapse is not a loss of polarization as a whole (p. 14). SHG is a symmetry-sensitive proxy (intensity ∝ |χ(2)|²) and is the only link between the superlattice intensity (which the paper says also contains a displacement term) and "electronic". The two signals differ in amplitude by a factor of three to four and in fluence scaling (SHG saturates at about -0.26 above 3 mJ cm^-2; the superlattice is linear to 5 mJ cm^-2, SI Fig. 6). The cited work (ref. 25, opened in full) correlates SHG with the c-axis coherence length of the charge order, the variable that the paper's own picture says SHG does not see. No calculation or measurement shows that SHG is insensitive to the ionic displacement. A displacive 1.4-THz mode (period 716 fs) has covered about 36% of the shift of its new equilibrium at 100 fs (u/u_exc = 1 - cos(2πt/T)), so a prompt response alone does not separate the two. The SHG trace also has a dip and partial recovery on the oscillation's own timescale (Fig. 2c) and was not fitted for an oscillation. *What would resolve it:* energy-resolved resonant diffraction at the Fe K edge or a structure-factor and SHG-tensor calculation, a fit of the SHG trace for a 1.4-THz component with an upper limit, and a documented common time zero for the three experiments.

**M-2. The nanosecond decay is assigned to charge hopping without excluding heating, depth inhomogeneity or other lattice processes (G-02, G-03, G-06, D-05, A-03).** The Supplementary Information says that at room temperature the film is "deep within" the charge-ordered phase (A-03), and nothing in the paper estimates the heating. The film is about 90-100 K below the temperature at which its superlattice intensity vanishes, and the static intensity falls from about 11e3 at 300 K to about 3e3 at 360 K (SI Fig. 2b); the 65% suppression at 1 ns corresponds to the static intensity at roughly 350 K. The absorbed energy and temperature rise are not given. With assumptions of mine (30-90% absorbed in 100 nm; Dulong-Petit heat capacity) the rise is about 30-120 K, an order-of-magnitude estimate, not a result. The paper's argument is by elimination ("must therefore involve a degree of freedom to which in-plane SHG is insensitive"); the superlattice width along L, which would test inter-layer decorrelation, is "not usefully constrained" (SI Fig. 5f), and the paper concedes the data cannot tell the state from a homogeneous Fe2.5+ state (p. 22). Linear fluence scaling is shown only at 150 fs and 15 ps (SI Fig. 6a,b), and extended to the nanosecond data by assertion (SI p. 14), although the superlattice intensity depends steeply on temperature. "The lattice cannot rate-limit charge-order melting" holds for the c-axis strain wave only; Δq does not measure the lattice temperature once the pulse has crossed, and both signals recover together over 1-100 ns. *What would resolve it:* the ns delay scan at two or three fluences and an absorbed-energy and temperature estimate compared with the static T dependence; the superlattice peak width along L or diffuse scattering at 1 ns.

**M-3. The coherent oscillation: periodicity, frequency and phase are less secure than their quoted precision (E-01, E-03, D-01).** The record contains about one dip and one rebound (Q ≈ 1.8 from f = 1.397 THz and τ = 412 fs); the residual is the data minus a fitted background that steps within the instrument response, so the "positive first half-cycle" is a product of that assumed step; τbg and t0 are not reported; the uncertainties (±13.2 fs on T, ±4.6° on φ) are statistical errors from one fit to one trace. The phase of 26.6° is 5.8 standard errors from the cosine limit the paper calls "close"; a 10-fs shift of t0 changes φ by 5°; the cited DECP theory (opened at abstract level) predicts the cosine only for fully symmetric modes and a general two-tensor picture allows intermediate phases. A relaxational overshoot (the SHG trace of this film and ref. 22 show a partial recovery with a time constant of about 0.3 ps) is not compared as an alternative background. *What would resolve it:* fits with alternative backgrounds and windows and t0 free, and a longer, finer scan.

**M-4. The identity of the 1.4-THz mode as an inter-sheet in-plane shear is an analogy, not an assignment (F-01, F-03, F-07).** The case is a frequency coincidence with the interlayer shear modes of graphite and MoS2 (van der Waals crystals), the (0 0 9) null, and a qualitative argument. No phonon spectrum of YbFe2O4 or LuFe2O4, no mode symmetry, no structure-factor calculation and no pump-polarization dependence are given. The cited terahertz work on LuFe2O4 (ref. 46, abstract only) attributes its 0.85-1.15 THz mode to a charge-density-wave collective excitation, an electronic mode, and at 300 K the value is 0.85 THz. If the 1.4-THz oscillation were an electronic collective mode, the claim that a phonon "follows, not drives" melting would change. *What would resolve it:* a measured or calculated phonon spectrum with the displacement pattern and symmetry of the mode, and the oscillation amplitude against pump polarization.

**M-5. "Collapse within ~100 fs" overstates the size and the timing documentation of the prompt response (D-01, D-02).** The superlattice intensity drops by about 5-6% within the instrument response and reaches about 10% at 0.25 ps; the SHG falls by about 25-35% and saturates; the 65% suppression at 1 ns is about seven times larger than the linear extrapolation from 150 fs. The SHG fall is limited by the 100-fs response; how time zero was set in the XFEL and SHG setups, which differ in pump duration, fluence, geometry and probed depth, is not described, and neither the SHG nor the superlattice trace has error bars. *What would resolve it:* fitted rise times with uncertainties and a documented common time zero.

**M-6. The polarization-vector, speed-limit and contrast-case claims go beyond what is measured (G-04, H-02, H-05).** No measurement here probes the c-axis polarization or its magnitude, so "rotates towards the c axis while its magnitude remains largely unchanged" is an inference (Fig. 4b); a measured partial reduction of an in-plane SHG is the kind of response the paper itself says conventional ferroelectrics also show ("even when photoexcited carriers transiently reduce its magnitude"); and the cited BaTiO3 work (ref. 8, opened in full) reports polarization decoupled from strain from within 350 fs and determined mainly by photoexcited electrons. The claim that the early response circumvents a lattice speed limit is not shown. *What would resolve it:* time-resolved SHG of the c-axis component on the same film, and a measurement of rotation or switching against a displacive reference.

## 4. Minor and cosmetic points

- A-02: the film is described as a "single crystal" while SI p. 4 reports a minority 60° twin fraction and Fe3O4 / h-YbFeO3 secondary phases of unstated fractions.
- B-03: "little change in peak position" of the superlattice reflection is within the scatter of SI Fig. 5d (about ±2e-3 Å^-1) against an expected shift of about 2e-3 Å^-1.
- C-04: 6.7 against 5.88 nm ps^-1 differ by 13% with no uncertainty; the velocity is from a different compound and could not be verified (ref. 42, abstract only).
- G-05: the preference for the disordered over the homogeneous Fe2.5+ picture is stated as a preference and not shown; the paper says so.
- H-03: the "template" for other electronic ferroelectrics generalizes from one film of one compound.
- Q-17 (extraction): Fig. 2b and SI Fig. 7a differ by about 0.01-0.02 in dip and plateau at the same nominal fluence.
- Q-18: ref. 37 carries an erratum and ref. 51 a publisher correction (content not read).
- Cosmetic: the reference list prints "27.de Groot" without a space; the SHG recipe at the XFEL does not state the pump polarization for the XRD runs.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Opened in full: ref. 22 (arXiv preprint of the LuFe2O4 SHG paper; supports A-04, A-05, D-04), ref. 25 (supports the Cm state and the equilibrium decorrelation analogue; its SHG correlation is with the c-axis correlation length, not in-plane order), ref. 8 (BaTiO3; supports the statement on p. 4 and shows an early electronically driven polarization change decoupled from strain, which weakens the contrast the paper draws on p. 23). Opened as arXiv preprints of the same works: ref. 48 (manganite; supports the paper's statement), ref. 45 (MoS2 and WSe2; supports the quoted bulk value of about 32 cm^-1 and the idea of low-frequency interlayer shear modes, not the transfer to an oxide) and ref. 44 (graphite; the quoted 43 cm^-1 is confirmed). Abstract only: ref. 47 (DECP: cosine phase and A1 restriction, as the paper uses them), ref. 46 (frequency range correct; attributed to an electronic collective excitation), ref. 42 (coherent acoustic oscillations in LuFe2O4; the abstract does not give the velocity, so the statement it is cited for is unverified). Record only: refs. 16, 30, 35, 36, 37, 43 and 51 (corrections to refs. 37 and 51 noted), and the remaining references. The 27 references with identifiers were checked against Crossref and the arXiv record: all match; none was retracted. Not read: the full text of refs. 42, 46 and 47 and of refs. 9-16, 30, 35-37, 43, 51.

## 7. Methods

Sound: XFEL timing (about 7 fs rms), the (0 0 9) fit channels in full, fluence linearity of the X-ray responses at fixed delays, static characterization of the film and the complete SI. Gaps: no error bars on the SHG and superlattice delay scans; time zero and fitted rise times not reported; no absorbed energy, temperature rise or ns fluence series; SHG measured in its saturating regime and not calibrated against the diffraction signal; the oscillation fit has no sensitivity analysis; one film, with unquantified secondary phases and twin domain; data on request only. (Phase 5, `05_methods.md`.)

## 8. What would settle the open questions

1. Absorbed-energy and temperature-rise estimate with the ns delay scan at two or three fluences, compared with the static T dependence of the superlattice intensity (smallest set for M-2).
2. Energy-resolved resonant diffraction at the Fe K edge, or a structure-factor and SHG-tensor calculation, to separate the valence and displacement terms of the superlattice reflection (M-1, M-4).
3. Rotational-anisotropy and c-axis (ac-plane) time-resolved SHG on the pumped film, with probe-wavelength dependence and error bars (M-1, M-6).
4. The oscillation fit repeated with alternative backgrounds, windows and free t0, and a longer, finer scan of 0.2-2.5 ps (M-3).
5. A phonon spectrum (Raman, THz or lattice dynamics) of YbFe2O4 with the symmetry and displacement pattern of any mode near 1.4 THz, and the pump-polarization dependence of the oscillation (M-4).
6. Fitted rise times with uncertainties, a documented common time zero, error bars on Fig. 2b,c (M-5).
7. The superlattice peak width along L or diffuse scattering at 1 ns (M-2).
8. Phase fractions of the secondary phases and twin domain; deposition of the delay scans.

The smallest set that would turn the interpretation into a measurement: items 1, 2 and 4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: SHG "directly probes the in-plane polarization" | established in part |
| B-05: SHG collapse reflects melting of the same in-plane charge order as the superlattice | established in part |
| C-02: shift develops over about 15 ps | established |
| C-03: the delayed rise is a strain wave crossing the film | established |
| D-01: superlattice reflection collapses within ~100 fs | established in part |
| D-02: SHG collapses within ~100 fs | established in part |
| E-01: damped coherent oscillation at ~1.4 THz | established in part |
| F-01: shear motion of Fe2+- and Fe3+-rich sheets | established in part |
| F-04: the oscillation reflects uIS alone, not η | established in part |
| F-09: the phonon follows, not drives, charge-order melting | established in part |
| G-01: maximum suppression near 1 ns | established |
| G-02: charge-order and lattice evolve independently | established in part |
| G-03: the continued decay is charge hopping between sheets | established in part |
| G-06: the lattice cannot rate-limit charge-order melting | established in part |
| H-01: the initial polarization response is electronically driven | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film retains Cm symmetry | 1 | Supported | none | Medium |
| A-02 | Polar Cm-symmetric single crystal | 1 | Partially Supported | Minor | High |
| A-03 | Film "deep within" the charge-ordered phase at room temperature | 1 | Partially Supported | Major | Medium |
| A-04 | Prior LuFe2O4 time-resolved SHG result | 1 | Supported | none | Medium |
| A-05 | Gap in prior work | 1 | Supported | none | Medium |
| B-01 | (0 0 9) shift gives the c-axis lattice constant | 1 | Supported | none | High |
| B-02 | Superlattice intensity as a probe of charge order | 2 | Supported | none | Medium |
| B-03 | Fundamental shifts, superlattice loses intensity | 1 | Partially Supported | Minor | Medium |
| B-04 | SHG "directly probes the in-plane polarization" | 2 | Partially Supported | Major | Medium |
| B-05 | SHG collapse reflects melting of "the same in-plane charge order" as the superlattice | 2 | Partially Supported | Major | Medium |
| C-01 | No resolvable (0 0 9) shift in the first picoseconds | 1 | Supported | none | High |
| C-02 | Shift develops over tens of ps, maximum near 15 ps | 1 | Supported | none | High |
| C-03 | The rise is a strain wave crossing the film | 2 | Supported | none | Medium |
| C-04 | Transit-time velocity agrees with the measured sound velocity | 1 | Partially Supported | Minor | Medium |
| C-05 | Δc/c ≈ +0.05% | 1 | Supported | none | High |
| D-01 | Superlattice reflection "collapsing within ~100 fs" | 2 | Partially Supported | Major | Medium |
| D-02 | SHG "collapsing within ~100 fs" | 2 | Partially Supported | Major | Medium |
| D-03 | Slow decay of the superlattice reflection does not follow the lattice shape | 1 | Supported | none | High |
| D-04 | SHG plateau, consistent with the LuFe2O4 result | 1 | Supported | none | High |
| D-05 | X-ray responses scale linearly with fluence, with fluence-independent dynamics | 1 | Partially Supported | Major | High |
| E-01 | A damped coherent oscillation at about 1.4 THz | 2 | Partially Supported | Major | Medium |
| E-02 | Acoustic deformations cannot account for the 1.4-THz oscillation | 1 | Supported | none | High |
| E-03 | Phase close to the cosine limit supports the displacive assignment | 2 | Partially Supported | Major | Medium |
| E-04 | Decomposition of the fast descent into a step plus the first half-cycle | 1 | Supported | none | Medium |
| F-01 | The mode is an inter-sheet in-plane shear within the W layer | 3 | Partially Supported | Major | Medium |
| F-02 | No oscillation or change in (0 0 9) intensity or width | 1 | Supported | none | Medium |
| F-03 | The (0 0 9) null excludes breathing and identifies in-plane shear | 3 | Partially Supported | Major | Medium |
| F-04 | The oscillation is uIS alone, with no oscillation of η | 3 | Partially Supported | Major | Medium |
| F-05 | Landau model and shifted equilibrium | 1 | Supported | none | High |
| F-06 | SHG couples to η and is insensitive to uIS, so the polarization response is electronic | 3 | Unsupported | Major | Medium |
| F-07 | Terahertz mode of LuFe2O4 "at a similar frequency" | 1 | Partially Supported | Major | Medium |
| F-08 | Comparable separation in a manganite | 1 | Supported | none | Medium |
| F-09 | A 1.4-THz phonon "follows, not drives, charge-order melting" | 3 | Partially Supported | Major | Medium |
| G-01 | Maximum suppression near 1 ns, then slow recovery to 100 ns | 1 | Supported | none | High |
| G-02 | Charge-order and lattice responses evolve independently | 2 | Partially Supported | Major | Medium |
| G-03 | The continued decay is a randomization of the Fe3+-rich sheet, "polaron-like charge hopping" | 3 | Partially Supported | Major | Medium |
| G-04 | The polarization rotates towards c while its magnitude is unchanged | 3 | Unsupported | Major | High |
| G-05 | The disordered picture is more likely than a homogeneous Fe2.5+ state | 2 | Unsupported | Minor | Medium |
| G-06 | The lattice cannot rate-limit charge-order melting | 3 | Partially Supported | Major | Medium |
| H-01 | The initial polarization response is electronically driven; the lattice follows | 3 | Partially Supported | Major | Medium |
| H-02 | An electronic ferroelectric can circumvent the speed limit of conventional ferroelectrics | 3 | Unsupported | Major | Medium |
| H-03 | Template for the broader family of electronic ferroelectrics | 2 | Unsupported | Minor | High |
| H-04 | YbFe2O4 films as a model system | 1 | Supported | none | Medium |
| H-05 | Conventional ferroelectrics cannot evolve faster than the lattice, even with photoexcited carriers | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

Statuses as set in Phase 7. Access is the level reached in this run; for C-007, C-008 and C-009 it is the arXiv preprint of the same work.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fujiwara et al., Sci. Rep. 11, 4277 (2021), ref. 25 (doi:10.1038/s41598-021-83655-6) | full_text | confirmed (supports in part) |
| C-002 | Yu et al., Phys. Rev. Mater. 8, 064402 (2024), ref. 22; read as arXiv:2405.06243 | full_text | confirmed |
| C-003 | Hoang et al., Nat. Commun. 16, 7966 (2025), ref. 8 (doi:10.1038/s41467-025-63045-6) | full_text | confirmed (supports in part) |
| C-004 | Lee et al., Appl. Phys. Lett. 107, 042906 (2015), ref. 42 | abstract | unverified (the abstract does not contain the velocity) |
| C-005 | Liu et al., Phys. Status Solidi RRL 11, 1700177 (2017), ref. 46 | abstract | confirmed (supports in part) |
| C-006 | Zeiger et al., Phys. Rev. B 45, 768 (1992), ref. 47 | abstract | confirmed |
| C-007 | Rettig et al., Phys. Rev. B 99, 134302 (2019), ref. 48 | full_text (arXiv:1808.00697) | confirmed |
| C-008 | Zhao et al., Nano Lett. 13, 1007 (2013), ref. 45 | full_text (arXiv:1305.6990) | confirmed (supports in part) |
| C-009 | Tan et al., Nat. Mater. 11, 294 (2012), ref. 44 | full_text (arXiv:1106.1146) | confirmed |
| C-010 | Stevens, Kuhl and Merlin, Coherent phonon generation and the two stimulated Raman tensors, Phys. Rev. B 65, 144304 (2002) (not cited by the paper; found by this review) | abstract | confirmed |
| C-011 | Ikeda et al., Nature 436, 1136 (2005), ref. 16 (B-02) | metadata | unverified |
| C-012 | Pizzi et al., ACS Nano 15, 12509 (2021), ref. 43 (F-01) | metadata | unverified |
| C-013 | Itoh et al., Phys. Rev. Lett. 135, 106504 (2025), ref. 30 (A-05) | metadata | unverified |
| C-014 | Wang et al., J. Phys. Soc. Jpn. 94, 094802 (2025), ref. 37 (A-01; an erratum exists) | metadata | unverified |
| C-015 | Amano et al., Nat. Phys. 20, 1778 (2024), ref. 51 (G-06; a publisher correction exists) | metadata | unverified |
| C-016 | Sakagami et al., CrystEngComm 23, 6163 (2021), ref. 35 (A-01) | metadata | unverified |
| C-017 | Yu et al., Materials 16, 1989 (2023), ref. 36 (A-01) | metadata | unverified |

## Appendix C: Limits of this review

- Full text not reached for refs. 42, 46, 47 and for Stevens et al.; the abstract-level sources cannot support a "Does not support" verdict and none was given. Refs. 44, 45 and 48 were read as arXiv preprints, not as the published texts.
- The published text of ref. 22 was not opened; the arXiv preprint was read.
- Refs. 9-15, 16, 30, 35, 36, 37, 43, 51, 54, 55 and the erratum to ref. 37 and the correction to ref. 51 were not opened (record checks only); statements that mention them attribute the content to the paper.
- The temperature-rise estimate in Topic 5 and M-2 rests on assumed absorption and heat capacity and is an order-of-magnitude estimate by the reviewer, not a result from the paper.
- The paper provides no raw data; delay-scan values in this review were read off the plots with the reading uncertainty stated in `00_extraction.md`.
- The phase-factor sensitivity estimate in F-03 is a crude reviewer's estimate; no structure-factor calculation was made.
- Several claims are decided on the paper's own figures at 100-250 dpi renders; a numerical reanalysis was not possible.
- Phase 7 was done by a separate agent; its log is `07_verification.md`. It re-opened refs. 8, 22 and 25 in full and added the arXiv preprints of refs. 44, 45 and 48; it could not reach the full texts of refs. 42, 46 and 47 (publisher and repository hosts unavailable from this session).
