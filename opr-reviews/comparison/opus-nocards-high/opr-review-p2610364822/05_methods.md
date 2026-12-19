# Phase 5: Methods deep-dive

Date: 2026-12-15.

## Topic 1: Sample preparation and characterization

**What the paper does.** Arc melting, RF levitation melting and annealing of Cu–x wt% Nb (Sec II.I); two samples characterized and measured (Table 1); microstructure numbers and all images taken from Ref. [16]; cooling rate estimated (Eq 3); EDS deferred.

**What standard practice requires.** Stated atmosphere and schedule of each thermal step; measured composition of the measured pieces; a size and spacing distribution from stated image areas; geometry consistent with mass. Roberge and Fihey show the superconducting behaviour of Cu–Nb depends on cooling rate and Nb connectivity [C-006].

**Assessment.** Gap. Sound: the route (arc + RF levitation + anneal) is described step by step, and the SEM statistics exist in [16] with a histogram of about 100 grains [C-001]. Gaps: annealing time given as 1–2 h and 48 h (A-07); atmosphere unstated; Table 1 densities 22.5 and 26.3 g/cm³ (A-03); microstructure values mutually incompatible (A-04); grain size reported as < 1 μm, > 2.2 μm and 1.05 μm (A-05, E-09); whether the Nb-rich periphery ("cocoon") is in the measured strips is not stated (A-08).

**Claims affected.** A-03, A-04, A-05, A-07, A-08, A-10, D-08, E-08, E-09, F-02.

**What would close it.** Re-measured strip geometry and mass; EDS of the strips; SEM statistics with counts and areas; statement of whether the periphery was removed.

## Topic 2: dc magnetometry (M(T), M(H))

**What the paper does.** ZFC/FC M(T) of Cu10 at 15–150 Oe (Figs 1–2); M(H) loops of Cu10 at 3 K and Cu20 at 2 K (Figs 9–13); characteristic fields read from features of the loops; H–T diagrams (Figs 7–8).

**What standard practice requires.** Moment normalized to volume with demagnetization correction; remanent-field correction of the magnet at low fields, especially after high-field excursions; defined criteria for each characteristic field with uncertainties; one figure per measurement, with any replot declared. In two-step systems, both lines tracked in field and compared with theory [C-007, C-008].

**Assessment.** Gap. Sound: ZFC and FC are both shown, and the two-step transition is visible and moves with field (B-01, B-02). Gaps: Figs 9, 12, 13 (same sample, 2 K) differ by factors of 10–100 in moment and in feature positions, and Fig 12's caption names the other sample (B-07); 0.01 Oe precision without uncertainty or criterion; no remanent-field correction stated for the MPMS; H–T diagram of Cu10 inconsistent with its M(T) curves (B-09).

**Claims affected.** B-07, B-08, B-09, C-04, C-06, E-05.

**What would close it.** Raw M(H) files with run identifiers; magnet reset/remanence correction; criteria and uncertainties; the (H, T) point table behind Figs 7–8.

## Topic 3: ac susceptibility

**What the paper does.** χ′, χ″(T) of Cu20 at Hdc = 1, 2, 3, 5 Oe, hac = 5 Oe, 75 Hz (Figs 3–6).

**What standard practice requires.** χ in normalized units; hac small compared with the fields of interest (here hac equals or exceeds Hdc, so the "field dependence" is at a total field varying between Hdc ± 5 Oe); comparison of χ- and R-derived phase boundaries [C-014].

**Assessment.** Gap. Sound: constant frequency and amplitude across runs; a two-step χ′ is clear. Gaps: unnormalized χ′ whose low-T values do not decrease monotonically with field (B-05); χ″ peaks absent (B-06); 0.33 K shift of the "intragranular" onset over 4 Oe, inconsistent with the paper's own Hc2 slope (B-04), suggesting run-to-run temperature offsets.

**Claims affected.** B-04, B-05, B-06, C-10.

**What would close it.** Normalized χ, repeat runs at fixed field, smaller hac, χ″ with background removed.

## Topic 4: Field and temperature calibration

**What the paper does.** Residual field of the PPMS magnet at nominal zero measured twice with a 10-bridge Hall sensor (0.19, 0.23 Oe), mean subtracted (Sec II.III). Thermometry not described.

**What standard practice requires.** Sensor calibration against a reference; uncertainty; calibration across the field range used and after field excursions; the same for the magnetometer; thermometer calibration and reproducibility, particularly when TcJ shifts of 0.1–0.5 K are interpreted (JCGM-type uncertainty budgets; the core card's benchmark).

**Assessment.** Gap. Sound: the paper checked the zero-field offset of the transport magnet rather than trusting the nominal value. Gaps: no uncertainties, no field-dependent calibration, no statement for the MPMS, no thermometry information (D-01, B-04). For an oscillation period of 24 Oe, a remanent field of a few oersted shifts the pattern but not its period; for the 0.01 Oe precision of Hc1J/Hc2J it is decisive.

**Claims affected.** D-01, B-04, B-07, E-02, E-05.

**What would close it.** The calibration record and uncertainty for each run.

## Topic 5: Transport and critical-current extraction

**What the paper does.** ac resistance R(T, H, θ) (Figs 14–15); I–V at 2 K and 4 K with a 10⁻⁷ V criterion (Figs 16–18); Jc from Ic and Table 1; Ic(H) diagram (not shown).

**What standard practice requires.** Contact geometry, current direction relative to field, measurement current and frequency; I–V offsets removed; consistent units; Ic(H) for both field signs with sweep history; Ic criterion robustness; the Ic(H) data themselves [C-003].

**Assessment.** Gap. Sound: a voltage criterion is stated and applied; angular R(T) families were taken at three orientations; resistive onset clearly read (D-02). Gaps: Figs 17 and 18 disagree at 4 K by a factor ≈ 4 in Ic and in its field dependence, and the current units change between panels (D-09); Jc values inconsistent with Fig 16 and Table 1, and Cu10 transport data absent (D-08); θ undefined (D-03); the Ic(H) figure, on which the headline rests, is missing (E-01, E-02).

**Claims affected.** D-03, D-08, D-09, E-01, E-02, E-03, E-04, E-05, E-06.

**What would close it.** Raw I–V files, Ic(H) table and plot with errors, contact geometry.

## Topic 6: Model fitting and derived parameters

**What the paper does.** Closed-form estimates of U, ξ, λ, κ, EJ (Eqs 4–18, 31–37); Maxwell mixture formula (Eqs 21–26); Rosenblatt model for Ic(H) with exponent changed from 1/2 to 2, R/λc set to 1.5, H1 from a 4 K M×H curve; flux-period area and diameter (Eqs 57–62).

**What standard practice requires.** Derived values reproducible from stated inputs with uncertainties carried through (JCGM; P-4, P-17); a model fitted in its published form, parameters fitted or independently measured with uncertainties, residuals shown [C-002, C-003].

**Assessment.** Gap. Sound: several simple calculations are arithmetically right (Eqs 26, 32–35, 59, 62's final value; κ = 535.94/187.5). Gaps: ξ(2 K) and ξJ not reproducible from Eq 12 (C-04); λ is an average of an estimate and a literature value (C-05); C-03's "21 Å" is 210 Å; Eq 20 off by 10; EJ^MXT uses the wrong transition (C-10); the Ic(H) fit modifies the model and fixes parameters by assertion (E-06, E-07, F-07). No uncertainty on any derived value.

**Claims affected.** C-01 to C-10, D-05, D-06, E-06, E-07, E-08, F-03, F-07.

**What would close it.** A table of inputs and outputs with uncertainties; the unmodified model fitted with free parameters and residuals.

## Topic 7: Consistency between techniques

**What the paper does.** Combines M(T) on Cu10, χac and transport on Cu20, and M(H) on both, into one picture.

**What standard practice requires.** The same quantity (Tc, TcJ, fields) measured by two techniques on the same sample, agreeing within stated uncertainty [C-014].

**Assessment.** Gap. Each technique was applied to only one of the two samples for the temperature sweeps, so no Tc or TcJ is compared on the same sample by two methods. Where comparisons are possible they disagree: Tc 8.2 K (R, Cu20) vs 7.64 K (χ, Cu20) vs 7.4 K (M, Cu10) vs ≈ 6 K (Fig 7, Cu10) (B-03, B-09); Hc1J 99.93 Oe (Fig 13) vs ≈ 35 Oe (Fig 9) for the same sample and temperature (B-07).

**Claims affected.** B-03, B-07, B-09, F-01, F-03.

**What would close it.** All techniques on one strip, with the same thermometry.

## Topic 8: Statistics, replication and availability

**What the paper does.** One sample per composition shown, out of "more than 50" prepared; single runs; no uncertainties except masses and Tc,Nb; no data or code statement; "supplementary material" section is an internal note; several figures cited do not exist ("figure 19", "figure 26", "graph 25", "Ref. [XX]").

**What standard practice requires.** Number of independent samples and runs per result, selection rule for the samples shown, uncertainties, data availability (core cards C-STATISTICS, C-AVAILABILITY; FAIR and reproducibility benchmarks named there).

**Assessment.** Gap. No replication; selection of 2 of > 50 samples not explained; the key Ic(H) figure and calibration data are not available; no data deposit.

**Claims affected.** A-10, E-01 to E-06, all quantitative claims.

**What would close it.** A second sample per composition, a stated selection rule, and a data deposit with the raw M, χ, R and I–V files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | A-02, E-06, E-07; Topic 6 |
| P-3 | Uncertainties stated | departs | A-04, B-07, D-01, E-02; Topic 6 |
| P-4 | Uncertainties propagated | departs | C-02, C-04, C-06, E-08; Topic 6 |
| P-5 | Instrument calibration described | departs | D-01, B-04; Topic 4 |
| P-6 | Control comparison | departs | E-01, E-03, F-02 |
| P-7 | Protection against expectation | departs | E-06, F-07 |
| P-8 | Alternatives tested | departs | A-08, B-08, C-08, E-03, E-04, F-02 |
| P-9 | Processing steps described | departs | B-01, B-05, B-07, D-09; Topics 2–3 |
| P-10 | Unprocessed data shown | departs | D-09, E-01, E-02 |
| P-11 | Robust to processing choices | departs | D-09, E-06, F-07 |
| P-12 | Tier-3 evidence strength | departs | D-05, F-06 |
| P-13 | Independent lines of evidence | departs in part (two-step: complies; oscillations: departs) | B-01, B-03, E-03, F-01, F-03; Topic 7 |
| P-14 | Conclusions match results | departs | A-09, A-10, C-01, D-05, F-01, F-04 |
| P-15 | Values beyond established limits | departs | D-05, C-07 |
| P-16 | Same value everywhere | departs | A-03, A-04, A-05, A-07, B-07, B-09, C-10, D-08, D-09, E-09 |
| P-17 | Numbers recomputable | departs | A-03, A-04, C-03, C-04, D-05, D-06, D-08 |
| P-18 | Figures show what text says | departs | A-06, B-05, B-06, D-03, F-11 |
| P-19 | Separate panels separate data | departs | B-07 (Figs 12/13), D-09 (Fig 18 panels) |
| P-20 | Sample size stated | departs | A-10, B-01; Topic 8 |
| P-21 | Effect sizes not thresholds | departs | E-06 |
| P-22 | Analysis choices disclosed | departs | A-09, A-10; Topic 8 |
| P-23 | Scatter fits the measurement | not enough detail to tell | E-02 (data not shown) |
| P-24 | Ic(H) vs model, parameters not tuned | departs | E-01, E-06, F-03 |
| P-25 | Two-step lines vs Josephson theory | departs | F-02 |
| P-26 | Percolation vs Josephson coupling | departs | F-02, A-09 |
| P-27 | χ and R phase boundaries compared | departs | B-03; Topic 7 |
| P-28 | Nb parameters vs pure Nb with source | departs | C-02, C-05, C-07, C-08, C-09 |

## Effect on verdicts

No verdict changed.
