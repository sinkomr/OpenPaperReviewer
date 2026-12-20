# Review of "Interplay of spin-lattice and electronic coupling far above Neel ordering in 2D antiferromagnetic CrPS4 and its interface manifestation"

| | |
|---|---|
| Paper | arXiv:2609.11203, version v2 (15 September 2026) |
| Notices on the paper | none found on the arXiv listing (https://arxiv.org/abs/2609.11203v2), opened 2026-12-20 |
| Review | standard; 2026-12-20 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that in the layered antiferromagnet CrPS4 (TN ≈ 38 K) a set of Raman phonon anomalies appears below a temperature T* ≈ 120 K, and argues that short-range spin correlations distort the CrS6 octahedra, that this produces spin–phonon coupling and stronger electron–phonon coupling, and that the effect is transmitted to an adjacent In2Se3 flake. The phonon anomalies in bulk CrPS4 are real: several modes soften or flatten below about 100–120 K in a way no baseline choice can create, and their temperature dependence follows the short-range intrachain correlations measured independently by neutron scattering. The rest does not hold as written. The heterostructure result fails on the paper's own figures: at and below T* the In2Se3 linewidths in the heterostructure agree with those of the isolated-flake control within error bars, as do the low-temperature frequencies of two of the three modes, and the reported anomaly is a difference between two differently placed baselines. The electron–phonon result fails because the "Huang–Rhys factor" compares different fit components above and below 150 K, and because the work the paper cites for its PL assignment already explains the change by a switch of emitting state. The local distortion, the causal chain and a single T* are not shown; the temperature called T* ranges from 110 to 170 K across the figures.

**In plain language.** The authors cooled a magnetic crystal and watched how its atoms vibrate. Well above the temperature where the magnetism orders, some vibrations change in an unusual way, and that part of the paper stands up and fits what other groups have measured with neutrons. The paper then claims that the same effect leaks into a second material laid on top, and that it changes how electrons couple to vibrations. Those two claims are not supported: at the temperatures where the effect is claimed, the second material behaves the same with and without the magnet underneath once the two data sets are compared directly, and the optical change has a known, simpler explanation.

## 2. What the paper establishes

- **Sample identity and quality, as far as characterised (A-01, A-02, A-03, A-04).** The lattice parameters quoted are those of the cited diffraction study; the XRD peak positions match the (00l) angles recomputed for 10 keV; STEM and EDS show an ordered, compositionally uniform crystal in the regions imaged.
- **The Néel transition (A-05, A-08).** The susceptibility maximum at 38 ± 2 K agrees with three sources opened in this run, and the anomaly is reduced at 2 T. Susceptibility above TN is the same at 100 Oe and 2 T, which rules out a ferromagnetic impurity (Topic 3).
- **Phonon anomalies above TN in bulk CrPS4 (B-01, B-02, B-03).** Nineteen modes are followed from 4 to 300 K with the raw spectra shown. B1, B2 and B3 soften on cooling below about 100 K; B4, A4, B5 and A10 flatten; A3 changes slope and hardens by 3.8 cm⁻¹ relative to its baseline; A8 and A9 change only at TN. Because a softening on cooling cannot come from any anharmonic baseline, and because neighbouring modes behave differently in the same spectra, these observations do not depend on the fitting and are not a calibration drift. The onset is located to about 100–140 K.
- **A3 shows the largest anomaly (B-10).** Its departure (3.8 cm⁻¹) exceeds that of the next mode, the unassigned A11 (about 2.2 cm⁻¹), and is at least five times that of all others.
- **Short-range correlations persist above TN (B-12, B-13).** This is established by the neutron work the paper cites [C-001], and the Raman departures follow the same temperature dependence (about half their low-temperature size at 50 K, vanishing near 100 K). The paper could have made this comparison quantitatively; it supports the reading of the anomalies as related to spin correlations.
- **Transport and PL observations as such (C-01, C-02, D-02).** The resistance rises on cooling with a plateau near 115–150 K and saturates below 45 K in the one sweep shown; vibronic sub-peaks appear in the PL below about 150 K, as reported before. The photocurrent figure reproduces from the supplementary I–V curves (C-06).
- **The heterostructure control measurement (E-01, E-03, E-05).** Measuring isolated In2Se3 on the same flake in the same cool-down is the right design, and its frequencies follow a smooth curve from 10 to 250 K.

Partially supported with only minor qualifications: the Curie–Weiss departure near 100–150 K (A-06, A-07), the stated baseline model (B-04), the mode pattern of Fig. 2 (B-05), linewidth departures (B-07), the coupling constants (B-09), two statements about cited work (B-14, B-15), the photocurrent anomalies (C-06), the PL assignment (D-01), the vibronic spacing (D-03) and the In2Se3 mode assignments (E-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The heterostructure does not differ from its control (E-04, E-06, E-07, E-08, E-09)

The interface claim is that In2Se3 phonons show anomalies at TN and T* of CrPS4 in the heterostructure and not in isolated In2Se3. Digitising the paper's Figs. 7 and 8 shows that at and below those temperatures the data of the two regions agree; the differences that do exist between the regions are smooth in temperature.

- Linewidths (E-07, Contradicted). For the 104 cm⁻¹ mode the heterostructure-minus-isolated difference averages +0.05 cm⁻¹ with standard deviation 0.07 cm⁻¹, both at eight temperatures from 10 to 130 K and at all fifteen from 10 to 290 K; for the 90 cm⁻¹ mode from 40 to 110 K it is +0.11 ± 0.23 cm⁻¹. The error bars are ±0.05–0.3 cm⁻¹. Above 150 K the 90 cm⁻¹ mode is broader in the heterostructure, which is a difference at high temperature and not an onset at T*. What produces the contrast is the fitted curve: in the control it flattens at 2.0 and 1.13 cm⁻¹ and passes through the low-temperature points; in the heterostructure it runs down to 1.2 and 0.87 cm⁻¹ and lies below every point under 110 K. For the 104 cm⁻¹ mode the same data are thus shown with an anomaly in one panel and without one in the other. Fit ranges and parameters are not reported.
- Frequencies (E-06, Unsupported). Below TN the heterostructure points lie 0–0.1 cm⁻¹ from their curves for two modes, no more than at 90 or 130 K, and for the third they lie about 0.2 cm⁻¹ below the curve at nearly all temperatures up to 290 K. The low-temperature frequencies of two of the three modes agree between the regions to 0.05 cm⁻¹ in the mean. The regions differ only smoothly: a smaller temperature slope for those two modes and a constant offset for the third.
- Room-temperature shift (E-04, Unsupported). The 0.3 cm⁻¹ shift offered as proof of coupling comes from one pair of spots, vanishes at low temperature for the two modes the paper quotes, and equals what a 45–60 K temperature difference between the spots would give. The third mode is offset by 0.2–0.6 cm⁻¹ at all temperatures, which one pair of spots cannot attribute to the interface.
- Consequently the proximity interpretation (E-08) and the novelty built on it (E-09) have nothing to explain. One flake pair and one spot were measured, and the In2Se3 flake is about 96 nm thick (Topic 6).

What would resolve it: both data sets on common axes with one baseline procedure and residuals with error bars; repetition on a second heterostructure; a thickness series including few-layer In2Se3; a laser-power series.

#### I-2: The Huang–Rhys step is not a change in electron–phonon coupling (D-05, D-06, D-07)

The abstract's statement that electron–phonon coupling strengthens around T* rests on a step in S between 170 and 140 K (Fig. 5f).

- S is not one quantity across the step (D-05). At 120 K the fit has four or more Gaussians 29 meV apart; at 300 K, the only high-temperature fit shown, it has two Gaussians 87 ± 6 meV apart, three times the vibronic spacing, and their ratio matches the plotted S. The spectra are cut at 1000 nm, where the 300 K band is still at about 40% of its maximum, with no response correction described.
- A documented alternative is not excluded (D-06). Kim et al., which the paper cites for its assignment, show that the structured band is ²E phosphorescence, "dominant below 100 K", and that it is replaced by ⁴T₂ fluorescence on warming through thermally activated reverse intersystem crossing, becoming "negligible above 150 K" [C-003]. That explains the loss of vibronic structure at the temperature of the step without any change in coupling. The paper's Introduction cites the same work for this crossover but the analysis does not consider it.
- The proposed mechanism has no structural measurement behind it (D-07). A rise of S from about 0.25 to 0.8 needs the excited-state displacement to grow by a factor 1.8 within 30 K (roughly from 0.02 to 0.035 Å in Cr–S bond-length offset), while the paper measures no bond length and reports no symmetry change and only "subtle" XAS differences.

The observation that vibronic sub-peaks emerge below about 150 K stands (D-02) and was already in the literature. What would resolve it: lifetime-resolved PL to 1.0 eV separating the two emitting states, and S of the phosphorescence band alone from one fit model.

### 3.2 Major

#### I-3: Spin–phonon coupling is plausible but not separated from the lattice anomaly, and the causal chain is untested (B-11, B-16, F-01, F-02)

The phonon anomalies are consistent with spin–phonon coupling: they scale with neutron-measured intrachain correlations [C-001] (B-11). But the paper applies no magnetic field and measures no lattice parameter, while the diffraction study it cites finds a b-axis minimum at 140 K and concludes that Raman shifts above TN are "primarily of structural origin" [C-002]. The two contributions are not separated, and the coupling constants assume the whole departure is exchange-driven. Beyond that, the abstract's chain (correlations induce distortions, distortions cause the spin–phonon coupling, which enhances electron–phonon coupling) has no link tested by a measurement that varies one quantity and observes another (B-16, F-02); the last link fails under I-2. A single "state" bounded by T* is not shown: the Introduction defines T* as "around 120-140 K", it is drawn at 120 K (Raman), 135 K (resistance), 150 K (photocurrent), 140–170 K (S) and 110 K (Fig. 8), and no thermodynamic measurement is reported (F-01, Topic 7). What stands is a spin–lattice crossover regime below about 100–120 K. What would resolve it: Raman in a magnetic field between 50 and 150 K; lattice parameters on these crystals and the quasi-harmonic shift they imply; specific heat or dilatometry.

#### I-4: No measurement shows a local distortion of the CrS6 octahedra (B-06, B-08, D-09)

Three supports are offered. The mode selectivity holds only for the largest anomalies (A3, A6 and B3, with the unassigned A11): in the paper's own Fig. S5 the P–S modes A4, B5 and A10 leave their baselines near 100 K by 0.17–0.3 cm⁻¹, as much as the Cr-related B1, B2 and B4, while the Cr–S modes A2, A5, B6, A7 and B7 do not (B-06). The XAS comparison is two spectra that differ by about the noise ripple, one of them at an assumed, unmeasured temperature (D-09). The b-axis anomaly of the cited diffraction work is an average-lattice result that its authors attribute to magnetostriction, lattice dynamics or crystal-field effects, not to a local rearrangement [C-002] (B-08, B-14). A lattice anomaly near T* is therefore established by the literature; a local octahedral distortion is not. What would resolve it: temperature-dependent single-crystal refinement, pair-distribution analysis or EXAFS giving Cr–S distances and angles between 40 and 200 K, and an all-mode table with calculated eigenvector weights.

#### I-5: The transport and photocurrent features are not tied to T* or shown to be intrinsic (C-04, C-05, C-07)

The resistance changes by a factor 3.0 between 270 and 175 K, where the activation energy of the cited transport study (0.166 eV) implies a factor 48 [C-004]; it saturates at 13.6 MΩ below 45 K; and the two-probe I–V curves are non-linear at all temperatures (C-03, Topic 4). The plateau near 135 K and the photocurrent maximum near 150–200 K come from one device each, with no warming sweep and no photocurrent point between 100 and 150 K (C-05). The mechanisms proposed, modified hopping and a modified electronic environment due to octahedral distortion, are asserted without an estimate or test and rest on the distortion of I-4 (C-04, C-07); the known excited-state crossover at 100–150 K [C-003] is an unexcluded electronic explanation for the photoresponse. What would resolve it: a second device with ohmic contacts, cooling and warming, an Arrhenius plot, and a 5–10 K grid from 80 to 180 K.

## 4. Minor and cosmetic points

Minor:

- **Susceptibility scale and Curie–Weiss fit (A-06, A-07).** No fit range, Weiss temperature or moment is given. The plotted scale implies C = 0.11 emu K mol⁻¹ (μeff = 0.94 μB), about 17 times below the spin-only value and below the 4.1–4.2 emu K mol⁻¹ of earlier work [C-004]; a mass or unit normalisation should be checked. The departure from the line is gradual, so T* from this figure is uncertain by about ±20 K.
- **Baselines (B-04).** For B1 the red curve needs ω ≈ 1360 cm⁻¹ in Eq. 1, sixteen times the mode frequency, while the linewidth curve of the same mode corresponds to ω ≈ 86 cm⁻¹ plus a constant absent from Eq. 2. Fit parameters and ranges should be tabulated. For B1 the 4 K deviation changes from −0.31 to −0.47 cm⁻¹ with ω fixed.
- **Coupling constants (B-09).** No units or uncertainties; the fits of Fig. S6 reach zero near 100 K (50 K for A8, A9) although Eq. 3 contains TN.
- **Linewidths below the stated resolution (B-07).** Widths of 0.56–1.2 cm⁻¹ against a stated ~1 cm⁻¹ resolution need the instrument function.
- **Selection of modes (B-05).** Fig. 2 shows six of nineteen modes; the pattern described holds for those six.
- **Statements about cited work (B-14, B-15, D-01, D-08, E-02).** Ref. [29] gives the b minimum at 140 K and does not describe a local rearrangement; refs. [29] and [31] already address the anomalies called "unaddressed"; the ²E assignment holds below about 100 K; ref. [30] could not be read beyond its abstract, so the statement that it shows an enhancement of S is unchecked; the 26 cm⁻¹ In2Se3 mode is not in the preprint of ref. [58].
- **Vibronic spacing and mode (D-03, D-04).** The 40 K panel gives 32 ± 2 meV, as in earlier work, not 29 meV; within ±3 meV the spacing fits A4, B4, B5 and A5, and the earlier work assigned the progression to the mode near 256 cm⁻¹.
- **Low-temperature resistance (C-03).** The saturation below 45 K is attributed to reduced spin scattering without magnetoresistance or a check of instrumental limits.
- **Photocurrent grid (C-06).** Twelve temperatures; the curve drawn is a spline.
- **Outlook (F-03).** Not testable as written.
- **Missing methods.** No PL methods paragraph; laser power for the heterostructure not given; the sample temperature in the low-temperature XAS not measured; no data availability statement (Topics 5, 6, 9).

Cosmetic:

- TN is "~38K" in the abstract and "~40 K" in the text and captions; B4 is 231 cm⁻¹ in Table S1 and 234 cm⁻¹ in the Discussion.
- The STEM methods paragraph names In2Se3 flakes where CrPS4 was imaged.
- "vibrionic" (abstract), "Budnaik" (p. 2), "(00C) reflection" (p. 4), "Figure S(3)" (p. 15); a stray "[45,46]" after a full stop (p. 5); an empty citation bracket for ref. 62 (p. 15).
- Fig. S6 legends read "anharmonic fit-exp. data" while the plotted sign is data minus fit; the Fig. 7 caption calls the markers squares and the line red where the text says spheres and pink.
- Ref. [7] is printed with authors that do not match the record of that title, journal and pages [C-010]; ref. [27] is cited for "magnetic structure and associated spin-phonon coupling" but is a photoluminescence study [C-009]; ref. [60] is printed with a title differing from the arXiv record [C-014].

## 5. Concerns raised at intake

None. This is a standard review; the intake question was not asked because the run was automated.

## 6. References

All 62 reference records were checked; 61 match and one ([7]) has the wrong authors. No retraction or correction notice was found. Six references were examined in depth:

- **[59] Baral et al. (full text): supports.** Ferromagnetic intrachain correlations persist to 100 K. It strengthens B-11 and B-12 and contains no structural anomaly at 100–140 K.
- **[29] Fąs et al. (full text, preprint): supports in part.** It reports the lattice parameters and the b-axis anomaly (minimum at 140 K), but not a local rearrangement, and it attributes Raman shifts above TN mainly to structure.
- **[31] Kim et al. (full text, preprint): supports in part.** It supports the PL assignment at low temperature and documents the phosphorescence-to-fluorescence crossover that is the unexcluded alternative under I-2; it gives ~32 meV and a different mode for the progression.
- **[52] Pei et al. (full text, preprint): supports in part.** It supports the sign of dR/dT; its activation energy is far larger than the temperature dependence in Fig. 4(a).
- **[45] Balkanski et al. (abstract): supports in part.** The abstract confirms an anharmonic-decay treatment of phonon frequency and width; the explicit expressions could not be compared.
- **[30] Budniak et al. (abstract): could not access.** The abstract does not settle what the paper attributes to it.

Other sources read as abstracts for single statements: [24], [27], [28], [43], [55], [60], and the record behind [7]; [58] was read in full as a preprint.

## 7. Methods

- **Raman on bulk CrPS4 (Topics 1, 2).** Sound: raw spectra shown, dense grid below 100 K, anomalies that are baseline-independent and mode-specific, thermometry confirmed by the TN feature. Gaps: baselines that are not the stated model, unreported parameters, no lattice subtraction, no field, widths below the stated resolution.
- **Magnetometry (Topic 3).** Sound: two fields excluding an impurity. Gaps: no fit parameters; a susceptibility scale that implies an implausibly small moment.
- **Transport and photoconductivity (Topic 4).** The photocurrent bookkeeping reproduces. Gaps: the resistance is not shown to be intrinsic; single sweeps and a coarse grid.
- **PL (Topic 5).** Raw spectra shown. Gaps: no methods paragraph, truncated detection range, a fit model that changes with temperature.
- **Heterostructure (Topic 6).** The control is the right one. Gap: its baseline passes through the low-temperature points while the sample's lies below them, and no fit range is reported for either.
- **Consistency and statistics (Topics 7, 8).** T* spans 110–170 K across probes; one sample per measurement; no uncertainties on derived quantities. The scatter of every data set is in keeping with its error bars and no panel duplicates another.
- **Availability (Topic 9).** No data or code statement; several checks here required digitising figures.

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the Critical findings.

1. **Heterostructure and control on common axes (I-1).** Replot Figs. 7 and 8 with one baseline procedure and residuals with error bars; repeat on a second heterostructure and on few-layer In2Se3; add a laser-power series.
2. **Lifetime-resolved PL to 1.0 eV (I-2).** Separate phosphorescence from fluorescence and follow S of the phosphorescence band alone, with one fit model and response-corrected spectra.
3. **Raman in a magnetic field, 50–150 K, with lattice parameters on the same crystals (I-3).** This separates spin–phonon coupling from the quasi-harmonic effect of the b-axis anomaly.
4. **A local structural probe against temperature (I-4).** Single-crystal refinement, pair-distribution analysis or EXAFS from 40 to 200 K; an all-mode table of deviations with calculated eigenvectors.
5. **A thermodynamic measurement and a common fine temperature grid (I-3).** Specific heat or dilatometry, and T* with an uncertainty from each probe.
6. **Transport on a second device (I-5).** Ohmic contacts, cooling and warming, Arrhenius analysis, magnetoresistance across TN.
7. **Reporting.** Fit parameters and ranges for Eq. 1–3 and the Curie–Weiss fit; the sample mass; the instrument function; a PL methods paragraph; the peak-fit tables.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: a short-range-correlation-driven, intercoupled spin–phonon–electronic state above TN is identified | established in part |
| B-11: onset of spin–phonon coupling at T* ~ 120 K | established in part |
| B-08: an isostructural (local) distortion of the CrS6 octahedra around T* | established in part |
| B-12: short-range magnetic correlations persist well above TN | established |
| D-06: the vibronic progression suggests stronger electron–phonon coupling around T* | not established |
| C-05: transport and optoelectronic response change significantly at T* | established in part |
| F-02: spin–phonon coupling originates from distortions induced by correlations, which enhance electron–phonon coupling | established in part |
| E-06: In2Se3 frequencies deviate from the fit at TN in the heterostructure | not established |
| E-07: In2Se3 linewidths deviate from T* in the heterostructure and not in the isolated flake | contradicted |
| E-08: the In2Se3 anomalies are a proximity effect of the CrPS4 magnetic anomalies | not established |

For F-01, B-11, B-08, C-05 and F-02, "in part" means the narrower statement given in the claim's block: a spin–lattice crossover below about 100–120 K consistent with spin–phonon coupling; a lattice anomaly known from the literature but no local distortion; single-device features between 100 and 200 K; and a co-occurrence, not a causal chain.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Structure and lattice parameters as in [29] | 1 | Supported | none | High |
| A-02 | STEM shows an ordered structure | 1 | Supported | none | Medium |
| A-03 | XRD shows only (00l) reflections | 1 | Supported | none | High |
| A-04 | EDS shows uniform Cr, P, S | 1 | Supported | none | Medium |
| A-05 | Antiferromagnetic transition near 40 K | 1 | Supported | none | High |
| A-06 | Curie–Weiss deviation onset at T* ~ 120 K | 2 | Partially Supported | Minor | Medium |
| A-07 | The deviation indicates onset of short-range order | 2 | Partially Supported | Minor | Medium |
| A-08 | Cusp at TN suppressed at 2 T | 1 | Supported | none | High |
| B-01 | Nineteen Raman-active modes | 1 | Supported | none | Medium |
| B-02 | No extra peak, no structural transition | 1 | Supported | none | High |
| B-03 | Deviation below ~130 K and change at TN | 2 | Supported | none | Medium |
| B-04 | Baseline is the three-phonon model | 1 | Partially Supported | Minor | High |
| B-05 | CrS6 modes deviate at T*, PS4 modes at TN | 2 | Partially Supported | Minor | High |
| B-06 | Only CrS6 modes change strongly at T* | 2 | Partially Supported | Major | Medium |
| B-07 | Linewidths of CrS6 modes deviate at T* | 2 | Partially Supported | Minor | Medium |
| B-08 | Isostructural distortion of CrS6 around T* | 2 | Partially Supported | Major | Medium |
| B-09 | Spin–phonon coupling constants of Table 1 | 2 | Partially Supported | Minor | High |
| B-10 | A3 has the largest coupling constant | 2 | Supported | none | Medium |
| B-11 | Onset of spin–phonon coupling at T* | 2 | Partially Supported | Major | Medium |
| B-12 | Short-range correlations persist above TN | 2 | Supported | none | Medium |
| B-13 | Ref. [59] shows intrachain correlations above TN | 1 | Supported | none | High |
| B-14 | Ref. [29]: b anomaly suggests local rearrangement | 1 | Partially Supported | Minor | High |
| B-15 | Anomalies near 120–140 K remain unaddressed | 1 | Partially Supported | Minor | Medium |
| B-16 | Octahedral distortion coupled to the correlations | 2 | Unsupported | Major | Medium |
| C-01 | Resistance rises on cooling | 1 | Supported | none | High |
| C-02 | Two features in R(T), near T* and at TN | 2 | Supported | none | Medium |
| C-03 | Reduced spin scattering flattens R below TN | 2 | Unsupported | Minor | Medium |
| C-04 | Distortion changes hopping and transport | 2 | Unsupported | Major | Medium |
| C-05 | Transport and optoelectronic response change at T* | 2 | Partially Supported | Major | Medium |
| C-06 | Photoconductivity anomalies across T* and TN | 2 | Partially Supported | Minor | Medium |
| C-07 | Photocurrent drop due to octahedral distortion | 2 | Unsupported | Major | Medium |
| D-01 | PL arises from ²E → ⁴A₂ | 1 | Partially Supported | Minor | High |
| D-02 | Sub-peaks enhanced below 150 K | 1 | Supported | none | High |
| D-03 | Vibronic spacing 29 meV | 2 | Partially Supported | Minor | Medium |
| D-04 | B4 mode mediates the progression | 2 | Unsupported | Minor | Medium |
| D-05 | S rises suddenly at T* | 2 | Partially Supported | Major | High |
| D-06 | Progression suggests stronger e–ph coupling at T* | 2 | Unsupported | Critical | High |
| D-07 | PL changes follow from octahedral distortion | 2 | Unsupported | Major | Medium |
| D-08 | Ref. [30] showed a similar enhancement of S | 1 | Cannot Evaluate | Minor | Low |
| D-09 | XAS confirms local CrS6 distortion | 2 | Unsupported | Major | Medium |
| E-01 | Flake thicknesses 42 and 96 nm | 1 | Supported | none | Medium |
| E-02 | In2Se3 mode assignments | 1 | Partially Supported | Minor | Medium |
| E-03 | Room-temperature positions differ by 0.3 cm⁻¹ | 1 | Supported | none | High |
| E-04 | The shift establishes interlayer coupling | 2 | Unsupported | Major | Medium |
| E-05 | No frequency anomaly in isolated In2Se3 | 1 | Supported | none | High |
| E-06 | Heterostructure frequencies deviate at TN | 2 | Unsupported | Critical | High |
| E-07 | Heterostructure linewidths deviate from T*, control does not | 2 | Contradicted | Critical | High |
| E-08 | Anomalies are a proximity effect of CrPS4 | 2 | Unsupported | Critical | High |
| E-09 | Unique study of distortion affecting adjacent layer | 2 | Unsupported | Major | High |
| F-01 | Correlation-driven spin–phonon–electronic state identified | 2 | Partially Supported | Major | Medium |
| F-02 | Causal chain: correlations, distortions, e–ph coupling | 2 | Partially Supported | Major | Medium |
| F-03 | Promising strategy for multifunctional materials | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Baral et al., arXiv:2605.16541 (2026); paper's ref. [59] | full_text | confirmed |
| C-002 | Fąs et al., Adv. Opt. Mater. 13 (2025), read as arXiv:2407.17912; ref. [29] | full_text | confirmed |
| C-003 | Kim et al., ACS Nano 16, 16385 (2022), read as arXiv:2206.04194; ref. [31] | full_text | confirmed |
| C-004 | Pei et al., J. Appl. Phys. 119, 043902 (2016), read as arXiv:1602.08174; ref. [52] | full_text | confirmed |
| C-005 | Budniak et al., Small 16, 1905924 (2020); ref. [30] | abstract | confirmed |
| C-006 | Pandey et al., ACS Appl. Mater. Interfaces 18, 19797 (2026); ref. [28] | abstract | confirmed |
| C-007 | Balkanski, Wallis and Haro, Phys. Rev. B 28, 1928 (1983); ref. [45] | abstract | confirmed |
| C-008 | Jangra et al., ACS Appl. Mater. Interfaces 17, 22903 (2025), read as arXiv:2409.17570; ref. [58] | full_text | confirmed |
| C-009 | Gu et al., ACS Nano 14, 1003 (2020); ref. [27] | abstract | confirmed |
| C-010 | Fang et al., Science Bulletin 60, 156 (2015); the record behind ref. [7] | abstract | confirmed |
| C-011 | Peng et al., Adv. Mater. 32, 2001200 (2020); ref. [24] | abstract | confirmed |
| C-012 | Li et al., ACS Omega 10, 31179 (2025); ref. [43] | abstract | confirmed |
| C-013 | Riesner et al., J. Chem. Phys. 156 (2022); ref. [55] | abstract | confirmed |
| C-014 | Buccoliero et al., arXiv:2602.16083 (2026); ref. [60] | abstract | confirmed |

"Confirmed" means the source was opened at the access level shown and supports the statement this review attaches to it. For C-005 that statement is only what its abstract contains; what the paper attributes to ref. [30] remains unchecked (D-08).

## Appendix C: Limits of this review

- **References not read in full.** Ref. [30] (Budniak et al.) was reachable only as an abstract, so D-08 could not be evaluated and one part of B-15 is unchecked. Refs. [45], [28], [24], [27], [43], [55] and [60] were read as abstracts only; the mode assignments of Table S1 (from [28]) and the forms of Eq. 1–3 (from [45], [49], [50]) were not compared with their sources. Refs. [49] and [50] were not opened beyond their records. Refs. [29], [31], [52] and [58] were read as authors' preprints, which may differ from the journal versions.
- **Values read from figures.** No numerical data accompany the paper. Quantities used here were read from panels rendered at 300–400 dpi or digitised from the embedded images, with the uncertainties stated; a few overlapping low-temperature markers in Figs. 7 and 8 were read as one point.
- **Not checked.** Priority of the interface result in the wider literature; the symmetry analysis of which modes may form a vibronic progression; the physical plausibility of the room-temperature laser heating suggested as one alternative under E-04, for which the laser power is not given.
- **Supplementary material.** Complete: it is part of the PDF.
- **No human has checked this review.**
