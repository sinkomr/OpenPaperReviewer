# Review of "Magneto-optical spectroscopy of (In)GaSb/AlGaSb quantum dots"

| | |
|---|---|
| Paper | arXiv:2611.37677, v1 (27 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page opened in this run: no correction, withdrawal or retraction notice; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0-6); Phase 7 by a fresh sub-agent of the same model, effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Four outside sources were opened in full: [13], [14] and [15] of the paper (Phase 4, opened again and checked in Phase 7) and Hogg et al., a checklist benchmark (Phase 7, where one statement attached to it was narrowed); the 25 other sources the review names were not opened and are marked unverified (Appendix B). None of the Major findings rests on an unverified source.

## 1. Summary

The paper reports circularly resolved magneto-photoluminescence (4 K, 0-9 T) of the ground-state (GS) and excited-state (ES) emission of three nanohole-filled (In)GaSb/AlGaSb quantum-dot samples (0 % In for B and C, 3 % In for A), and compares the fitted ES components with nextnano++ eight-band k·p calculations of an effective inverted-cone dot (34 nm wide, 31 nm high) whose two size parameters were set from the zero-field GS energy and ES-GS splitting of one sample. What holds: the sample parameters and zero-field spectra are consistent with each other and with the slopes of [13]; the calculation is described in a way that can be checked, and its lattice-mismatch and 4.4 meV/% In numbers recompute; at 9 T the fitted lowest ES component lies within about 0.5-2.5 meV of the strongest calculated transition in all three samples, and the p-like orbital splitting of about 25 meV is the cyclotron value for the GaSb electron mass. What does not: the comparison with the calculation is by eye, with no uncertainties on the fitted energies, and the upper (ascending) ES component matches only a cluster of weak transitions; and the abstract's claim that the findings "establish an experimentally constrained description of the electronic structure" is broader than the data allow, because the hole states and all In-content trends (calculated up to 12 % In, one sample measured at 3 %) are calculation only. The single most important reason is that the field dependence tests mainly the electron mass and the orbital assignment, not the confinement geometry or the hole structure.

**In plain language.** Tiny crystals ("quantum dots") emit light of a given colour, and the authors wanted to understand the higher-energy light they also emit. They measured how this light changes in a strong magnetic field and compared it with a computer model of the dot. The model reproduces the main trends in the field-induced shifts for the electrons, but the match is judged by eye, and what the model says about the holes (the positive charge carriers) and about adding indium could not be tested with these measurements.

## 2. What the paper establishes

- The sample set and zero-field spectra are consistent: GS energies of 832, 841 and 838 meV and ES envelopes 36-39 meV above (A-01, A-04), and consistent with the shifts per monolayer and per % In reported in [13]: from B, the slopes predict 833.0 and 838.2 meV against 832 and 838 measured (A-01).
- The field dependence of the ES envelope (a single GS band, an ES that develops structure with field) is correctly described (A-02), and at 6-9 T the three-component decomposition gives smooth, separated components (A-03, in its narrower form).
- The calculation is described in enough detail to follow, uses standard physics, and its reported numbers recompute: the lattice mismatches 0.24 % and -0.52 % follow from the lattice parameters in [13] (B-05); the GS redshift of 4.4 meV per % In (52.8 meV at 12 %) matches the -4.4 ± 0.3 meV/% measured in [13] (E-04, F-02); the 25 meV splitting of the p-like electron states is what the electron mass gives (26.7 meV for m* = 0.039 m0) (C-01, C-02); the 8-12 meV offset is of the size of the CI exciton correction in [13] (B-01).
- The GS and ES energies of Sample C select a family of effective geometries around 34 x 31 nm (roughly ±3 nm in width and a few nm in height, anti-correlated, from my rough reading of Fig. 4), and the width-versus-height dependence of the p-like and lz = 0 states is as described (B-02, B-06).
- At 9 T the lowest fitted ES component and the GS field shift agree with the calculation within a few meV in all three samples (D-01, in its narrower form), and the calculated In-content trends are as described as calculations: more HH character and larger gaps between hole levels and shells (E-01), and a hole density that moves into the QW at 12 % In in the idealized model (E-02).
- The paper states its own limits where they matter: the ascending branch is least precise, population effects prevent extracting diamagnetic coefficients and g-factors (F-07), and the geometry-dependence of the spill-out result is flagged.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The agreement with the calculation is qualitative and mostly tests the electron mass (D-01)

The claim that the calculations "reproduce the principal experimental dispersions" in all three samples rests on a visual overlay (Fig. 6) of fitted ES components and a dense cloud of calculated transitions (all with intensity above 1 eV). Read from the panels at 9 T sigma+ (±1 meV; readings in 00_extraction.md, section 3): the lowest fitted component lies 0.5, 2.0 and 2.4 meV above the strongest calculated transition in A, B and C; the middle component lies within 1-6 meV of a calculated transition depending on which is chosen; the upper component (A 880, B 889, C 890 meV) matches a cluster of weaker transitions, as the paper itself says ("least precise for the ascending branch"). The fitted bands are erratic below about 4 T (A-03). No residuals, uncertainties on the fitted energies or quantitative measure are given, and there is no baseline model. The orbital splitting that carries the comparison, hbar*omega_c = 26.7 meV at 9 T for m* = 0.039 m0, is set by the electron mass and is nearly independent of the geometry that B-02 says is constrained; the geometry-dependent parts (the zero-field ES position, which was fitted, and the weakly dispersing lz = 0 branch) are compared only qualitatively. The reading therefore supports "the lower and middle branches and the GS shift are reproduced within a few meV at high field, qualitatively for the upper branch". Related points at Minor: the outer fitted separation is 20.5, 21.7 and 25.0 meV (±1.5) in A, B and C, against a stated "approximately 25 meV" that is compared with electron levels, not transitions (D-03); the assignment of the ascending component to lz about +1 is not unique (D-02). Resolution: component energies with fit uncertainties compared quantitatively with the strongest calculated transitions, a Fock-Darwin baseline, and the range of geometries that preserve the agreement.

#### I-2: "Experimentally constrained description" goes beyond what the data test (D-04, F-01)

The data constrain the electron shell part of the model for dots with 0-3 % In: the geometry (a family around 34 x 31 nm, no range stated) and the electron orbital branches. The hole states (D-04) are a calculated manifold of 18 mixed levels within 10 meV; nothing in the magneto-PL spectra is attributed to them beyond the calculation, and the outside evidence [15] (opened in full) is single-dot absorption without a field that supports a dense hole spectrum but does not show a hole contribution here. The In-content results (E-01 to E-03, E-05) are calculated over 0-12 % In, with one In-containing sample (3 %, which differs from the others in thickness too) and a link to data only through the GS slope of [13]. The effective cone is 2.6 times taller than the AFM nanohole depth, which [14] equates with the dot height, and it carries the spill-out result (B-04); no sensitivity test of band offsets, deformation potentials or interface grading is shown. The abstract's "establish an experimentally constrained description of the electronic structure" (F-01) and "closely spaced and mixed hole states" as contributions to the measured dispersions (D-04) should be limited to the electron-shell structure; the hole and In-content results are predictions. Resolution: a measurement sensitive to the hole states (for example single-dot PL or PLE in a field) and a composition series measured in a field.

## 4. Minor and cosmetic points

- A-03: the three-component decomposition is shown at 6-9 T but is unstable below about 4 T, and "Two ES components were insufficient" is not shown (Minor).
- B-03: the plotted GS target band in Fig. 4a (849-853 meV) does not follow from the text (838 meV + 8 to 12 meV = 846-850 meV; it equals the Sample B GS energy plus 8 to 12 meV); the 34 x 31 nm GS lies near an edge of it (Minor).
- B-04: the 31 nm effective height against 12 nm AFM depth (volume 9.4e3 against 7.9e3 nm^3, a ratio of 1.2) is argued but not tested (Minor).
- C-03: no single dominant transition follows the rising lz about +1 branch, as the paper itself states (Minor).
- E-03: the reduced electron-hole overlap at high In is inferred but not computed (Minor).
- E-05: the piezoelectric origin of the growing p-state splitting is cited, not tested (Minor).
- F-05: the relaxation pathway through the dense hole manifold is a hypothesis; the paper's pointer to Fig. 4(b) for the hole spectrum is wrong (Fig. 4b shows ES-GS separations; Fig. 4d or 5b,c is meant) (Minor, with a Cosmetic error).
- F-06, F-11: the spin-preservation and g-factor-tuning statements are hedged hypotheses with no calculation or data (Unsupported, Minor).
- Cosmetic: the introduction (p. 1) contains two versions of the same two sentences, on the earlier modelling of GaSb/AlGaSb QDs [14] and on quasi-resonant spectroscopy [15] (the second pair is shorter and omits the HH-LH mixing remark); the Sample C QW thickness is 6.10 nm in Table I and 6.0 nm on p. 6; the AFM nanohole height is "12 nm" (depth) in Sec. II and "15 nm" in Sec. III B, citing different sources ([14] and [5]).
- Not stated: excitation power and spot size, any power dependence supporting the ES assignment, fit uncertainties, a data and code statement, and the material parameter values.

## 5. Concerns raised at intake

None: standard review (the intake question could not be asked because the run was automated).

## 6. References

Opened in full and compared with the paper's use: [13] (Peil et al., arXiv preprint, supports the 4.4 meV/% slope, the emission shifts and the size of the excitonic offset), [14] (Leguay et al., read from the arXiv version, supports the AFM numbers and the Gamma-L statement; its best-matching cone is 12 nm deep and 24 nm in diameter), [15] (Hakkarainen et al., read from arXiv v2, supports a dense hole spectrum in simulation and PLE of a single dot, and raises HH-LH mixing only as a possibility). Records of 33 references matched by the lookup script; no notice on any. Not opened: [5] and [24] (publisher pages blocked; E-05 rests on [24] only through a cited attribution), [19] (unpublished), and the background references. Of the benchmarks named in the checklist, Hogg et al. was opened in Phase 7 (it supports parameter uncertainties and considering alternative models, not a criterion for the number of components, so the statement attached to it was narrowed); Raymond et al., Sidor et al. and Vurgaftman et al. were not opened and are unverified judgement.

## 7. Methods

Magneto-PL is a standard technique described clearly, but excitation power, spot size and any power dependence are missing (Topic 1). The spectral decomposition shows raw spectra next to fits, which is sound, but has no uncertainties or model-selection criterion, and is unstable at low field (Topic 2). The k·p set-up is standard and its strain numbers agree with [13]'s lattice parameters; the parameter table and the L-valley question are missing (Topic 3). The effective geometry is fitted from two observables with a free offset and carries no range (Topic 4). The comparison tests the electron mass and orbital assignment more than the geometry (Topic 5). The sample set is internally consistent with [13] for 0-3 % In (Topic 6). No data, code or input files are available (Topic 8).

## 8. What would settle the open questions

1. (Smallest set for the Major findings) Fit uncertainties for every component and field, a quantitative comparison with the strongest calculated transitions and a Fock-Darwin baseline (I-1).
2. The accepted range of (width, height, offset) with its definition, and the calculation repeated with an AFM-based cone plus interface grading, to show which results move (I-1, I-2, B-04).
3. Power-dependent spectra at 0 T and at one high field, with spot size and power density (D-04, A-05).
4. A measurement sensitive to the hole states, and a composition series measured in a field (I-2).
5. Electron-hole overlap, oscillator strength and g-factors against In content from the calculation (E-03, F-11), and a calculation with piezoelectricity switched off (E-05).
6. A data deposit of spectra, fits and nextnano++ input files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: GS and ES energies constrain an effective geometry | established |
| D-01: calculations reproduce the principal dispersions in all three samples | established in part |
| D-04: closely spaced and mixed hole states contribute to the measured dispersions | established in part (as a calculated property) |
| E-01: more widely spaced, predominantly HH hole levels with In | established (as a calculation) |
| E-02: hole wavefunction may be drawn into the QW with In | established (as a calculation, hedged) |
| F-01: an experimentally constrained description of the electronic structure | established in part |
| F-08: importance of valence-band confinement for engineering | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Zero-field GS and ES positions | 1 | Supported | - | High |
| A-02 | Field evolution of GS and ES shapes | 1 | Supported | - | High |
| A-03 | Three ES components describe the series | 2 | Partially Supported | Minor | Medium |
| A-04 | Sample growth parameters | 1 | Supported | - | High |
| A-05 | Polarization method | 1 | Supported | - | Medium |
| B-01 | The 8-12 meV offset is consistent with excitonic corrections | 1 | Supported | - | Medium |
| B-02 | GS and ES energies constrain an effective geometry | 2 | Supported | - | Medium |
| B-03 | 34 nm x 31 nm is close to the centre of both ranges | 2 | Partially Supported | Minor | Medium |
| B-04 | Effective dimensions capture structural details | 2 | Partially Supported | Minor | Medium |
| B-05 | Lattice mismatch and strain values | 1 | Supported | - | High |
| B-06 | Width and height dependence of the p-like and lz = 0 states | 1 | Supported | - | High |
| C-01 | GS shifts by about 2 meV | 1 | Supported | - | High |
| C-02 | p-like states split by about 25 meV at 9 T | 1 | Supported | - | High |
| C-03 | Transitions follow their electron orbitals | 2 | Partially Supported | Minor | Medium |
| D-01 | The calculations reproduce the principal experimental dispersions | 2 | Partially Supported | Major | Medium |
| D-02 | Fitted components track the lz families | 2 | Partially Supported | Minor | Medium |
| D-03 | The splitting agrees in magnitude | 2 | Partially Supported | Minor | Medium |
| D-04 | Hole states contribute to the measured dispersions | 2 | Partially Supported | Major | Medium |
| E-01 | Hole levels more widely spaced and more HH-like with In | 2 | Supported | - | Medium |
| E-02 | Hole wavefunction drawn toward the QW with In | 2 | Supported | - | Medium |
| E-03 | Hole spill-out reduces overlap and weakens lateral confinement | 2 | Partially Supported | Minor | Medium |
| E-04 | GS redshift of 4.4 meV per % In | 1 | Supported | - | High |
| E-05 | Growing p-state splitting is a piezoelectric effect | 2 | Partially Supported | Minor | Medium |
| F-01 | An experimentally constrained description of the electronic structure | 2 | Partially Supported | Major | Medium |
| F-02 | Calculations reproduce the emission shifts [13] | 1 | Supported | - | High |
| F-03 | Sensitivity to geometry and Gamma-L competition [14] | 1 | Supported | - | High |
| F-04 | Closely spaced hole states in earlier spectroscopy [15] | 2 | Supported | - | Medium |
| F-05 | Closely spaced hole states provide a relaxation pathway | 2 | Partially Supported | Minor | Medium |
| F-06 | Larger hole spacing may favour spin preservation | 2 | Unsupported | Minor | Medium |
| F-07 | Population effects prevent extraction of diamagnetic coefficients and g-factors | 1 | Supported | - | High |
| F-08 | Importance of valence-band confinement for engineering | 1 | Supported | - | Medium |
| F-09 | Full electronic structure is essential for control beyond the emission wavelength | 1 | Supported | - | Medium |
| F-10 | High uniformity, low strain and single-photon telecom emission | 1 | Supported | - | Medium |
| F-11 | Routes to tune the magneto-optical properties | 1 | Unsupported | Minor | Medium |

Counts: 20 Supported, 12 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate. Severities: 3 Major, 11 Minor, 0 Critical.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [13] Peil et al., arXiv:2608.30628 (2026) | full text | confirmed |
| C-002 | [14] Leguay et al., Mater. Quantum Technol. 4, 015401 (2024), read as arXiv:2308.15418v1 | full text | confirmed |
| C-003 | [15] Hakkarainen et al., Mater. Quantum Technol. 6, 035001 (2026), read as arXiv:2404.06083v2 | full text | confirmed |
| C-004 | [5] Chellu et al., APL Mater. 9 (2021) | metadata | unverified |
| C-005 | [24] Schliwa et al., Phys. Rev. B 76, 205324 (2007) | metadata | unverified |
| C-006 | [16] Raymond et al., Phys. Rev. Lett. 92, 187402 (2004) (checklist benchmark) | metadata | unverified |
| C-007 | [18] Sidor et al., Phys. Rev. B 73, 155334 (2006) (checklist benchmark) | metadata | unverified |
| C-008 | Hogg, Bovy, Lang, arXiv:1008.4686 (2010) (checklist benchmark; statement narrowed) | full text | corrected |
| C-009 | Vurgaftman, Meyer, Ram-Mohan, J. Appl. Phys. 89, 5815 (2001) (checklist benchmark) | metadata | unverified |
| C-010 | JCGM 100:2008 (checklist cards) | metadata | unverified |
| C-011 | Wilkinson et al., Sci. Data 3, 160018 (2016) (checklist cards) | metadata | unverified |
| C-012 | [9] Michl et al., Adv. Quantum Technol. 6, 2300180 (2023) | metadata | unverified |
| C-013 | [10] Masson et al., ACS Nano 20, 2872 (2026) | metadata | unverified |
| C-014 | [27] Nemcsics et al., J. Cryst. Growth 335, 58 (2011) | metadata | unverified |
| C-015 | [28] Zhang et al., Nano Lett. 24, 10106 (2024) | metadata | unverified |
| C-016 | [29] Mlinar et al., Phys. Rev. B 75, 205308 (2007) | metadata | unverified |
| C-017 | [31] Warburton, Nat. Mater. 12, 483 (2013) | metadata | unverified |
| C-018 | [32] Lehner et al., Nano Lett. 23, 1409 (2023) | metadata | unverified |
| C-019 | [12] Schimpf et al., PRX Quantum 6, 040309 (2025) | metadata | unverified |
| C-020 | [33] Pryor, Flatte, Phys. Rev. Lett. 96, 026804 (2006) | metadata | unverified |
| C-021 | [34] Van Bree et al., Phys. Rev. B 93, 035311 (2016) | metadata | unverified |
| C-022 | [35] Jovanov et al., Phys. Rev. B 83, 161303 (2011) | metadata | unverified |
| C-023 | [36] Llorens et al., Phys. Rev. Applied 11, 044011 (2019) | metadata | unverified |
| C-024 | [21] Birner et al., IEEE Trans. Electron Devices 54, 2137 (2007) | metadata | unverified |
| C-025 | [23] Van Bree et al., arXiv:1111.5439 (2011) | metadata | unverified |
| C-026 | [17] Awirothananon et al., Phys. Rev. B 78, 235313 (2008) | metadata | unverified |
| C-027 | [30] Larsson et al., Phys. Rev. B 74, 245312 (2006) | metadata | unverified |
| C-028 | [22] nextnano++ documentation (web page) | none | unverified |
| C-029 | [19] Barbieri et al., in preparation (companion study) | none | unverified |

## Appendix C: Limits of this review

- [5] and [24] (publisher pages blocked) and the benchmark papers of the ad hoc checklist items (Raymond et al., Sidor et al., Vurgaftman et al.) were not opened; items P-22 to P-28 are marked unverified judgement, except that Hogg et al. was opened in Phase 7 and supports only part of what P-24 asks (05_methods.md, Topic 2). No verdict rests on them.
- The companion study [19] (same dataset) is unpublished and was not available.
- The paper cites [22] (nextnano++ documentation) which was not opened; the calculation was judged from the paper's description and its internal consistency, and was not repeated.
- Values read from figures carry the stated reading uncertainties (about ±1 meV per marker for Fig. 6, ±0.5 meV for Fig. 4, ±1.5 meV for Fig. 5a).
- No supplementary material is referred to in the main text and none was available.
- The geometry range (roughly ±3 nm in width, a few nm in height) is my rough reading of the slopes in Fig. 4 and is not a value from the paper; the height range depends on which ES branches are required to lie in the target band (B-02).
- A review of this kind cannot assess the fit quality from the figures alone; the raw spectra were not available.
