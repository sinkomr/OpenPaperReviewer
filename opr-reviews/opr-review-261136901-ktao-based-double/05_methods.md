# Phase 5: Methods deep-dive

## Topic 1: Electron counting in Device D2

**What the paper does.** Assigns (0,0) from the absence of further transitions in the lower-left of a transport map (dG/dVSG versus VSG and VBG, 50 mK, 12 T; Fig. 4c, d, p. 7). No charge sensor, no bias spectroscopy of the first transitions.

**What standard practice requires.** An independent count, usually a charge sensor, because transport lines vanish once tunnel rates fall below the current resolution [C-010]; double-dot line edges are visible only through cotunneling, which is suppressed as barriers close [C-009].

**Assessment.** Gap. The measured window is one to three periods wide beyond the last visible lines, and line intensity falls toward the lower left, so loss of visibility is not excluded. This is the paper's central claim.

**Claims affected.** E-03, E-04, E-06, F-01, F-02, F-04, F-06.

**What would close it.** A sketched charge sensor beside the dots, or finite-bias spectroscopy showing the addition energies of the first electrons and transitions persisting as barriers are opened.

## Topic 2: Identifying the islands as a series double dot

**What the paper does.** Assigns line families to left and right dots by their gate-coupling ratios and the gate geometry (D1, pp. 5–6; D2, p. 7). No device image of D1; no bias triangles; no interdot coupling measured.

**What standard practice requires.** Triple points and bias triangles, honeycomb evolution with barrier gate, lever-arm matrix from finite-bias data [C-009].

**Assessment.** Gap. Full-length lines of both families, with no resolved triple-point splitting, also fit parallel islands or an unintended island; the paper itself invokes an accidental dot in S1 (B-07).

**Claims affected.** D-02, D-04, E-02, E-05, C-02.

**What would close it.** Finite-bias maps around one crossing of the two families.

## Topic 3: Single-dot characterization (S1)

**What the paper does.** Coulomb diamonds at 0 T and 0–18 T (Fig. 1, Fig. S2), parameters for four diamonds at 18 T (Table S1), interpretation of internal lines via [52].

**What standard practice requires.** EC, lever arm and level spacing with uncertainties, regular closing diamonds, temperature dependence [C-010].

**Assessment.** Sound in part: EC and α are given and internally consistent (B-08), the cotunneling interpretation follows [C-003], and the field series excludes a pairing transition like that of [C-006]. Gap: diamonds do not close over much of the range and no uncertainties or extraction procedure are given.

**Claims affected.** B-01, B-07, B-08.

**What would close it.** Stated extraction method with uncertainties; temperature dependence; a second-gate map to locate the accidental dot.

## Topic 4: Measurement chain and thermometry

**What the paper does.** States mixing-chamber or "base" temperatures (20 and 50 mK) and fields. Measurement electronics, excitation, filtering, how derivatives were obtained, and what "four-terminal" means for a dot are not stated.

**What standard practice requires.** Excitation amplitude and frequency, lock-in output plotted, electron temperature measured in the same setup (cards T-LOW-NOISE-ELECTRONICS, T-CRYOGENICS-THERMOMETRY).

**Assessment.** Gap (not enough detail). It does not by itself overturn a claim, but it prevents judging line widths and the resolution against which absent lines (Topic 1) are judged.

**Claims affected.** B-01, E-03.

**What would close it.** A measurement-setup paragraph and an electron-temperature estimate (e.g. from Coulomb-peak widths).

## Topic 5: Fitting and processing of stability maps

**What the paper does.** Straight-line fits to line families (Figs. 2, 3, 4d); "median slopes" for D1; points in Fig. 4d "from experimental data", selection unstated; a "constant-interaction fit" that is a set of independent straight lines; derivative maps only, no raw conductance.

**What standard practice requires.** Stated selection and fit procedure, uncertainties, residuals; raw data alongside derivatives (cards C-PROCESSING, T-MODEL-FITTING).

**Assessment.** Gap for disclosure; the slopes themselves are reproduced by the reviewer's readings to within the reading uncertainty (C-01, D-01, E-01).

**Claims affected.** D-01, E-01, D-04.

**What would close it.** Fit tables with uncertainties, the region-I slope for D1, and raw G maps.

## Topic 6: Replication and the material comparison

**What the paper does.** One device for each result (S1, S2, D1, D2); "this trend holds across different cooldowns" without data; KTO said to be "much more uniform, local, and reproducible" than STO.

**What standard practice requires.** Device yield and spread, several cooldowns, like-for-like comparison for a material claim (card T-REPRODUCIBILITY-ACROSS-SAMPLES).

**Assessment.** Gap.

**Claims affected.** A-04, C-04, F-02.

**What would close it.** Number of devices written and measured, lever arms per device and cooldown, and a matched STO comparison.

## Topic 7: Permittivity and capacitance consistency

**What the paper does.** Cites εr ~5000 (A-03) and argues that high permittivity will screen charge noise (F-05); reports CΣ = 160–355 aF for 60–80 nm islands (Table S1).

**What standard practice requires.** Quantities obtained in different ways should agree in scale.

**Assessment.** Gap, acknowledged qualitatively by the paper (p. 8). The isolated-disk estimate C = 8ε0εeff r gives εeff ≈ 57–167 for r = 30–40 nm, i.e. 1–3 % of the bulk value, so the screening argument cannot be carried over from bulk values.

**Claims affected.** F-05, A-02.

**What would close it.** An electrostatic model of the written island giving εeff, or a measured charge-noise spectrum.

## Topic 8: Availability

**What the paper does.** "The data shown in this paper will be provided with this paper"; none attached to v1; additional data on request; no code statement. Fig. S3 is listed but absent.

**Assessment.** Gap.

**Claims affected.** C-04 (possibly), all quantitative claims for re-analysis.

**What would close it.** Deposit the data and the missing Fig. S3.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 5; B-08, D-01, E-01 |
| P-3 | Same value everywhere | departs | D-04 (abstract "back-gate" vs two side gates); (100)/(001) notation, cosmetic |
| P-4 | Derived numbers recompute | complies | B-08 (one 0.7 % row mismatch), C-01, E-01 |
| P-5 | Figures show text's claims | complies | B-02, D-03; region I slope noted in D-04 |
| P-6 | Null comparison for locality | departs | C-02 |
| P-7 | Alternatives tested | departs | B-07, D-02, D-04, E-03, F-02 |
| P-8 | Independent lines of evidence | departs | E-03; Topic 1 |
| P-9 | Conclusions match results | departs | D-04, F-01, F-06 |
| P-10 | Raw data alongside derivatives | departs | Topic 5 |
| P-11 | Robust to processing | not enough detail to tell | Topic 5 |
| P-12 | Devices and cooldowns | departs | A-04, C-04; Topic 6 |
| P-13 | Representative data disclosed | not enough detail to tell | Topic 6 |
| P-14 | Uncertainties stated | departs | B-08, D-01, E-01 (only Fig. 2 has ±) |
| P-15 | Coulomb-blockade conditions | not enough detail to tell | B-01; Topic 3 |
| P-16 | Independent electron count | departs | E-03; Topic 1 |
| P-17 | Electron temperature | not enough detail to tell | Topic 4 |
| P-18 | Filtering and thermalization | not enough detail to tell | Topic 4 |
| P-19 | Measurement chain stated | not enough detail to tell | Topic 4 |
| P-20 | Fit model and uncertainties | departs | Topic 5 |
| P-21 | Preparation details | not enough detail to tell | A-02; Topic 6 |
| P-22 | c-AFM tip and monitoring | complies | Methods p. 9 (tip resistor, humidity, conductance monitored); A-02 |
| P-23 | Growth conditions | not enough detail to tell | A-01 (delegated to [42, 50]) |
| P-24 | Interface vs substrate | not enough detail to tell | A-01 |
| P-25 | Series double dot consistent | departs | D-02, E-05; Topic 2 |
| P-26 | First-electron addition energies | departs | E-03 |
| P-27 | Singlet-triplet ingredients | departs | F-04 |

## Effect on verdicts

No verdict changed.
