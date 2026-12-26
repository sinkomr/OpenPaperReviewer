# Phase 5: Methods deep-dive

Date written: 2026-12-15. Single-agent run. Ten topics follow, then the checklist close-out and the effect on verdicts. Sources: Lu et al. [C-007], Beloborodov et al. [C-009], Wang et al. [C-008], Saritas et al. [C-010], Mei et al. [C-011], refs. 4, 18 and 19 [C-001, C-002, C-003].

## Topic 1: Hopping analysis of R(T)

**What the paper does.** Plots ln R of one 200 nm film against T^-1/4, T^-1/2 and 1/T (Fig. 5) and judges the best straight line by eye; fits ln R against T^-1/4 for three films (Fig. 6) and for 25 films (Fig. 7) over a window stated as 15 to 50 K (text, Fig. 5 caption, Fig. 8 text) or 5 to 50 K (Fig. 7 caption; the Fig. 5 axis also runs 5 to 50 K); reports T0 from about 6×10^-5 to 0.65 K.

**What standard practice requires.** Mott's condition R_M/a = (3/8)(T0/T)^(1/4) > 1 must hold in the fitted window, and localisation lengths computed from T0 are checked against known lengths [C-007]. The exponent is determined over a wide range of R, commonly with a logarithmic-derivative plot, and alternatives for a weak resistance rise (logarithmic, Efros-Shklovskii-like, granular) are tested [C-007, C-009].

**Assessment.** Gap. By the paper's own T0 the condition fails by a factor of 4 to 10^3 (R_M/a of 0.01 to 0.23; T0/T below 0.13 against the required 50.6), and the film in Fig. 5 changes in resistance by only 15 percent over the window. The window is inconsistent between text, caption and axis. No uncertainty on T0 or window-sensitivity test is given. The T0 values are internally reproducible (0.05 K from the Fig. 5 slope matches Fig. 7), so the problem is one of interpretation, not arithmetic.

**Claims affected.** D-03, D-04, D-05, D-09, D-10, D-12, E-02, E-04.

**What would close it.** A logarithmic-derivative analysis over the full temperature range down to the lowest temperature for each film; Mott's condition evaluated with a measured N(EF); T0 with window-sensitivity bounds; tests of the alternatives named above.

## Topic 2: Upper critical field extraction and fitting

**What the paper does.** Takes the midpoint of the resistive transition at each field (Fig. 4a); fits Hc2(T) over 2.0 to 3.05 K (t of 0.66 to 1) with a parabola (Eq. 1), the orbital-only WHH form (Eq. 2) and a free-exponent power law (Eq. 3); ranks them by R² (0.968, 0.983, 0.999); quotes Hc2(0) of 6.4, 10.9 and 13.0 T and ξ(0) of 7.2, 5.5 and 5.0 nm.

**What standard practice requires.** A WHH comparison includes the Maki parameter and spin-orbit scattering and compares the result with the Pauli field 1.86·Tc [C-008]; zero-temperature values are anchored by data at t well below 0.5 or are reported as fit-dependent estimates with uncertainties; models with different numbers of parameters are compared with a penalty (P-26, P-27).

**Assessment.** Gap. The transitions are about 1 K wide (Fig. 4a), so the midpoint criterion matters and no other criterion is tested. All fits end at 2.0 K, the model curves reach H = 0 at three different temperatures (so Tc is fitted), and the number of free parameters is unstated. The orbital WHH curve, anchored to the measured near-Tc slope of about 7 T/K, would give 15.4 T at 0 K and 7.2 T at 2 K, against 5.0 T measured; the fitted curve at 10.9 T corresponds to a slope of 5.2 T/K. The 6.4 T extrapolation exceeds the Pauli field of 5.7 T. The paper states clearly that the extrapolations are model-dependent, which is a point in its favour, but the abstract does not.

**Claims affected.** C-02, C-04, C-05, C-06, C-07, C-08, C-09, C-10, C-12.

**What would close it.** Hc2 data to well below 2 K for the same film (the paper has dilution-refrigerator data), a full WHH fit with Maki and spin-orbit parameters and with uncertainties, and an Hc2 from the slope at Tc quoted with its own ξ.

## Topic 3: Structural characterisation (XRD, SEM, structure zones)

**What the paper does.** Shows four θ-2θ patterns (Fig. 2; log axis, curves vertically offset, dashed lines at ZrN reflections), three tilted-view cross-section SEM images (Fig. 3a-c) and nine columnar widths (Fig. 3d); assigns structure zones T, 2 and 3 by eye (ref. 23).

**What standard practice requires.** XRD instrument, radiation and scan described; peak positions, widths and lattice parameters with uncertainties and a zero-offset check; texture by rocking curve or pole figure; widths measured from a stated number of columns [C-011].

**Assessment.** Gap. No XRD method is given (the Methods section has no XRD entry), no widths or lattice parameters are reported, a narrow feature near 56° is not explained, and the (111) shift of about 0.15° is within a few scan steps. The width-R□ correlation is real (R² about 0.89 on a read of the nine points) but the width varies by a factor 1.6 while R□ varies by 25. The structure-zone assignment is by eye on three similar-looking images.

**Claims affected.** B-02, B-03, B-04, B-07, B-08, B-09, E-04.

**What would close it.** Fitted peak parameters for every film, rocking curves, and a stated method for the column widths.

## Topic 4: Composition and the control variable

**What the paper does.** Varies N2 flow (1.1 to 6 sccm, Ar fixed at 30 sccm), power and substrate temperature; colours Fig. 7 by "p(N2)" (0.02 to 0.10, no unit); never measures N/Zr or oxygen.

**What standard practice requires.** Composition of each film by XPS, RBS or similar, since nitrogen is the control knob and "disorder" is attributed to it [C-003 for what nitrogen does to ZrNx structure].

**Assessment.** Gap. The nitrogen fraction implied by the flows is 3.5 to 17 percent, and the Fig. 7 colour scale shows that p(N2) and R□ do not map onto each other across power densities. The conclusion's "without chemical substitution" cannot be checked.

**Claims affected.** A-03, A-07, A-08, D-08, F-01, F-02.

**What would close it.** N/Zr and O content for each film, with the definition and unit of p(N2).

## Topic 5: Sample set, selection and replication

**What the paper does.** Uses 6 films (Fig. 1), 4 (Fig. 2), 3 and 9 (Fig. 3), 25 (Fig. 7: 5, 5 and 15 by power density) and 17 (Fig. 8: 3, 11 and 3); never states how many films were grown, repeated or excluded, nor how the sets overlap.

**What standard practice requires.** A table of films with growth conditions, R□ at a stated temperature, Tc and the figures each appears in; replicate films at fixed conditions; selection rules disclosed (P-19, P-21).

**Assessment.** Gap. Fig. 8 contains only films with Tc above about 2 K, whereas Fig. 1 shows that films with lower or no Tc exist; its symbol counts and T0 values do not match Fig. 7 (11 squares against 5; three 4.39 W cm-2 films with T0 near 0.1 K that match no Fig. 7 symbol). No Tc criterion, uncertainties or statistics are given; the plotted Tc values lie on a grid of 0.05 to 0.1 K. With 17 points a rank correlation near 0.5 would be needed for significance.

**Claims affected.** E-01, E-02, E-04, D-09, D-11, A-08.

**What would close it.** A complete film table and a plot of all films including non-superconducting ones, with the Tc criterion and uncertainties.

## Topic 6: Data processing: normalisation, smoothing, offsets

**What the paper does.** Normalises R by R(90 K) (Fig. 1) and R(4.5 K) (Fig. 4); smooths one Fig. 6 film ("ZrN15 data was smoothed to improve fitting accuracy") with no method; offsets the XRD curves; fits T0 on windows that are not stated consistently; draws trend lines (quadratic in Fig. 7, linear in Fig. 3d) as guides.

**What standard practice requires.** Each step between raw and plotted data is described, raw data are shown alongside processed data, and results are shown to survive reasonable choices (P-8, P-9, P-10).

**Assessment.** Mixed. Raw data are drawn under the smoothed line in Fig. 6 (a point in its favour), and fit lines are marked as such. The smoothing method, the window and the sensitivity of T0 to it are not given. The R□ values do not state the temperature at which they were measured, though R□ of a film whose resistance rises on cooling depends strongly on it.

**Claims affected.** D-05, D-06, D-09, B-03, A-03.

**What would close it.** Smoothing method and unsmoothed fit; T0 for two or three windows; R□ with its temperature.

## Topic 7: Consistency of quantities across the paper

**What the paper does.** States power density as 3.18 to 4.82 (text), 2.41 to 4.82 (Table I), 2.41, 3.29, 4.82 (Fig. 7) and 2.41, 3.29, 4.39 (Fig. 8) W cm-2; deposition temperature as 300 to 500 C (Table I) while using room temperature and 250 C; measurement range as 300 to 3 K while showing 1.68 K and Tc below 3 K; R□ span as "almost three orders of magnitude" against 1.4 to 2.0 decades shown; T0 range as 10^-5 to 10^-1 K against 6×10^-5 to 0.65 K in Fig. 7; the abstract's "no measurable change" in XRD against the text's peak shift.

**What standard practice requires.** The same value wherever a quantity appears; derived numbers that can be recomputed (P-15, P-16).

**Assessment.** Gap, mostly cosmetic. Recomputed values agree where the inputs are given: power from 110, 145, 150, 200 and 220 W over the 45.6 cm² target; ξ(0) from Hc2(0); T0 from the Fig. 5 slope. An ion power density of "approximately 70 mW cm-2" for 0.5 A at 100 eV (50 W) implies an area of 714 cm², which is not explained. Duplicate list entries (19 and 20; 1 and 22), seven uncited entries (30 to 36), a year mismatch for Anders and a typographical "l1 ocalization" are further unresolved inconsistencies between text and list.

**Claims affected.** A-04, A-05, A-06, B-01, B-02, D-09.

**What would close it.** One table of growth parameters and a proofread of units and ranges.

## Topic 8: Transport measurement and calibration

**What the paper does.** Four-probe measurement in a PPMS with aluminium contact pads; most films from 300 K to a stated 3 K, some to 100 mK; R(T)/R(90 K) and R/R(4.5 K) plots; Hc2 from the transition midpoint.

**What standard practice requires.** Measurement current, geometry, thermometry and field calibration, and a statement of heating and magnetoresistance effects at the lowest temperatures (P-5).

**Assessment.** Not enough detail to tell. Nothing about excitation current, sheet-resistance geometry, thermometer lag, field orientation or the dilution-refrigerator set-up is stated. Fig. 1 shows the 6 sccm film rising to about 6 times R(90 K) at the lowest temperature and flattening, which could be intrinsic saturation or a measurement limit.

**Claims affected.** A-04, A-08, C-01, C-07, C-09, D-04.

**What would close it.** Current, thermometry and field details, and low-temperature data with current-dependence checks.

## Topic 9: Data, code and supplementary material

**What the paper does.** Makes no data or code statement and supplies no supplementary material, while referring to results it does not show: fields to 9.8 T, dilution-refrigerator data to 100 mK, the 150 to 250 K and 50 to 150 K regimes.

**What standard practice requires.** A statement of where the data behind the main results can be found (P-1, P-2).

**Assessment.** Gap. The key quantities (T0, Hc2 points, Tc) cannot be recomputed from anything the paper supplies.

**Claims affected.** C-09, D-01, D-02, C-07.

**What would close it.** A data repository entry with the R(T) and Hc2(T) data of the films in Figs. 1 and 4 to 8, or a supplementary file.

## Topic 10: Benchmarks against established values

**What the paper does.** Compares ξ(0) with a published 7 nm (ref. 8) and mentions no other reference value; does not compare Tc, resistivity or Hc2 with the paramagnetic limit or with other ZrN films.

**What standard practice requires.** Quoted values are checked against known limits and the best reported values, and differences are explained (P-14).

**Assessment.** Gap. The least resistive films (14 to 52.8 Ω/sq at 200 nm, 280 to 1056 μΩ cm) are 2.5 to 12 times above the 87 to 113 μΩ cm of the sputtered ZrN films of ref. 9, with Tc of 4.9 to 7.3 K [C-010], and more than 20 times above the 12.0 μΩ cm of epitaxial ZrN (Tc 10.4 K) [C-011]; ref. 8 reports Tc up to 7.32 K [C-004]. The extrapolated Hc2(0) of 6.4 T exceeds 1.86·Tc = 5.7 T [C-008], and equals the 6.40 T of ref. 8 for films with more than twice the Tc, a coincidence not remarked on.

**Claims affected.** C-07, C-10, C-11, F-01.

**What would close it.** A discussion of why Tc of the cleanest films is about 3 to 4 K, and a Pauli-limit comparison.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 9; C-09 |
| P-2 | Analysis repeatable from description | departs | Topics 1, 2, 6 |
| P-3 | Uncertainty on each quantity | departs | Topics 2, 5; C-05, C-07, D-09 |
| P-4 | Uncertainties carried to derived values | departs | C-10, D-10 |
| P-5 | Calibration described | departs | Topic 8 |
| P-6 | Control where effect should be absent | departs | A-02, A-08, F-01 |
| P-7 | Alternatives tested by measurement | departs | D-04, D-08, D-12, E-02 to E-04 |
| P-8 | Processing steps described | departs | Topic 6; D-05 |
| P-9 | Unprocessed data shown or available | departs | Topics 6, 9; D-01, D-06 |
| P-10 | Features survive processing choices | departs | Topics 1, 2; D-03, D-09 |
| P-11 | Tier-3 claims exclude ordinary explanations | departs | E-02, E-04 |
| P-12 | Independent measurements per headline | departs | D-04, D-12, C-12, E-04 |
| P-13 | Conclusions match results, not stronger | departs | B-02, C-06, D-12, F-01 |
| P-14 | Values against established limits and best | departs | Topic 10; C-07, F-01 |
| P-15 | Same value wherever it appears | departs | Topic 7; A-04 to A-06, B-01 |
| P-16 | Derived numbers recomputable | complies | Topic 7 (ξ(0), power density, T0 recomputed; ion power density unexplained) |
| P-17 | Figures show what the text says, labelled | departs | A-07, D-05, D-11; Topic 7 |
| P-18 | Separate panels show different data | departs | A-08 (4 and 6 sccm traces coincide above 1.3 K); D-05 |
| P-19 | Number of independent samples stated | departs | Topic 5; E-01, A-08 |
| P-20 | Effect sizes with uncertainties, not R² alone | departs | C-02 to C-06, E-01 |
| P-21 | Choices affecting results disclosed | departs | Topic 5; E-01, D-09 |
| P-22 | Scatter as expected; calculated curves marked | not enough detail to tell | Topic 6 (curves marked; Fig. 5 data noise-free while Fig. 6 data are noisy) |
| P-23 | Mott's condition met | departs | D-04, D-10 |
| P-24 | Exponent from a method not by eye | departs | D-03 |
| P-25 | Alternatives to VRH tested | departs | D-03, D-04 |
| P-26 | WHH with Maki and spin-orbit; Pauli comparison | departs | C-04, C-06, C-07 |
| P-27 | Extrapolations anchored; parameter penalty | departs | C-05, C-07, C-08 |
| P-28 | XRD positions and widths with uncertainties | departs | B-02 to B-04 |
| P-29 | Nitrogen content measured | departs | Topic 4; A-08, D-08, F-02 |
| P-30 | Column-scale picture tested | departs | C-12, E-03 to E-05 |

## Effect on verdicts

No verdict changed in this phase. (Two planned verdicts were revised on the merits during Phase 3, before the Phase 3 files were written, and are logged in `07_verification.md`.)
