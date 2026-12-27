# Phase 5: Methods deep-dive

## Topic 1: Crystal growth and characterisation

**What the paper does.** Self-flux growth with a stated heating and cooling schedule (p. 3); EDXS on "a few randomly selected crystals" with one averaged ratio and 10 µm maps; out-of-plane XRD only (Fig. 1).

**What standard practice requires.** For a magnetism paper whose conclusion depends on disorder, composition with its spread over the measured crystals, a statement of which crystal was measured, an in-plane or rocking-curve check, and some local structural evidence of Ni distribution. The Ni site occupancy here is inherited from [37] (C-007).

**Assessment.** Gap, mild. The growth is described well enough to repeat. The EDXS table gives x = 0.472 against the printed 0.45 ± 0.02 (A-01); XRD shows orientation, not in-plane single-crystallinity (A-04); the maps do not reach the nanometre scale (A-02). None changes a headline.

**Claims affected.** A-01, A-02, A-04.

**What would close it.** EDXS spread over the measured crystal, a rocking curve, and a local structure probe.

## Topic 2: Low-field dc magnetometry and the Curie-Weiss fit

**What the paper does.** SQUID-VSM, ZFC and FC at 50 Oe, M(H) at 5 K to 5 T, 1/χ at 1 T with a modified Curie-Weiss fit (pp. 3 to 4).

**What standard practice requires.** The field direction relative to a platelet crystal with strong parent anisotropy, the sample mass, the way "zero field" was reached after high-field excursions (a superconducting magnet holds a remanent field that can be a sizeable fraction of 50 Oe unless it is reset or compensated), and the fit range of the Curie-Weiss fit. The benchmark for the remanent field is an unverified judgement (the manufacturer's note was not reachable).

**Assessment.** Sound in what is shown (B-01 to B-04 recomputed); gaps in what is unstated: field direction, mass, remanent-field handling, fit range, and whether FC curves were taken on warming or cooling. These matter most for the zero-field steps of the memory protocols, where the "zero" of the field decides what is a ZFC or TRM state.

**Claims affected.** B-01 to B-05; E-02, E-05.

**What would close it.** The statement of orientation, mass, magnet reset and fit range.

## Topic 3: ac susceptibility and dynamic scaling

**What the paper does.** χ′(T) at seven frequencies (1 to 999 Hz, 2 Oe), δTf from the end points, power-law and Vogel-Fulcher fits with linear regressions on transformed variables (Fig. 3).

**What standard practice requires.** A stated method for locating the peak, an uncertainty on each Tf, stated free parameters (TSG, f0), parameter uncertainties and an honest account of the coupling between τ0 and zν and between Ea and f0. The benchmark here is an unverified judgement.

**Assessment.** Gap, material. The Tf values change by 0.04 to 0.40 K between neighbouring frequencies although equally spaced in log f (irregular increments, so peak-finding noise is of order 0.1 K); the power-law line drawn has τ0 near 10−14 to 10−15 s, not the quoted 2×10−13 s (C-05); the Vogel-Fulcher result needs f0 = 5×10^12 Hz to give 81 K and moves from 39 to 132 K otherwise (C-08). The seven frequencies span only three decades, with a Tf shift of 1 K. The data are enough for δTf (C-03) and for T0.

**Claims affected.** C-03, C-05, C-07, C-08, C-09, F-01.

**What would close it.** Peak positions with uncertainties; TSG, f0 and the fit covariance; a wider frequency range.

## Topic 4: Relaxation and aging analysis

**What the paper does.** ZFC relaxation at 5 K for two waiting times fitted with Eq. 5; S(t) from one waiting time; TRM relaxation at 5, 10, 15 K and two fields, fitted with Eq. 6 (Figs. 5, 6).

**What standard practice requires.** Several waiting times with the S(t) maximum or an effective-time scaling analysed against tw (C-006), a stated time origin and M(0), and uncertainties on the fitted exponents.

**Assessment.** Gap, material. One S(t) curve cannot show aging; the S(t) maximum at about 3000 s coincides with τ from Eq. 5 for the other two waiting times; the two M(t) curves differ in level by as much as their relaxation amplitude; M(t)/M(0) rises about 30% in Fig. 5(b)'s inset against 4 to 5% in Fig. 5(a). The exponent n is nearly constant but over T/Tf ≤ 0.33 only, where the cited cluster system is also constant (C-002).

**Claims affected.** D-03, D-05, D-06, D-07, D-08.

**What would close it.** ZFC and TRM relaxation at three to five waiting times with S(t), and n at T/Tf up to about 0.7.

## Topic 5: Memory and temperature-cycling protocols

**What the paper does.** Stopped FC cooling (Fig. 7), stopped ZFC cooling (Fig. 8), cooling and heating steps of 10 K at 20 K in ZFC and FC states (Figs. 9 to 11).

**What standard practice requires.** Matched cooling rates for reference and memory runs, noise estimates on ΔM, several step sizes and temperatures, and a control that is not an interacting system (C-001, C-003, C-004). The ZFC stopped-cooling protocol is the test recommended in C-001 for separating interacting from non-interacting systems.

**Assessment.** Mixed. The ZFC memory dips and the FC memory are shown clearly (E-01, E-02) and the ZFC test is the discriminating one. The temperature-cycling protocol is the one the cited Comments and C-001 show to be reproduced by non-interacting particles; here it is run at one temperature and one step per sign and is read as a test between two models (F-04, F-05, E-06).

**Claims affected.** E-01 to E-06, F-02 to F-05.

**What would close it.** See F-04.

## Topic 6: Consistency between measurements

**What the paper does.** Absolute magnetization in emu/g in all figures; Tf from dc and ac.

**What standard practice requires.** Values of the same quantity agree across figures, or the difference is explained: superposition, ZFC(t) + TRM(t) = FC for the same T, H, tw in the linear regime (C-001 writes the sum rule).

**Assessment.** Gap, not decisive. Checks made: dc Tf (45.5 K) and ac Tf at 1 Hz (46.4 K) agree to the expected frequency shift (B-03). Absolute levels do not line up across figures: at 5 K, 50 Oe the relaxation curve starts near 0.045 emu/g (Fig. 5a), while ZFC(5 K) in Fig. 2 is 0.08 emu/g; at 20 K the ZFC and TRM curves of Fig. 11 add to 0.56 to 0.57 emu/g (0.28 + 0.28 at t = 0), where FC(20 K) in Fig. 2 is 0.40; ZFC(30 K) in Fig. 11 (0.55) exceeds FC(30 K) in Fig. 2 (0.46) in the same field. All readings ± 0.01 emu/g. The Fig. 2 FC curve was taken on warming, which differs from a cool-and-hold FC state, and linear response is not guaranteed for a magnet with a 10 emu/g magnetization in 1 T, so these are not shown to be errors. They may reflect different fields (remanent-field offset, Topic 2) or mass normalization. They do not change a verdict, because the memory and cycling claims rest on shapes and on levels within a figure.

**Claims affected.** E-03, E-05 (levels within a figure only); none changed.

**What would close it.** A statement of the field and mass used in each figure, and a check of ZFC + TRM against FC.

## Topic 7: Statistics, replication, data availability

**What the paper does.** One composition, one crystal apparently; no error bars on any fitted parameter; no data or code statement (pp. 3 to 9).

**What standard practice requires.** The number of independent samples, uncertainties on fitted quantities and a data statement.

**Assessment.** Gap. A single crystal's behaviour is not replicated; none of the fitted parameters carries an uncertainty; the ac and relaxation data are not available. The checks in this review used values read off figures.

**Claims affected.** C-03, C-05, C-08, D-03, D-06; all.

**What would close it.** A second crystal, parameter uncertainties and the raw M(T), χ′(T) and M(t) files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | claims C-05, C-08; Topic 3 |
| P-3 | Uncertainties on quantities | departs | C-03, C-05, C-08, D-03; Topic 7 |
| P-4 | Uncertainty carried to derived values | departs | C-08, C-09; Topic 3 |
| P-5 | Magnetometer calibration, zero field | not enough detail to tell | Topic 2 |
| P-6 | Control comparison | departs | F-01, F-03, F-04, D-08 |
| P-7 | Randomization, blinding | not applicable | not applicable to one-crystal magnetometry |
| P-8 | Alternatives tested | departs | F-01, F-03, F-04, C-02 |
| P-9 | Processing steps described | departs | C-05, D-05, D-06; Topics 3, 4 |
| P-10 | Raw data beside processed | complies | raw χ′(T), M(t), M(T) curves are shown (Figs. 3a, 5a, 6 inset) |
| P-11 | Robustness to processing | departs | C-05, C-08 |
| P-12 | Evidence scaled to claim | departs | F-04 (tier 3) |
| P-13 | Independent lines of evidence | complies | dc, ac, relaxation, memory support glassy freezing (F-02); F-01, F-04 less so |
| P-14 | Conclusions matched to results | departs | B-05, C-07, F-01, F-03, F-04 |
| P-15 | Values beyond limits | departs | C-05 (τ0 on the plotted line near 10−14 to 10−15 s) |
| P-16 | Same values everywhere | departs | A-01, C-07, C-09, C-10 |
| P-17 | Recomputable numbers | complies | δTf, α, Ea/kBT0, 1/χ at 350 K recompute (C-03, C-09, C-10, B-04) |
| P-18 | Figures show what text says | departs | D-05 (Fig. 5), Topic 6 |
| P-19 | Separate measurements, separate data | complies | Figs. 9 to 11 show different data (no repeated trace found) |
| P-20 | Sample size | departs | A-01, Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | D-05, E-02 |
| P-22 | Analysis choices disclosed | departs | C-05, C-08 |
| P-23 | Scatter fits measurement | departs | C-05, C-08 (Tf scatter about 0.1 K, irregular) |
| P-24 | Tf extraction and fit parameters | departs | C-05, C-08 |
| P-25 | Ranges and discrimination | departs | C-04, C-06, C-07, D-08, F-01 |
| P-26 | Aging with several tw | departs | D-05 |
| P-27 | ZFC memory noise and controls | departs | E-02, F-03 |
| P-28 | Cycling separates systems and models | departs | E-06, F-04, F-05 |
| P-29 | TRM exponent range | departs | D-08 |
| P-30 | Low-field magnetometry details | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed.
