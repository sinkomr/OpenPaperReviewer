# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and composition

**What the paper does.** High-purity (99.99%) elements, nominal wt% that sum to 114, ground, pelletized, sealed in evacuated quartz, melted and water-quenched (Sec. 2, p. 3). No melting temperature, time, crucible, mass loss, anneal or measured composition. One ingot is implied; the number of specimens and which one each measurement used are not stated.

**What standard practice requires.** Starting materials, nominal composition, temperature profile, atmosphere, quench and measured composition, with volatile-element losses controlled (card T-CRYSTAL-GROWTH, items 1, 5, 8). For a new superconductor, independent preparations (T-REPRODUCIBILITY 1–2).

**Assessment.** Gap. The vacuum-sealed melt and quench are a reasonable route, and the purity of the starting elements is stated, which is useful. But the composition cannot be reconstructed (A-01), the at% composition needed for the HEA label is never given (A-03), and with one implied specimen there is no way to tell a reproducible property of the alloy from something specific to one piece.

**Claims affected.** A-01, A-03, B-03, E-02, F-01, F-02.

**What would close it.** The weighed masses, the heat treatment, the measured composition (with standards) of each specimen, and results on at least two independently melted ingots.

## Topic 2: Synchrotron X-ray diffraction and Rietveld refinement

**What the paper does.** XRPD at the XPress beamline, Elettra, on powder in a 200 µm capillary; Rietveld fit with ICSD 7954 as starting model; a = 3.6955 Å; caption λ = 0.4957 Å (Sec. 2; Fig. 1).

**What standard practice requires.** Every peak assigned and a stated detection limit for "single phase"; a calibrated wavelength and angular scale; the fit shown with agreement factors and refined parameters (card T-XRD items 1, 2, 4, 6; T-LARGE-FACILITIES 7).

**Assessment.** Sound in part, with gaps. Synchrotron data on a capillary powder are an appropriate choice and the fit with its difference curve is shown, which lets the reader see the residuals. Gaps: the stated wavelength is inconsistent with the plotted 2θ positions and the refined a (B-06; the plot corresponds to λ ≈ 0.70 Å); an asterisked feature at ≈16.8° is not identified (B-02); no R-factors, uncertainties, occupancies or software; no detection limit, and none could reach the ≈0.1 vol% superconducting fraction (B-02, E-02).

**Claims affected.** B-01, B-02, B-03, B-06, E-02.

**What would close it.** The calibrated wavelength, raw data, refinement statistics and the identity of the asterisked reflection.

## Topic 3: SEM-EDX mapping

**What the paper does.** One SEM image and five element maps (labels truncated) plus one unlabelled spectrum (Fig. 2). No quantification, no point analyses, no magnification or accelerating voltage stated in the text.

**What standard practice requires.** Peak assignments checked for overlaps (e.g. Cu L and Zn L near 0.93 and 1.01 keV), quantification with uncertainty and detection limits, and analysis at several positions (T-ANALYTICAL-EM 2–3; T-CRYSTAL-GROWTH 6).

**Assessment.** Gap. The maps show that Cu and Zn are not grossly segregated at the micrometre scale, which is worth knowing. They cannot show homogeneity of the minor elements, cannot resolve the "nanoscale" variations the text describes, and cannot exclude small inclusions of a minority phase (B-04, B-05).

**Claims affected.** A-04, B-04, B-05, E-03.

**What would close it.** Quantified point analyses and BSE images at higher magnification; TEM-EDX for nanoscale claims.

## Topic 4: Magnetometry (normalization, background, demagnetization, temperature range)

**What the paper does.** PPMS magnetization: ZFC/FC M(T) at 0.01–0.10 T from 5 to 50 K (Figs. 3, 4); M(H) at 5 K to ±7 T (Fig. 5). Units emu/g, mass not stated. No sample shape, mounting, holder background, demagnetization correction, remanent-field handling, or reason for stopping at 5 K.

**What standard practice requires.** Sample dimensions, orientation and mounting; background from holder and matrix determined and removed; conversion to volume susceptibility with demagnetization; shielding as a volume fraction; low-field accuracy of the magnet checked (card T-MAGNETOMETRY 1, 2, 5, 6; CL-SUPERCONDUCTIVITY 2) [C-004].

**Assessment.** Gap, and the central one. ZFC and FC data at several fields are shown, which is the right set of measurements. But the paper never converts the signal to a shielding fraction; doing so from its own numbers gives ≤ about 0.1% at 5 K (Group D shared calculation), which changes the interpretation from "strong diamagnetism" to a trace signal (D-08). The normal-state magnetization is positive and non-linear in field (M/H at 50 K ≈1.6×10⁻⁶ emu g⁻¹ Oe⁻¹ at 0.01 T but ≈4.4×10⁻⁷ at 0.10 T), and Fig. 5 is dominated by a positive moment that the caption calls "magnetic ordering"; this background is not subtracted, and it produces the ZFC/FC splitting at 0.05 and 0.10 T and the large-field hysteresis that the text attributes to pinning (D-05, D-06). Stopping at 5 K, about 0.75 Tc, means neither the saturated shielding nor the transitions at 0.05 T (below 5 K) are seen (D-03). Fig. 3 and Fig. 4's 0.01 T curves differ in onset and normal-state level without explanation (D-02).

**Claims affected.** D-01 to D-08, E-02, E-05.

**What would close it.** Mass, dimensions and orientation; empty-holder and above-Tc backgrounds subtracted; ZFC/FC to 1.8 K; shielding fraction with demagnetization factor; identification of which run each figure shows.

## Topic 5: Electrical transport

**What the paper does.** Four-probe ρ(T), 300 K to (stated) 2 K, silver-paste contacts on a polished bar (Sec. 2; Fig. 6). Lowest plotted point ≈4 K. No geometry, current or field dependence.

**What standard practice requires.** Geometry and conversion to resistivity; excitation current and its independence; the transition region shown on an expanded scale with the noise floor (T-TRANSPORT 2, 6; CL-SUPERCONDUCTIVITY 1).

**Assessment.** Sound for its main purpose: the four-probe configuration is stated and the curve is clean and monotonic, which supports C-01 and C-02. Gaps: the stated 2 K is not shown (C-03), and no expanded view around 6–7 K is given, so the size of the smallest resistive drop that could have been seen is unknown. A drop from a ≤0.1% isolated fraction would in any case be expected to be invisible.

**Claims affected.** C-01, C-02, C-03, C-04.

**What would close it.** ρ(T) from 2 to 10 K on an expanded scale, at two currents.

## Topic 6: Consistency between figures, captions and text

**What the paper does.** Fig. 3 caption: "at an applied magnetic field of ."; Fig. 4 caption: "fields, , ranging from to"; Fig. 5 caption: "at a temperature of ." and "characteristic of magnetic ordering"; Fig. 6 caption: "resistivity, , for"; Fig. 2 map labels truncated. Text cites beamline reference [35], absent from the list of 34. Tc defined at maximum ZFC slope in text but marked at the FC onset in Fig. 3.

**What standard practice requires.** One value per quantity; figures that show what the text says; complete labels (C-CONSISTENCY 1, 3, 4).

**Assessment.** Gap. Missing values in four captions and the contradictory Fig. 5 caption mean the figures cannot be read fully on their own; the 0.01 T discrepancy between Figs. 3 and 4 and the wavelength inconsistency in Fig. 1 are unexplained.

**Claims affected.** B-06, D-02, D-03, D-06, C-03.

**What would close it.** Completed captions; a statement of which data set each figure shows.

## Topic 7: Controls and tests of alternative explanations

**What the paper does.** No control measurement (empty holder, reference alloy, sample of a different batch), no test of a minority-phase origin, no comparison with known superconductors whose Tc lies near 7 K, no specific heat.

**What standard practice requires.** For each headline interpretation, a measurement whose outcome differs between it and the ordinary alternative (C-CONTROLS 1, 3); for superconductivity claims, identification of the phase that superconducts (CL-SUPERCONDUCTIVITY 3, 6); stronger evidence for tier-3 claims (C-EVIDENCE 1).

**Assessment.** Gap. The paper does recognise that the superconducting regions are local and do not percolate, which is the correct reading of its data (E-01). But the step from "local" to "intrinsic to the alloy" is taken without any test. The observed Tc(H) lies close to the critical-field curve of elemental Pb [C-002] (D-03, E-02), a comparison a reader would expect to see addressed.

**Claims affected.** E-02, E-03, E-04, F-01, F-02.

**What would close it.** Independent samples, a control alloy series, a phase-resolved search for the superconducting component, and specific heat.

## Topic 8: Availability of data and uncertainty

**What the paper does.** No data or code statement; no uncertainty on a, Tc, Hc1 or ρ.

**What standard practice requires.** Data for the main results available; uncertainties on headline quantities (C-AVAILABILITY 1; C-UNCERTAINTY 1).

**Assessment.** Gap. Raw M(T), M(H) and XRD data would allow the shielding fraction, the background and the wavelength issue to be checked directly.

**Claims affected.** B-01, D-02, D-07.

**What would close it.** Deposit the raw data; give uncertainties.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 2, 4 |
| P-3 | Uncertainties stated | departs | B-01, D-02, D-07; Topic 8 |
| P-4 | Calibration (field, T, angle) | departs | B-06, D-02; Topics 2, 4 |
| P-5 | Control measurement | departs | E-02; Topic 7 |
| P-6 | Alternatives tested | departs | E-02, E-03; Topic 7 |
| P-7 | Tier-3 evidence strength | departs | E-02, F-01 |
| P-8 | Independent probes | departs | D-01, E-02 |
| P-9 | Conclusions match results | departs | E-04, E-05, F-01, F-02 |
| P-10 | Same value everywhere | departs | C-03, D-02 |
| P-11 | Recomputable numbers | departs | A-01, B-06 (V from a agrees, B-01) |
| P-12 | Figures match text, complete captions | departs | D-03, D-06; Topic 6 |
| P-13 | Same-condition curves agree | departs | D-02, D-05 |
| P-14 | Processing described | departs | Topic 4 |
| P-15 | Number of samples | not enough detail to tell | Topic 1 |
| P-16 | Scatter fits measurement | complies | Figs. 3–6 show ordinary point-to-point noise; Topic 4 |
| P-17 | Zero resistance and resolution | departs | C-02, C-03; Topic 5 |
| P-18 | Shielding fraction | departs | D-01, D-08; Topic 4 |
| P-19 | Thermodynamic signature | departs | E-02; Topic 7 |
| P-20 | Tc criterion and agreement | departs | D-02 |
| P-21 | Field response and critical fields | departs | D-03, D-04 |
| P-22 | Which phase superconducts | departs | E-02; Topic 7 |
| P-23 | Sample dimensions, mounting | departs | Topic 4 |
| P-24 | Background size and removal | departs | D-05, D-06; Topic 4 |
| P-25 | Contamination excluded | departs | E-02 |
| P-26 | Normalization to emu/g | not enough detail to tell | D-08; Topic 4 |
| P-27 | Demagnetizing correction | departs | D-07, D-08 |
| P-28 | Every peak assigned | departs | B-02 |
| P-29 | Detection limit for single phase | departs | B-02 |
| P-30 | Wavelength/angle consistency | departs | B-06 |
| P-31 | Refinement quality shown | departs | B-01; Topic 2 |
| P-32 | Synthesis details | departs | A-02; Topic 1 |
| P-33 | Residue or reaction phases | not enough detail to tell | B-02, E-02 |
| P-34 | Measured composition | departs | A-01, A-04 |
| P-35 | Homogeneity shown | departs | B-04 |
| P-36 | Which specimen per measurement | departs | D-02; Topic 1 |
| P-37 | Geometry for resistivity | not enough detail to tell | Topic 5 |
| P-38 | Excitation current | not enough detail to tell | Topic 5 |
| P-39 | EDX line overlaps | not enough detail to tell | Topic 3 |
| P-40 | EDX quantification | departs | B-04; Topic 3 |
| P-41 | Samples made and measured | not enough detail to tell | Topic 1 |
| P-42 | Independent preparations | departs | E-02; Topic 1 |
| P-43 | Beamline configuration | departs | B-06 |
| P-44 | HEA definition met | departs | A-03 |

## Effect on verdicts

No verdict changed.
