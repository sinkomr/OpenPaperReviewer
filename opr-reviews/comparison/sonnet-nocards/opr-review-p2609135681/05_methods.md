# Phase 5: Methods deep-dive

## Topic 1: Growth process and parameter reporting

**What the paper does.** Dc reactive sputtering from a Zr target with all nitrogen supplied through an end-Hall ion source (100 eV, 0.5 A), Ar fixed at 30 sccm, 3 mTorr, 200 nm films on high-resistivity Si (Sec. II, Table I). The process description is detailed: base pressure, purities, geometry, pre-sputter, ion-source position.

**What standard practice requires.** One consistent set of conditions per film, a table of films, and the measured or defined control variable (P-16, P-18). Reproducibility through repeated growths (P-20).

**Assessment.** Gap in reporting; sound process description. Power density (3.18 to 4.82; 2.41 to 4.82; 2.41/3.29/4.82; 2.41/3.29/4.39 W/cm2), deposition temperature (Table I "300 C to 500 C" against room temperature, 250 C and 500 C) and nitrogen variable (flow in Fig. 1, "p(N2)" in Fig. 7, undefined) are inconsistent between places (A-01, A-02, A-05). The sample-by-sample conditions are never given, so a reader cannot map films to figures (Q-3, Q-4).

**Claims affected.** A-01, A-02, A-05, C-06, D-01.

**What would close it.** A table of all films with N2 flow, power, substrate temperature, R□ (and the temperature at which it is taken), Tc, T0 and the figure(s) each appears in.

## Topic 2: Transport measurement and Tc definition

**What the paper does.** Four-probe measurement in a PPMS with Al contact pads, 300 K to 3 K for most films and to 100 mK for some (Sec. II). R(T)/R(90 K) is plotted in Fig. 1 and R(T)/R(4.5 K) in Fig. 4a.

**What standard practice requires.** Excitation current and heating checks, definition of Tc (onset, midpoint or zero) and of R□ (temperature, geometry factor), calibration of thermometry (P-5, P-3).

**Assessment.** Gap. The Tc criterion for Fig. 8 and Fig. 1 is not stated, R□ is not tied to a temperature, there is no statement of excitation current or thermometer calibration, and the lowest temperature (3 K, 1.8 K, 1.68 K or 0.1 K) differs between statements (A-04). The use of Al contact pads (a superconductor below 1.2 K) is mentioned only for contact stability; whether contributions to the measured R below about 1.2 K matter is not discussed. The Hc2 midpoint is a standard choice, but for broad transitions in granular films (Fig. 4a) it depends on the criterion.

**Claims affected.** A-04, D-01, E-01, E-03, E-04.

**What would close it.** Tc criteria, currents, thermometer calibration and the temperature for R□.

## Topic 3: Variable-range-hopping analysis

**What the paper does.** Linear fits of ln R against T^-1/4 in a 15 to 50 K window (text, Fig. 8 caption) or 5 to 50 K (Fig. 7 caption) for each film; comparison with T^-1/2 and 1/T for one film (Fig. 5); three panels for different deposition temperatures (Fig. 6, one panel smoothed); T0 against R (Fig. 7).

**What standard practice requires (P-24, P-25).** The fitted T0 should lie well above the measuring temperature for the VRH picture to hold, the exponent should be tested over a wide range (for example by a logarithmic-derivative plot), and the derived localization length and hopping length should be consistent with film dimensions. The T^-1/2 law is the Efros-Shklovskii form (C-007).

**Assessment.** Gap, with consequences for several claims. Reading the slope in Fig. 5 (ln R from about 6.345 to 6.485 between T^-1/4 of 0.345 and 0.67) gives T0 of about 0.034 K and a change in R of about 6 % across 15 to 50 K and about 15 % across the full plotted range (recomputed in 07_verification.md). The fitted T0 (6e-5 to 0.6 K in Fig. 7) is 1.4 to 5.4 orders of magnitude below the fit temperatures. The Mott-VRH condition (hopping length larger than localization length, T0/T of about 50 or more) is therefore not met in any of the films, and an illustrative localization length from T0 (with an assumed density of states of 1e22 per cm3 per eV, the reviewer's assumption) is of order 90 nm for T0 of 0.03 K and about 700 nm for T0 of 6e-5 K, the latter exceeding the 200 nm thickness. The fits describe a small upturn; the mechanism is not identified. Fig. 5 does show that a pure Arrhenius form is excluded, and the T0-R trend of Fig. 7 is a real empirical correlation.

**Claims affected.** C-04, C-05, C-06, C-08, C-09, C-10, D-03.

**What would close it.** Local-exponent plots; T0 compared with T; normal-state magnetoresistance.

## Topic 4: Upper-critical-field analysis

**What the paper does.** Hc2 from the resistive midpoint at fields of 0.25 to 5 T on one film, fits with three forms over 2.0 to 3.05 K (Fig. 4, Eqs. 1 to 3), R^2 as the selection criterion, extrapolation to 0 K, xi from Hc2(0).

**What standard practice requires (P-26).** Comparable parameter counts, spin-paramagnetic and spin-orbit terms (WHH III, C-008), uncertainties, and low-temperature data to anchor the extrapolation.

**Assessment.** Mixed. The comparison is transparent: the paper says the data "are constrained only by data above 1.8 K", that Eq. 3 is "only empirical", and that extrapolations differ (6.4, 10.9, 13.0 T). The arithmetic of xi is correct. Gaps: R^2 does not discriminate over a third of the reduced-temperature range; the reviewer's synthetic check, with a WHH curve (assumed Tc of 3.05 K, slope 4.9 T/K, so H(0) of 10.4 T), noise of 0.05 T and 15 points between 2.0 and 3.0 K, gives for the free-exponent form R^2 = 0.9996, H0 of about 11 T and n of about 1.3, and for the parabola R^2 = 0.9966 with H0 of 8.2 T (script in the work folder; not a measurement). So an R^2 of 0.999 is reached by forms whose extrapolations differ by nearly a factor of two. The "BCS" curve is the thermodynamic Hc law and not a BCS Hc2 expression; the spin terms are omitted; Hc2 near 5 T at 1.8 K is close to the Pauli paramagnetic value for this Tc (about 5.7 T, recollection, unverified).

**Claims affected.** E-01 to E-06, D-04.

**What would close it.** Low-temperature Hc2 and the full WHH fit with uncertainties.

## Topic 5: Structural characterization (XRD and SEM)

**What the paper does.** XRD on four films (Fig. 2), cross-section SEM on three plus a width plot (Fig. 3), qualitative zone assignment.

**What standard practice requires (P-28).** Radiation, geometry, step, reference for angle; peak positions, widths and lattice parameters with uncertainties; a defined protocol for SEM widths.

**Assessment.** Gap. Qualitative statements ("little change", "shifts toward lower diffraction angles", "strong texture") are not tied to numbers. The visible differences in peak width between the 52.8 and 1300 Ohm/sq traces are not discussed. Fig. 3d is a useful dataset of about 10 films, but the magnitude of the grain-width change (factor 1.6) is far from the resistance change (factor 25), which undercuts the grain-boundary-scattering reading (B-04). SEM/XRD carry no uncertainty.

**Claims affected.** B-01, B-02, B-03, B-04, B-05, B-06, F-05.

**What would close it.** Table of peak parameters and lattice constants; SEM width statistics.

## Topic 6: Composition and controls (IBAS against no ion beam; disorder against stoichiometry)

**What the paper does.** Varies nitrogen flow, power and substrate temperature; no film is reported without the ion beam; no composition measurement.

**What standard practice requires (P-6, P-8).** A control film grown without the beam to attribute effects to IBAS; composition (N/Zr, O content) to separate "disorder" from stoichiometry.

**Assessment.** Gap with consequence. The title and abstract attribute the platform to IBAS, and the interpretation to "disorder", but neither the IBAS contribution nor stoichiometry is isolated. Reference 18 (C-002) stresses that IBAS reduces sensitivity to nitrogen concentration in NbN; this paper observes strong sensitivity, a point that needs comment.

**Claims affected.** C-02, C-11, F-06, F-07.

**What would close it.** Matched growths with and without the ion beam and composition by RBS or XPS.

## Topic 7: Statistics, sample sets and uncertainties

**What the paper does.** Reports trends in scatter plots of 10 to 25 films; R^2 for fits; no uncertainties, no correlation statistics, no repeat growths.

**What standard practice requires (P-3, P-20 to P-23).**

**Assessment.** Gap. Different figures contain different (unspecified) subsets: Fig. 7 gives n = 5, 5, 15; Fig. 8 shows about 3, 11 and 3 symbols; Fig. 3d about 10; Fig. 2 four. Fig. 8 contains only films with a Tc, which is a selection. The Fig. 7 trend line is a quadratic in log-log "as a guide". The scatter at fixed R in Fig. 7 (factor 2 to 3 in T0) and fixed T0 in Fig. 8 (Tc 2.1 to 3.8 K) is the main observation and is not quantified. Fig. 4b data points sit on the fitted curve with no visible scatter; that is plausible for a midpoint extraction on smooth R(T) curves and is not evidence of processing.

**Claims affected.** D-01, D-03, C-08, B-03.

**What would close it.** Correlation statistics with uncertainties, the list of films in each figure.

## Topic 8: Data processing, consistency between techniques, availability

**What the paper does.** One panel of Fig. 6 ("ZrN15") was smoothed "to improve fitting accuracy"; no method is given. No data or code statement.

**What standard practice requires (P-1, P-2, P-9 to P-11).** Smoothing method, raw alongside processed, a data statement.

**Assessment.** Gap. The caption does not say which panel is smoothed in the figure itself, and the effect of smoothing on the VRH test is unknown. Between techniques, the paper's SEM grain width (about 25 nm) and the Hc2-derived xi (5 to 7 nm) are compared directly; they probe different things. The R^2 values and the T0 values are consistent with the figures. Hc2(0) of 6.4 T agrees with the value of reference 8 (6.40 T) for a different-Tc film. No data or code availability statement.

**Claims affected.** C-06, C-04, E-06.

**What would close it.** Raw R(T) data in a repository and the smoothing parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 3, 4, 8 |
| P-3 | Uncertainty on quantities | departs | E-03 to E-05; Topics 4, 7 |
| P-4 | Uncertainty carried through | departs | E-04, E-05 |
| P-5 | Calibration described | not enough detail to tell | Topic 2; A-03 |
| P-6 | Control comparison | departs | F-06; Topic 6 |
| P-7 | Protection against expectation | not applicable | physical measurements; fit choices noted in Topic 3 |
| P-8 | Alternatives tested | departs | C-04, C-10, D-03, D-04 |
| P-9 | Processing steps described | departs | C-06; Topic 8 |
| P-10 | Unprocessed data available | departs | C-03, E-07; Topic 8 |
| P-11 | Robustness to processing choices | departs | C-08, E-03; Topics 3, 4 |
| P-12 | Evidence proportional to tier-3 claim | departs | D-03 |
| P-13 | Independent lines of evidence | departs | C-02, C-04 |
| P-14 | Conclusions matched to results | departs | F-03, F-06, C-11 |
| P-15 | Values beyond established limits | departs | E-04, E-06; Topic 4 (Pauli estimate); Tc below ref 8 |
| P-16 | Same quantity, same value | departs | A-01, A-02, A-05, A-04, C-09; Topic 1 |
| P-17 | Numbers recomputable | complies | E-05, B-04, C-04 (07_verification.md) |
| P-18 | Figures show what text says | departs | B-02, D-02, C-06 |
| P-19 | Separate measurements, separate data | complies | Figs. 5 and 6 differ in noise and range; no duplicated trace found |
| P-20 | Number of independent samples | departs | D-01, C-01; Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | B-03, C-05, D-01 |
| P-22 | Analysis choices disclosed | departs | D-01 (Fig. 8 selection), C-04 (window) |
| P-23 | Scatter fits the measurement | complies | Figs. 4b, 5 smooth data without implausible scatter; Fig. 7, Fig. 8 scatter is large and visible |
| P-24 | VRH conditions and discrimination | departs | C-04, C-05 |
| P-25 | T0 meaningful (localization length) | departs | C-04, C-10 |
| P-26 | Hc2 analysis | departs | E-01, E-03, E-04 |
| P-27 | Granular coupling vs Tc | departs | D-03, D-04 |
| P-28 | XRD/SEM reporting | departs | B-01, B-02, B-05, B-06 |

## Effect on verdicts

No verdict changed.
