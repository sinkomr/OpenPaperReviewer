# Phase 5: Methods deep-dive

## Topic 1: Sommer-Tanner measurement and lumped-element analysis

**What the paper does.** A Corbino disk with a 1.1 MHz (helium) or 750 kHz (neon) drive; lock-in detection of Vx and Vy; the helium response is solved with a Bessel-series model (pool diameter fitted) and also with the lumped circuit (Secs. II, III, Fig. 2). On neon only the lumped model is compared with the data (Fig. 4 inset), and R is taken from the in-phase component through Eq. (5) (Sec. V).

**What standard practice requires.** The Sommer-Tanner response is analysed with the model that describes it, checked by agreement of independent readings (phase and amplitude) and by the omega R C scaling with frequency [16, 17, 19, 20] (record-checked only; judgement unverified).

**Assessment.** Gap. The helium benchmark is sound: the numerical model matches the data and the in-phase and phase-based R agree to about 14% (Fig. 2). On neon the lumped model fails by a factor 5 to 20 in the quadrature component (C-01), the phase-based R is at least about 20 times smaller than the in-phase R (D-01), and neither the full model nor a second frequency is used.

**Claims affected.** C-01, C-02, D-01, D-04, D-06.

**What would close it.** Fit the full electrodynamic model to the neon loci with pool size, C and sigma(T) free; repeat at two or more frequencies and drive amplitudes; show the phase-based R.

## Topic 2: Cross-talk measurement and subtraction

**What the paper does.** Cc measured by a bridge on the empty cell (1.932 pF); the cross-talk of the loaded cell measured during a warming sweep 1.4 to 20 K, and subtracted from the electron sweep at each T (Sec. V). The thermal-history and annealing effects are shown on a different sample (Fig. 3).

**What standard practice requires.** A cross-talk reference reproducible to well below the smallest signal, shown with its uncertainty (P-25; judgement unverified).

**Assessment.** Partly sound. Fig. 3 is clear and shows that annealing reduces the history effect; the smooth R(T) and the 0.1 to 0.15 µV scatter at 20 K bound the random part of the subtraction. Gap: the reproducibility between the reference sweep and the electron sweep is not shown for the transport sample; a residual of 1e-3 in Cc is 1.2 µV against a 0.33 µV signal at 20 K.

**Claims affected.** B-03, B-04, B-05, D-02, D-11.

**What would close it.** The cross-talk before and after the electron sweep, subtracted, as a number in µV.

## Topic 3: Preparation and annealing of solid neon

**What the paper does.** Condensation at about 25 K, cooling to 1.2 K, annealing at 18.2 K (cross-talk sample, 18 + 2 h) or 20 K (transport sample, 36 h); thickness from the capacitance (Eq. 1) (Secs. II, IV, V).

**What standard practice requires.** An independent probe of the film if its state is to be claimed [10] (full text).

**Assessment.** Sound for what is claimed (the paper says it cannot link annealing to morphology, B-06). Gap in documentation: thickness, annealing and low-T amplitude are given for one of the three transport samples; the Fig. 3 sample (1.23 mm) differs from the transport sample (0.78 mm).

**Claims affected.** B-01, B-06, C-03.

**What would close it.** A table of the three samples (d, annealing, Vx maximum, ns, mu).

## Topic 4: Charging and the electron density

**What the paper does.** Thermionic emission from a tungsten filament at 1.2 or 1.4 K with +32 V on the bottom electrodes; ns by complete screening (Eq. 2); VBO set to -32 V (Secs. II, V).

**What standard practice requires.** The density measured independently where screening may fail (for example from magnetoresistance, which the paper proposes) and the effect of the charging process tested (P-29; judgement unverified).

**Assessment.** Gap. The screening density is stated, then rejected by the paper's own analysis (a factor of about 100); there is no independent ns, no bias dependence, no test with helium gas or other filament conditions, and the filament heating of the surface is not discussed. The conclusion about bulk charging is a hypothesis (E-01).

**Claims affected.** C-04, D-06, E-01.

**What would close it.** R against bias voltage (R should scale as 1/ns), magnetoresistance, a run with helium gas.

## Topic 5: Vapor-scattering model and its parameters

**What the paper does.** The helium formula of Saitoh [25] with neon parameters: b = 1.9 nm, A = 1.815e-20 m² (a_s = 0.38 Å from [29]), nG from Eq. (6) with Antoine coefficients from [30] (Sec. V).

**What standard practice requires.** A cited source for each parameter and a stated range of validity (P-27; judgement unverified).

**Assessment.** Gap, in part unverifiable. A and b are uncertain by up to about 10 and 2 to 3 (D-09) and scale ns and mu directly; the Antoine coefficients are 5% below the opened triple-point pressure (D-10); neither [29] nor [30] could be opened. Helium parameters are recomputed correctly (Fig. 2b axis range 0.9 Vs/m² at 2.17 K).

**Claims affected.** D-02, D-04, D-06, D-09, D-10.

**What would close it.** The source passages for a_s and for the vapor-pressure fit with their range.

## Topic 6: Fitting, uncertainty and replication

**What the paper does.** A linear fit of R against mu^-1 to Eq. (7); no uncertainty on Rs, ns/gamma, ns, mu, C or V0; three samples, two of them shown only as symbols (Secs. V, Figs. 4, 5).

**What standard practice requires.** Fit range, weights and uncertainties; propagation of the model assumptions [JCGM 100:2008] (not opened here).

**Assessment.** Gap. The values recompute from the figures (D-03, D-04), but no uncertainty is given and the systematic ones (model structure, A/b, T-dependent Rs) are an order of magnitude. Three samples give mobilities of 94, 41 and 48 m²/Vs and densities of 1.6, 2.2, 2.4e10 m^-2, a useful consistency (factor 2 and 1.5), though the paper does not use it as an error estimate.

**Claims affected.** C-03, D-03, D-04, D-06, D-11.

**What would close it.** Stated fit range and weights; uncertainties from the sample spread and the assumptions.

## Topic 7: Controls, independent lines and availability

**What the paper does.** Helium as a known-system benchmark (sound); no null with electrons removed or with the bias reversed; no frequency or amplitude dependence; no second measurement of ns or mu. No data or code statement; no supplementary material.

**What standard practice requires.** A null for the response, a second method for headline quantities, data availability [FAIR; Munafo et al.] (not opened).

**Assessment.** Gap. The headline numbers (mobility, density) each rest on one analysis chain; the paper itself proposes magnetoresistance and ac measurements as the independent tests (Sec. VI).

**Claims affected.** D-04, D-05, D-06, E-02.

**What would close it.** Magnetoresistance on the same samples; deposit the Vx, Vy and cross-talk traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 6; D-03 |
| P-3 | Uncertainties stated | departs | Topics 5, 6; A-01, D-03 |
| P-4 | Uncertainties carried through | departs | Topic 6; D-04, D-06 |
| P-5 | Calibration described | not enough detail to tell | Topic 2; A-01, B-05 |
| P-6 | Null with electrons absent | departs | Topic 7 |
| P-7 | Alternatives tested | departs | D-02, D-06, D-07, E-01 |
| P-8 | Every processing step described | not enough detail to tell | Topic 2; B-05, D-01 |
| P-9 | Unprocessed data shown | departs | Topic 2; B-05 |
| P-10 | Robust to processing choices | not enough detail to tell | C-05, D-02, D-11 |
| P-11 | Evidence in proportion to claim | departs | D-04, D-05 |
| P-12 | Independent lines of evidence | departs | Topics 1, 7; D-01, D-06 |
| P-13 | Conclusions match results | departs | E-02, C-02 |
| P-14 | Values beyond limits | complies (the mobility 10 times earlier values is acknowledged and discussed) | D-04, D-05 |
| P-15 | Same samples and values everywhere | departs (1.2 vs 1.4 K; 2.3 vs 2.17 K; 2.7 vs 2.8e12; sample details) | C-03, C-04; Topic 3 |
| P-16 | Numbers recompute | complies, with two exceptions (2.7 vs 2.82e12 m^-2; 7e-3 vs 0.4%) | C-04, B-04, D-03 |
| P-17 | Figures show what text says | departs (Fig. 3 does not show the 7e-3; Fig. 2 caption 2.3 K) | B-04 |
| P-18 | Separate measurements, separate data | complies (three samples differ in shape and size) | C-03 |
| P-19 | Independent samples stated | departs | C-03, Topic 3 |
| P-20 | Effect sizes with uncertainty | departs | Topic 6 |
| P-21 | Analysis choices disclosed | departs (fit range, which sample shown) | D-02, D-03 |
| P-22 | Scatter fits the measurement | complies (scatter at 19 to 20 K consistent with the sub-µV signal) | D-02, B-05 |
| P-23 | Lumped analysis validated where used | departs | Topic 1; D-01 |
| P-24 | Frequency and amplitude dependence | departs | D-01 |
| P-25 | Cross-talk reproducibility | not enough detail to tell | Topic 2; B-05 |
| P-26 | gamma and pool extent established | departs | C-05, D-06 |
| P-27 | Vapor-mobility parameters sourced | departs | Topic 5; D-09, D-10 |
| P-28 | Annealing tied to an independent probe | departs (stated by the paper, B-06) | B-06, E-02, F-03 |
| P-29 | Charging effects tested | departs | Topic 4; E-01 |

## Effect on verdicts

No verdict changed.
