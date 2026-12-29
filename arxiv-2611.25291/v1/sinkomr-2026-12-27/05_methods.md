# Phase 5: Methods deep-dive

## Topic 1: Crystals and orientation
**What the paper does.** X-ray screened untwinned platelets, short air exposure, one crystal for ac* and ab, another for bc* (Sec. II, III B, App. A).
**What standard practice requires.** Characterized single crystals, stated orientation accuracy.
**Assessment.** Sound: diffraction is shown and the air sensitivity is addressed. Gap: the crystal used at 35 T and its tilt angle are not given, only "within a few degrees".
**Claims affected.** E-01, E-02.
**What would close it.** Identify the crystal and measure the tilt.

## Topic 2: Low-field torque magnetometry
**What the paper does.** Piezocantilever rotation scans in three planes, both rotation senses, above and below T_N (Figs. 1–5).
**What standard practice requires.** A control above the transition, hysteresis shown, offset treatment stated.
**Assessment.** Sound: the above-T_N control, both senses, field dependence and a misalignment model are all shown. Gap: arbitrary units, so no moment or susceptibility value can be extracted.
**Claims affected.** C-01, D-04.
**What would close it.** Cantilever calibration and sample mass, or magnetization on the same crystals.

## Topic 3: Mean-field model and its comparison with data
**What the paper does.** T = 0 mean field, J from powder neutrons, D and g chosen from constraints (Sec. VI, Table II).
**What standard practice requires.** Evaluate at the data temperature or far below T_N; examine degeneracies [unverified judgement].
**Assessment.** Sound: the calculation reproduces (reviewer's rebuild, `reviewer_model.py.txt`; run with `torque`, `finiteT`, `spinflop`, `metastable`, `gstagger`, `gfinite`). Gaps: (i) fit of D at T = 0 to data at 0.98 T_N; (ii) staggered g_xz not separated from DM.

Model used in the rebuild: E per Pr(1)+Pr(2) pair = 3 S1·J·S2 − µB B·(g1 S1 + g2 S2), S = 1/2, J = [[Jx,0,−D],[0,Jx,0],[D,0,Jz]] (meV); <S> = ½ tanh(h/2k_BT) along h = −∂E/∂S; torque per site = µB Σ(g S)·dB/dθ / 2. Mean-field T_N for this set is 11.26 K; data temperatures were mapped by T/T_N with T_N = 4.6 K.

| Quantity (4 T) | data | T=0, D=0.05 | T=0.978 T_N, D=0.05 | T=0.978 T_N, D=0.10 / 0.13 |
|---|---|---|---|---|
| p2p ac* / p2p ab | 2.47 | 2.43 | 4.49 | 2.53 / 2.08 |
| ac* half-jump / half-p2p | ≈0.47 | 0.43 | 0.22 | 0.38 / 0.45 |

**Claims affected.** D-02, D-03, E-02.
**What would close it.** Finite-temperature fit; site-resolved g tensor or single-crystal spin waves.

## Topic 4: High-field torque and temperature sweeps
**What the paper does.** Raw voltage versus field and temperature, derivative peaks, one anomaly per field scan (Sec. VII, Fig. 11, App. C).
**What standard practice requires.** Angle dependence for spin-reorientation identification [C-003]; stated peak-selection rule; temperature calibration with uncertainty.
**Assessment.** Sound: raw signal and hysteresis loops are shown. Gaps: one orientation; the second dip at 3.05 K set aside; extrapolation form arbitrary; thermometer offset measured at one temperature.
**Claims affected.** A-03, E-02, E-03, E-04.
**What would close it.** Tilt series, lower temperature, a second probe.

## Topic 5: Uncertainty, reproducibility and availability
**What the paper does.** Quotes 4.56(1), 4.5(1), 5.4(1) K; no uncertainties on fields or Table II; no data or code statement.
**What standard practice requires.** Uncertainties on derived values; a data statement.
**Assessment.** Gap.
**Claims affected.** A-03, D-03, E-03.
**What would close it.** Uncertainty budget; deposit of torque traces and solver.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 5 |
| P-2 | uncertainties carried through | departs | A-03, D-03, E-03 |
| P-3 | calibration described | departs | A-02, A-03 |
| P-4 | control where effect absent | complies at low field; not shown at high field | B-03, Topic 4 |
| P-5 | alternatives tested by measurement | departs | D-02, E-02 |
| P-6 | processing described | complies | E-01 |
| P-7 | independent evidence | not enough for high field | C-02, E-02 |
| P-8 | internal agreement | departs (Fig. 8 caption) | D-01 |
| P-9 | numbers recomputable | complies | D-01, D-05, D-06 |
| P-10 | number of crystals | not enough detail to tell | B-03, E-01 |
| P-11 | analysis choices disclosed | complies in part | E-01, E-03 |
| P-12 | cantilever and mounting artefacts | not enough detail to tell | E-01 |
| P-13 | angle dependence of spin-flop | departs | E-02 |
| P-14 | model at data temperature | departs | D-03, E-02 |
| P-15 | degenerate parameters examined | departs | D-02 |

## Effect on verdicts
No verdict changed.
