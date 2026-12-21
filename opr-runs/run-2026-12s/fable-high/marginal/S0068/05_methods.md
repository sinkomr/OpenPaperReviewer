# Phase 5: Methods deep-dive

Eight topics. Citation ids are those of the citations table.

## Topic 1: Zero-field state and the definition of the transition

**What the paper does.** It measures Rsq(T) to 0.3–0.4 K (Figs. 1, 2(a,c), 4(a,e)) and calls the field-driven change a superconductor–insulator or superconductor–metal transition (pp. 6, 10, 11, 13). The zero-field resistance at 0.4 K is about 0.15 kΩ (13 nm, Fig. 2(a)), 1.0 kΩ (13 nm, Fig. 2(c)), 2.7 kΩ (12 nm) and 21 kΩ (11 nm). No curve is shown on a logarithmic scale, and no Tc value is quoted.

**What standard practice requires.** A zero-resistance state within resolution in zero field before a field-tuned superconductor-to-X transition is analysed, as in the work this paper follows [C-001]; or a residual resistance shown to be intrinsic.

**Assessment.** Gap. The films analysed are resistive at the lowest temperature, and the 11 nm film loses only 17 % of its resistance. The paper states the 11 nm saturation (p. 11) but its conclusions go on to call the film's behaviour a transition out of a superconductor.

**Claims affected.** B-02, B-07, B-08, C-05, D-06, D-07.

**What would close it.** Zero-field curves on a logarithmic scale to the lowest temperature, at several currents, with filtered lines.

## Topic 2: Excitation, heating, filtering and thermometry

**What the paper does.** "The dc transport measurements were performed using standard four-probe method with a Keithley 2400 sourcemeter" in a cryogen-free system reaching 300 mK and 9 T (p. 14). The current, the Hall-bar dimensions, filtering, current reversal, the thermometer, its field correction and the temperature stability during sweeps are not given.

**What standard practice requires.** These are needed wherever a conclusion rests on resistance that stops falling at low temperature: such saturation has been removed in other thin films by filtering, and is produced by Joule heating [C-005]; the paper's own Ref. 27 notes that filters are used for this reason [C-003].

An order-of-magnitude estimate shows why the current matters. With electron-phonon cooling P = ΣV(Te⁵ − Tph⁵) [C-007], a film of sheet resistance Rsq, thickness t and width W carrying current I has Te⁵ = Tph⁵ + (I/W)² Rsq/(Σt). For Rsq = 15 kΩ, t = 12 nm and a bath at 0.4 K:

| I/W (µA per mm) | Te (K), Σ = 0.2 × 10⁹ | Te (K), Σ = 1 × 10⁹ | Te (K), Σ = 2.4 × 10⁹ W m⁻³ K⁻⁵ |
|---|---|---|---|
| 0.3 | 0.40 | 0.40 | 0.40 |
| 1 | 0.44 | 0.41 | 0.40 |
| 3 | 0.58 | 0.46 | 0.43 |
| 10 | 0.91 | 0.67 | 0.57 |
| 30 | 1.41 | 1.03 | 0.86 |
| 100 | 2.29 | 1.66 | 1.39 |

The estimate assumes the T⁵ law of clean metals, Σ within the range tabulated for elemental metals, uniform dissipation and a substrate at the bath temperature. The result scales as (I/W)^0.4 at high power, so it is insensitive to Σ and sensitive mainly to the current density. Below about 1 µA per mm heating is negligible; above about 10 µA per mm the electrons would sit at 0.6–0.9 K when the thermometer reads 0.4 K, which is the range where the isotherms of Figs. 2(d) and 4(b) stop changing.

**Assessment.** Gap: not enough is stated to tell whether the low-temperature saturation and upturn are intrinsic.

**Claims affected.** B-06, B-07, B-08, C-02, C-05, D-03.

**What would close it.** The current and bar width; R(T) below 1.5 K at two currents a decade apart; a statement of line filtering; the thermometer type and its magnetoresistance correction.

## Topic 3: Sample identity, thickness and reproducibility

**What the paper does.** Thickness is from a stylus profilometer and is quoted in 1 nm steps without uncertainty (p. 14). One data set is shown per thickness and configuration. The zero-field curves of nominally the same film differ between figures: 13 nm reads about 9.3 kΩ (Fig. 1(a)), 10.7 kΩ (Fig. 2(a)) and 14.8 kΩ (Fig. 2(c)) near 12 K; 12 nm reads 17.0 kΩ (Fig. 1(b)) and 20.4 kΩ (Fig. 4(a)). The 11 nm film agrees between Fig. 1(a) and Fig. 4(e) (24.3 kΩ at 12 K in both).

**What standard practice requires.** The number of films, which film each figure shows, the thickness uncertainty, and the same zero-field curve wherever the same film appears (C-CONSISTENCY).

**Assessment.** Gap. Differences of 15–60 % in the zero-field resistance are as large as the difference between adjacent nominal thicknesses, so nominal thickness does not identify the state of a film, and comparisons across orientation (B-03) or thickness (D-08) are confounded.

**Claims affected.** A-04, B-03, D-04, D-08.

**What would close it.** A table of samples with sheet resistance at a fixed temperature, and the orientation comparison repeated on one sample in one cooldown.

## Topic 4: Field orientation and field calibration

**What the paper does.** "Parallel" and "perpendicular" are defined relative to the transport current (p. 6), not the film plane. Fields from 2.5 mT to 9 T are applied with a 9 T magnet; for the 11 nm film the analysis rests on fields of 1–14 mT (Fig. 4(e–h)). How those fields were set or verified is not stated.

**What standard practice requires.** The field direction relative to the film plane, since orbital effects in a film depend on it (Ref. 32 of the paper defines it so [C-006]). For mT fields in a high-field superconducting magnet, a statement of how remanent field was handled; this last point is unverified judgement, as no source for the size of remanent fields was opened in this run.

**Assessment.** Gap in description. If "perpendicular" is in the plane, the 13 nm comparison is between two in-plane directions and the vortex-lattice picture of Fig. 5(b) would not apply.

**Claims affected.** B-03, D-06, D-07, C-06.

**What would close it.** The geometry stated, and the field at the sample measured for the mT data.

## Topic 5: Crossing points and the "phase boundary"

**What the paper does.** It marks the crossings of adjacent Rsq(B) isotherms and plots their fields against temperature as a phase boundary (Figs. 3(a), 4(c), 4(g)). No uncertainty is attached. The temperature assigned to each crossing appears to be that of the colder isotherm of the pair (inferred from the plotted positions; the paper does not say).

**What standard practice requires.** The same construction is used in the work followed [C-001], where it is checked against R(T) at fixed field and against a model. A crossing marks dR/dT = 0, so the construction needs R(T) to have a single sign change that separates two regimes.

**Assessment.** The extraction itself is sound and reproducible from the figures: the squares of Fig. 2(d) and the points of Fig. 3(a) agree. The gap is in what the line means here. R(T) has several extrema at zero field (two maxima and two minima for the 11 nm film), the low-temperature branch is a line of minima that runs to zero field (where the minimum is only about 0.2 kΩ deep), the three coldest 12 nm crossings are between isotherms that lie within a line width of one another, and for the 13 nm film the two points that define the downturn are where the isotherms are nearly parallel (58 Ω per tesla of separation, so 15–30 Ω of offset moves a crossing by 0.26–0.52 T).

**Claims affected.** B-04 (sound), B-05, B-06, B-07, D-02, D-06.

**What would close it.** R(T) at fixed field through each claimed extremum, with noise shown; uncertainties on the crossing fields.

## Topic 6: Finite-size scaling and the exponent zν

**What the paper does.** Isotherms are grouped by temperature; each group is rescaled to its lowest temperature to obtain t, and zν is the slope of ln(T/T0) against ln(t) (p. 8). The plots are in supplementary Figs. S2 and S3, which are not available. The groups, their Bc, Rc and T0, the field window and the uncertainties are not given in the main text.

**What standard practice requires.** The collapses shown, an uncertainty on each exponent, and the divergence followed over a wide temperature range below the turn of the boundary [C-001].

**Assessment.** Cannot be assessed for soundness; the description matches the standard procedure. What can be seen is that the large values are single points without uncertainty (8.8 and 10.6), that the 11 nm film reaches only 2.4, and that the cold-end group of the 12 nm film uses isotherms that nearly coincide. Figs. 3(b) and 3(c) are the warm and cold branches of the dome, so one field (2.08 T) appears in both with different values; the paper does not say which isotherms each point comes from. As printed, Eq. (2) gives ln(T/T0) = −zν ln(t), so the slope is −zν; this is a sign convention and affects nothing.

**Claims affected.** C-01, C-02, C-04, D-03, D-07.

**What would close it.** The supplementary plots for all three films and a table of groups with zν ± uncertainty.

## Topic 7: The activated-scaling fit

**What the paper does.** It fits zν = C|B − Bc*|^(−νψ) with νψ fixed at 0.6 and C and Bc* free, to 9, 3, 7 and 7 points (Figs. 3(b), 3(c), 4(d), 4(h)).

**What standard practice requires.** νψ = 0.60(6) is the right number for the model assumed [C-004], and fixing it is the convention [C-003]. A fit that is to carry an identification also needs uncertainties, a test with the exponent free, and a fitted Bc* that agrees with where the boundary ends.

**Assessment.** The curves can be reproduced from the printed parameters (C ≈ 0.96, 1.48, 2.65 and 1.65), and they pass near most points. Gaps: with three points and two free parameters (Fig. 3(c)) the fit has one degree of freedom; in Figs. 4(d) and 4(h) the fitted Bc* (1.25 T, 1.8 mT) is above the coldest plotted crossing (1.02 T, 1.40 mT), though neither carries an uncertainty and the coldest crossings are between nearly coincident isotherms; in Fig. 3(b) the fitted field (2.46 T) is above every crossing; the text and the figure disagree on which field is called Bc*.

**Claims affected.** C-03, C-05, D-03, D-07.

**What would close it.** Fits with uncertainties and a free exponent, and one consistent set of names and values for the critical fields.

## Topic 8: Availability of data, analysis detail and supplementary material

**What the paper does.** Data are "available from the corresponding author on reasonable request" (p. 14). Three supplementary figures are cited; none is on the arXiv listing. No Hall, EDX, XRD or Js data for the films of this paper are shown, though the Methods describe those measurements.

**What standard practice requires.** The data behind the main results in a repository, and the supplementary material with the preprint (C-AVAILABILITY).

**Assessment.** Gap. The headline exponent cannot be checked from what is public.

**Claims affected.** A-01, A-08, C-01, C-02.

**What would close it.** The supplementary file posted with the preprint, and the R(T,B) data deposited.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described well enough to repeat | departs | Topics 6, 7; C-01 |
| P-3 | Uncertainty on each quantity | departs | B-06, C-02, C-03, D-07, A-09; Topics 5–7 |
| P-4 | Uncertainty carried into derived values | departs | C-02, C-03; Topic 7 |
| P-5 | Calibration of temperature, field, thickness | not enough detail to tell | Topics 2, 3, 4 |
| P-6 | Control where the effect should be absent | departs | A-10 (asserted, no data) |
| P-7 | Alternatives tested by measurement | departs | A-06, B-05, B-07, C-05, E-01 |
| P-8 | Every processing step described | departs | Topic 6 |
| P-9 | Unprocessed inputs shown | departs | C-01; Topic 8 |
| P-10 | Robustness to processing choices | departs | C-02, C-03; Topics 6, 7 |
| P-11 | Independent lines of evidence | departs | transport only; A-06, C-05, E-01 |
| P-12 | Conclusions matched to results | departs | B-08, E-02, F-01, F-02 |
| P-13 | Values against established limits | departs | A-09, C-05, C-06 (crossing fields far below the Bc2 implied by the stated coherence length, without comment) |
| P-14 | Same samples and values everywhere | departs | B-03, D-08; Topic 3 |
| P-15 | Quoted numbers can be recomputed | complies | A-05 (3.7 %), E-07 (νψ = 0.6), fit curves reproduced in C-03, D-03, D-07 |
| P-16 | Figures show what the text says | departs | A-07, C-03, C-04 (text against figure); complies for B-01, B-04, D-01, D-05 |
| P-17 | Same film, same zero-field curve | departs | B-03; Topic 3 |
| P-18 | Number of independent films stated | departs | Topic 3 |
| P-19 | Analysis choices disclosed | departs | D-04, D-08; Topic 6 |
| P-20 | Scatter consistent with measurement | not enough detail to tell | B-06; no noise or error bars are shown |
| P-21 | Zero-resistance starting state | departs | Topic 1; B-08, D-06 |
| P-22 | Exponent uncertainties, collapses, lower temperature | departs | C-01, C-02; Topic 6 |
| P-23 | Fitted Bc* consistent with boundary; exponent tested | departs | C-05, D-03, D-07; Topic 7 |
| P-24 | Boundary compared with a model | departs | B-07, C-06, E-01 |
| P-25 | Current, filtering, ohmic response | not enough detail to tell | Topic 2 |
| P-26 | Granular re-entrance excluded | departs | B-05, B-07, C-05 |
| P-27 | mT field setting in a 9 T magnet | not enough detail to tell | Topic 4; D-06, D-07 |
| P-28 | Mechanism quantities measured on these films | departs | E-01, E-02, E-06 |

## Effect on verdicts

No verdict changed. The methods topics were examined while the Phase 3 blocks were written, and each gap is already reflected in the verdicts of the claims listed under it.
