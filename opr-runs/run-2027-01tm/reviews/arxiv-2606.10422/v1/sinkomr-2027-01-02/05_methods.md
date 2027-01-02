# Methods deep-dive

## Topic 1: Samples and twist angle

**What the paper does.** One device (pp.4, 9; ED Fig. 2); twist from Landau fan and ν = −1 peaks (ED Fig. 5).
**What standard practice requires.** Twist angle and its uniformity stated; replication for headline effects.
**Assessment.** Sound for the average angle (3.92–3.95°, two interfaces separately estimated, a strength). Gap: one device; supermoiré-scale uniformity (70 nm) is not characterized, and contact-pair dependence is not shown.
**Claims affected.** D-05, F-02.
**What would close it.** Second device; other contact pairs; local probe.

## Topic 2: Magnetotransport and Hall signals

**What the paper does.** Lock-in below 20 Hz, current below 10 nA; Fig. 4 symmetrized; Figs. 2–3 sweeps shown in both directions.
**What standard practice requires.** Stated Hall sign convention, geometry, antisymmetrization, and linearity checks for resistances near h/e² and above.
**Assessment.** Gap: geometry and contacts unstated; no sign convention (ED Fig. 9 disagrees with Figs. 2–3); processing of Figs. 2–3 unstated; no current dependence. At 10 nA and 100 kΩ the bias would be 1 mV, about 11 K in energy, although the actual current at those points is not given. Sweeps in both directions are a strength.
**Claims affected.** C-02, C-05, E-03, E-04, E-10.
**What would close it.** I–V curves, convention, contact map.

## Topic 3: Activation and Curie analysis

**What the paper does.** Arrhenius fits (ED Fig. 6) and Arrott-like plot (ED Fig. 7).
**What standard practice requires.** Stated windows, uncertainties, enough range.
**Assessment.** Gap: windows vary with field and cover factors of about 1.7–3 in resistance; Arrott extrapolation from curved data, no remanence at 7 K.
**Claims affected.** D-02, D-03.
**What would close it.** Local activation-energy plot; loops between 4 and 9 K.

## Topic 4: Středa analysis and field-induced state

**What the paper does.** Wannier diagram drawn by eye with a C = +1 line (Fig. 4c).
**What standard practice requires.** A fit with uncertainty and evidence of quantization or incompressibility before naming a Chern insulator.
**Assessment.** The slope is sound (reviewer fit C = 0.96 ± 0.1). Gap: no quantization.
**Claims affected.** E-01, E-03, E-04.
**What would close it.** Rxy plateau or compressibility.

## Topic 5: Calculations and relaxation

**What the paper does.** Continuum bands for rigid commensurate αβ, βα, αα; MLFF-MD relaxation not described.
**What standard practice requires.** Relaxation method and result shown when a conclusion depends on it.
**Assessment.** Band model is reproducible from the Methods (sound). Gap: no relaxation data, no Δ–D conversion, no network or transport model.
**Claims affected.** A-06, C-06, C-07, D-06.
**What would close it.** Publish the relaxed structure and a transport model.

## Topic 6: Availability

**What the paper does.** No data or code statement.
**What standard practice requires.** Data deposit or statement.
**Assessment.** Gap.
**Claims affected.** None directly.
**What would close it.** Deposit raw sweeps and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis detail | departs | Topics 2, 5 |
| P-3 | same values everywhere | departs | E-10, A-05 |
| P-4 | numbers recompute | complies | A-02, E-01 |
| P-5 | figures match text | departs | A-05, C-07, A-03 |
| P-6 | separate data in panels | complies (no duplicates noticed by eye) | Figs. 2–4 |
| P-7 | control without effect | departs | D-05, D-08 |
| P-8 | blinding | not applicable | — |
| P-9 | alternatives tested | departs | D-05, E-04 |
| P-10 | tier-3 strength | departs | D-05, E-04, F-02 |
| P-11 | independent evidence | departs | D-05 |
| P-12 | conclusions match results | departs | F-01, F-02 |
| P-13 | values beyond limits | complies | C-02, E-03 |
| P-14 | processing described | departs | Topic 2 |
| P-15 | raw data shown | not enough detail to tell | Topic 2 |
| P-16 | robustness of processing | not enough detail to tell | Topic 3 |
| P-17 | device number | departs (one, no replication) | Topic 1 |
| P-18 | effect sizes with errors | departs | Topics 3, 4 |
| P-19 | analysis choices | departs | D-02 |
| P-20 | scatter fits noise | complies | Figs. 2–4 |
| P-21 | uncertainties stated | departs | B-03, D-02, D-03 |
| P-22 | uncertainty propagation | departs | B-06 |
| P-23 | gate calibration | complies | Methods p.10 |
| P-24 | quantization for Chern insulator | departs | E-04 |
| P-25 | Hall sign convention | departs | E-10 |
| P-26 | activation range | departs | D-02 |
| P-27 | Tc versus remanence | departs | D-03 |
| P-28 | bias heating | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed.
