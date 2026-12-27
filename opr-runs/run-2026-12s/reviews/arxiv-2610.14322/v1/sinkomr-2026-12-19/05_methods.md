# Phase 5: Methods deep-dive

## Topic 1: DC switching characterization (Fig. 2, 3, S3)

**What the paper does.** A Keysight B1500A sweeps the top electrode (positive = set) slowly, bottom electrode grounded, at room temperature in ambient (p. 15–16, 36). One 50 µm Ag device is cycled 1000 times; set/reset voltages and HRS/LRS conductance at 0.2 V are histogrammed (Fig. 2c–e); 15 devices give Gmax and Gmin (Fig. 2g); Fig. 2b shows ten cycles up to cycle 200, Fig. S3 nine cycles up to 401.

**What standard practice requires.** The switching literature reports compliance current and sweep conditions, the first sweep of virgin devices, and device-to-device statistics (P-24, P-6; C-008, C-009 are reviews describing electroforming and filament mechanisms).

**Assessment.** Gap. The data are rich (1000 cycles, 15 devices) and the first plotted cycle is included. Missing: compliance current (LRS currents reach ≈ 40 mA with no plateau), sweep rate and step, whether the device was virgin and what happened before the plotted cycles, series resistance of the bottom contact (LRS ≈ 15 Ω), and the measurement of Fig. 2g. Fig. 2f's HRS level (≈ 7–8 mS) lies above the HRS histogram of the same figure (≤ 6 mS).

**Claims affected.** B-01, B-03, B-04, B-05, B-07, D-02.

**What would close it.** A table of sweep conditions; first sweeps of several virgin devices with compliance stated; a four-terminal or series-resistance correction.

## Topic 2: Pulsed LTP/LTD characterization (Fig. 4, S4)

**What the paper does.** WGFMU pulses of ±0.3 V, 200 ns, 30 positive then 30 negative, eight cycles, on "the same device in Figure 2(a)" (p. 21; Fig. 2a is only the device schematic, so it is not clear whether this is the device cycled in Fig. 2b–e). Mean/min/max, a heat map and one normalized cycle are shown, and one cycle is fitted (Eqs. 1, 2).

**What standard practice requires.** Read voltage and timing stated; several devices; distinguishability of levels from the spread (P-28, P-29, P-20; C-010 treats non-linearity as the device figure of merit).

**Assessment.** Gap with a sound core. The LTP trace is gradual; the eight-cycle min–max band on the plateau is ≈ +17 to +24 / −12 to −17 % of the mean (re-measured in Phase 7, ±5 %; first read as +14/−6 %). Not stated: read scheme, delay after pulse, order of measurements on the device, device history. One device and eight cycles. Fig. S4 shows other pulse widths and amplitudes with less abrupt LTD at ±0.3 V, 500 ns (Table ST4 omits the ±0.2 V, 200 ns curve in Fig. S4a). Only the 8th cycle is fitted.

**Claims affected.** D-01 to D-08, E-01.

**What would close it.** Read scheme and order; cycles and devices statistics per pulse number; an LTD branch operating gradually.

## Topic 3: Retention (Fig. 2f, 4d)

**What the paper does.** Binary states are monitored 10^4 s at 0.2 V; 15 of 30 intermediate states for 10^3 s (Fig. 4d), room temperature.

**What standard practice requires.** Retention to a stated criterion, usually with elevated temperature and extrapolation, and per-state drift values (P-26; C-012 discusses stability of states).

**Assessment.** Sound as a demonstration that the states do not relax within 10^3–10^4 s the way the cited volatile states do (decay in ≈ 100–400 s). Gap in quantification: Fig. 4d is a perspective 3D plot from which drift cannot be read; the 15 states are "selected"; read conditions are not stated; "non-volatility" in the paper means 10^3 s (17 min).

**Claims affected.** B-07, D-05.

**What would close it.** A 2D plot with all 30 states, drift coefficients, and a stated read protocol; optionally a measurement at 85 °C.

## Topic 4: Film characterization: XRD, XRR, XPS (Fig. 1)

**What the paper does.** XRD with five labelled lines, XRR with a fitted 17 nm thickness, XPS survey, Ni 2p and O 1s fits on the bare film before Ag deposition (p. 10–15, 36).

**What standard practice requires.** Peak positions fitted and compared with a reference; XRR thickness with uncertainty and a second method; XPS with stated charge reference, constraints, completeness of the area table, and for a defect claim a second technique (P-31, P-32, P-5, P-9, P-11).

**Assessment.** Gap. Strengths: the instruments and scan parameters are given (p. 36); the XRD shows the expected phases; the XPS fits are shown. Gaps: plotted peak positions differ from the text by 1–2° (Fig. 1b); XRR plot extends beyond the stated range and the fit has no quality measure; Table 3 omits the Ni(OH)2 component (≈ 21.6 % of the area, by difference); fit constraints and the C 1s referencing are not stated; the C 1s scan said to be in Section S3 is absent; the film surface is hydroxylated and was measured before electrode deposition.

**Claims affected.** A-01 to A-06, C-01, B-08.

**What would close it.** Fitted peak table, XRR uncertainty and cross-section TEM, complete XPS table with constraints, and a second defect probe.

## Topic 5: Conduction-mechanism analysis (Fig. 3)

**What the paper does.** Log–log slopes of the set and reset branches divided into four regimes; ln I against V^1/2 for regime II; slopes tracked for about ten cycles.

**What standard practice requires.** Mechanism assignments with temperature dependence or independent parameters, fits over a stated range, and exclusion of the switching jump (P-27; C-008, C-009).

**Assessment.** Gap. The Ohmic assignments are sound. The Schottky test is not discriminating over a factor of 1.8 in V^1/2 (calculated deviation of a V^1.2 power law from a straight line ≈ 0.1 in ln I) and the slope implies εr ≈ 3.2 for a uniform field across 17 nm (2.7–3.8 for slope 6.3 ± 0.5). Regime III lies on the abrupt set/reset step.

**Claims affected.** C-02 to C-04.

**What would close it.** Temperature-dependent I–V with Arrhenius analysis; a fit of the HRS branch below the set voltage to an SCLC form.

## Topic 6: Neural-network simulation (Sec. 2.3, 3.4, Fig. 5, 6)

**What the paper does.** Keras MLP and CNN trained at 32-bit float; weights mapped to 2–5 bits with LTP non-linearity αp; test accuracy shown as a heat map over αp and bits; the measured αp (3.35) is marked.

**What standard practice requires.** Floating-point baseline, repeated runs, variation and noise included, weight-mapping details (P-30; C-010 and C-018 describe NeuroSim variation features).

**Assessment.** Gap with a sound core. The heat map is a clear way to show the dependence on non-linearity and bit count and the circled cells follow from the stated αp. Missing: baseline, repeats (non-monotonic neighbouring cells suggest single runs), variation, negative-weight scheme, on/off ratio, code.

**Claims affected.** E-01 to E-04.

**What would close it.** As listed under E-01.

## Topic 7: Statistics, uncertainty and internal consistency

**What the paper does.** Reports σ, μ and σ/μ for histograms (Fig. 2c–e, g) and min/mean/max for pulse data; no uncertainty on thickness, areas, αp or accuracies; tables of prior work.

**What standard practice requires.** Uncertainties on headline quantities; the unit of replication named; consistent numbers (P-3, P-16, P-17, P-20 to P-23; JCGM-type guidance in the cards).

**Assessment.** Mixed. The histogram statistics recompute (σ/μ values reproduce: 0.345, 0.187, 0.584, 0.497). Departures: "≈ 23 times" against 26 (B-09); "very low" device-to-device variation against σ/μ ≈ 0.5–0.58 (B-05); LTP "more sudden" against Fig. 4b (D-07); Table 1 rows that disagree with Table 2 and ST1 (F-08); the HRS level of Fig. 2f against Fig. 2d. Replication: pulse data and retention come from one device.

**Claims affected.** B-03 to B-09, D-04, D-07, F-03, F-08.

**What would close it.** A single consistent set of numbers and the correction of the statements named.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Supporting Information (Fig. S1–S4, Tables ST1–ST4) is appended; no data or code statement; one mentioned supplementary item (C 1s scan) is missing.

**What standard practice requires.** A data statement and a route to the data and the simulation code (P-1, P-2).

**Assessment.** Gap. The method details of fabrication are unusually complete (concentrations, temperatures, times: p. 9–10, Table ST2), which makes the film repeatable; the electrical data and simulation cannot be re-analysed.

**Claims affected.** E-01, E-04, A-05.

**What would close it.** A repository with the cycle data, pulse data, XPS spectra and simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Code/analysis repeatable | departs | Topic 6, 8; E-04 |
| P-3 | Uncertainty on headline quantities | departs | A-03, D-03, Topic 7 |
| P-4 | Uncertainty carried into derived values | departs | D-03, B-10 |
| P-5 | Calibration described | not enough detail to tell | Topic 4; A-01 |
| P-6 | Control where effect is absent | departs | B-01, D-02 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 7 (device and state selection unstated) |
| P-8 | Alternatives tested by measurement | departs | C-01, A-05 |
| P-9 | Processing steps described | departs | A-03, A-04, Topic 4 |
| P-10 | Raw data shown | departs | D-05 (3D plot); Topic 3 |
| P-11 | Robustness to processing choices | departs | A-04, C-03 |
| P-12 | Evidence proportionate for tier-3 | not applicable | no tier-3 claims |
| P-13 | Independent lines of evidence | departs | A-05, C-01, B-01 |
| P-14 | Conclusions match results | departs | F-02, B-10, D-01 |
| P-15 | Values beyond limits | not applicable | no value found beyond an established limit |
| P-16 | Same values everywhere | departs | B-09, F-08, Topic 7 |
| P-17 | Numbers recompute | departs | B-09; the other recomputed values agree |
| P-18 | Figures show what text says | departs | A-01, D-07, D-05 |
| P-19 | Separate measurements show different data | complies | Fig. 2d–f, 4a–c compared; no repeated trace found |
| P-20 | Unit of replication stated and adequate | departs | D-02, D-05, Topic 2 |
| P-21 | Effect sizes with uncertainty | departs | E-01, B-04 |
| P-22 | Analysis choices disclosed | departs | D-05 (selection of 15 states), B-04 |
| P-23 | Scatter fits the measurement | complies | histograms and Fig. 4a plateau band are plausible for the noise; no over-smooth data seen |
| P-24 | Virgin first sweep, compliance, as-fabricated resistance | departs | B-01, D-02 |
| P-25 | ECM vs VCM distinguished | departs | C-01 |
| P-26 | Retention duration and drift | departs | D-05, B-07 |
| P-27 | Conduction-mechanism analysis adequate | departs | C-03, C-04 |
| P-28 | Distinguishable levels, LTD analog | departs | D-01, D-03 |
| P-29 | Read scheme for pulse mode | not enough detail to tell | Topic 2 |
| P-30 | NN baseline, variation, mapping | departs | E-01 |
| P-31 | XPS assignment and fit | departs | A-04, A-05 |
| P-32 | XRD positions and phase | departs | A-01 |
| P-33 | Prior-art rows and statements | departs | F-01, F-03, F-04, F-08 |

## Effect on verdicts

No verdict changed.
