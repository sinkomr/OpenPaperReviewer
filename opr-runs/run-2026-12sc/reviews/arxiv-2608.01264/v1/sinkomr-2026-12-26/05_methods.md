# Phase 5: Methods deep-dive

## Topic 1: Width extraction from Larmor diffraction

**What the paper does.** Fits full P(φ) scans with one or two Gaussians and obtains most temperature dependence from a single φ, inverting P = P0 exp[−φ²ε²/(16 ln 2)] (Sec. II).

**What standard practice requires.** The same formalism as in Ref. [31] [C-002], with P0 shown and splitting separated from broadening, which Ref. [32] notes is hard when δ is small [C-003].

**Assessment.** Sound: dense single-φ sweeps give a smooth, high-statistics curve (x = 0.058). Gap: φ and P0 are not given, and single-φ values near Ts differ from full-scan values (14.3 against 8.8×10⁻⁴ at 37.3 K, x = 0.058).

**Claims affected.** A-02, A-03, B-01, C-01, C-02.

**What would close it.** φ, P0(T), and one- against two-component fits just above Ts.

## Topic 2: Curie–Weiss fitting

**What the paper does.** Fits A/(T − T*) + B (Sec. II); draws error bars on T* in Fig. 3(f) without defining them; gives no uncertainty in the text or for the K-doped and FeSe values, and no window or weights.

**What standard practice requires.** Stated window and uncertainties [C-001 gives an example of a model with its terms]; a background treatment consistent with Eq. (5).

**Assessment.** Gap. The review's refits reproduce x = 0.058 and the K-doped value with the same points, but not FeSe (73–79 K against 87.36 K). With legend markers excluded, x = 0.0658 and 0.0673 give −22 and −34 K, confirming the sign change; x = 0.044 depends on two points; quadrature background lowers every pole.

**Claims affected.** B-04, B-05, C-01, C-02, D-02.

**What would close it.** A table of A, B, T*, windows and covariances, with both background forms.

## Topic 3: Controls

**What the paper does.** A c-axis width (Fig. 3(d), 5–48 K, sample not named); unloaded Fe1.07Te at (2,0,0) only.

**What standard practice requires.** A control over the same sample, instrument and temperatures.

**Assessment.** Gap. There is no temperature-matched control for the in-plane rise, no overdoped non-nematic crystal, and no unloaded (0,2,0) data.

**Claims affected.** B-06, C-07, D-03.

**What would close it.** c-axis data up to 250 K; unloaded widths at both reflections.

## Topic 4: Uniaxial loading

**What the paper does.** A nominal P > 15 MPa along b (Sec. II).

**What standard practice requires.** A stated loading method and value; same-crystal comparison [C-002].

**Assessment.** Gap: how the load was applied and measured is not described, and the loaded and unloaded runs are not shown to be the same crystal and setup. The constant offset between reflections is unexplained.

**Claims affected.** C-05, C-06, C-07, D-06.

**What would close it.** Description of the clamp and a before/after unloaded run.

## Topic 5: Consistency between probes

**What the paper does.** Compares Larmor T* with elastoresistance T* (Fig. 3(f)) and with a transport value for FeSe.

**What standard practice requires.** Comparison with the quantity the model predicts, Ts^CW, known from shear modulus [C-004], against the bare T* of elastoresistance [C-001].

**Assessment.** Gap: the compared quantities differ by the coupling shift of 30–40 K in the model; the elastoresistance errors are too large to show or exclude it. The FeSe transport reference shows no nematic-channel Curie–Weiss fit for FeSe in the version read [C-005].

**Claims affected.** B-05, C-03, D-04.

**What would close it.** Overlay Larmor T*(x) on T0(x) and Ts^CW(x) with uncertainties.

## Topic 6: Samples

**What the paper does.** Crystal growth is cited ([37]–[40]); Ts and Tc are quoted.

**What standard practice requires.** Measured transition temperatures of the crystals used.

**Assessment.** Gap: no characterization of the crystals is shown; the K-doped Ts = 103 K is hard to reconcile with Figs. 4(a),(b); number of crystals per composition is not stated.

**Claims affected.** C-01.

**What would close it.** Transport or diffraction determination of Ts on the measured crystals.

## Topic 7: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Deposited data or a statement.

**Assessment.** Gap. The review had to read values from the figures' vector graphics.

**Claims affected.** none.

**What would close it.** Deposit of P(φ) data and width tables with fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 1, 2 |
| P-3 | Same samples and values | departs | C-01; B-04 (labels against diamonds) |
| P-4 | Derived numbers follow | departs | B-03, C-02, D-06 |
| P-5 | Figures show text | departs | B-03, C-06; Fig. 3(e) offsets unstated |
| P-6 | Separate panels, separate data | complies | Figs. 2, 3 (same data replotted in 3(e), stated) |
| P-7 | Comparison without effect | departs | Topic 3 |
| P-8 | Alternatives measured | departs | A-03, B-06, C-07 |
| P-9 | Conclusions match results | departs | B-03, C-05, D-04 |
| P-10 | Independent lines of evidence | not enough detail to tell | Topic 5 |
| P-11 | Values beyond established limits | complies | T* and Ts lie in literature ranges except as in C-01 |
| P-12 | Processing described and robust | departs | Topics 1, 2 |
| P-13 | Sample number stated | departs | Topic 6 |
| P-14 | Effect sizes with uncertainty | departs | Topic 2 |
| P-15 | Fit choices disclosed | departs | Topic 2 |
| P-16 | Scatter fits error bars | not enough detail to tell | Figs. 2–4 broadly consistent by eye; bar definition not stated |
| P-17 | Uncertainty and calibration | departs | A-02; no calibration stated |
| P-18 | Instrumental width separated | departs | D-02, C-07 |
| P-19 | Splitting separated near Ts | departs | A-03 |
| P-20 | Pole matches predicted scale | departs | B-05, D-02, D-04 |
| P-21 | Correct symmetry channel | not enough detail to tell | D-05 |
| P-22 | Fit-range and background test | departs | Topic 2 |

## Effect on verdicts

No verdict changed at this phase.
