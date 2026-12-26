# Methods

## Topic 1: SQUID and PPMS magnetometry, raw data and artefacts

**What the paper does.** SQUID m(H), m(T), m(t) with an optical fibre (pp. 2–6); PPMS to 14 T on a second crystal (p. 5).

**What standard practice requires.** Knowledge of instrumental artefacts, substrate or holder contributions and field history [C-019].

**Assessment.** Gap. Sound: m(T) and m(t) include high-temperature nulls (50 K creep curve flat), and the loops recur in a second crystal on a second instrument. Missing: sample mass, holder signal, measurement mode, sweep rate, the status of the diamagnetic background in Figs. 2–3, and any dark repeat after illumination.

**Claims affected.** A-01, B-08, D-01.

**What would close it.** Raw files, holder and undoped-diamond runs in the same geometry, and a dark–light–dark sequence.

## Topic 2: Decomposition and background subtraction

**What the paper does.** Fits m = mDia + mSPM + mSC (Eq. 1) with functions defined only in Ref. [22]; subtracts mDia + mSPM for Fig. 5(b) by a procedure in an unavailable SI.

**What standard practice requires.** Stated functions, parameters, residuals and a test of how results move with the choice.

**Assessment.** Gap. The fits miss visibly at low field, and the subtracted data keep about ∓0.25e-3 emu above the stated Hc2. Every derived superconducting quantity passes through this step.

**Claims affected.** B-05, B-06, B-07, E-03, E-04, E-05, E-06.

**What would close it.** Publish the subtraction and vary the paramagnetic function and fit window.

## Topic 3: Critical-state analysis and derived quantities

**What the paper does.** Takes Hp from Fig. 5(b), Rg from μ0Hp = μ0JcRg with a literature Jc, then Jc from the loop width (pp. 11–12).

**What standard practice requires.** Critical-state relations connect Jc to magnetization per volume and specimen size [C-020].

**Assessment.** Gap. Rg is wrong by 1000; Jc is circular; Hp is defined as intergranular and used as intragranular.

**Claims affected.** E-03, E-07, E-08, E-09.

**What would close it.** An independent grain size and superconducting fraction.

## Topic 4: Relaxation analysis

**What the paper does.** Two exponentials with shared fixed times (Eq. 2, Figs. 6, 9).

**What standard practice requires.** Creep is usually examined against ln t, with field and history dependence [C-021].

**Assessment.** Gap in interpretation; the data themselves are clear and low-noise. Signs in Eq. 2, the τ labels in the text and the lack of model comparison need correction.

**Claims affected.** C-06 to C-11.

**What would close it.** Compare stretched-exponential (as in Ref. [22]), logarithmic and two-exponential laws with residuals.

## Topic 5: Illumination protocol and heating

**What the paper does.** Laser on from 125 K; 25–30 µW; heating estimate in the SI.

**What standard practice requires.** Intensity dependence, switching at fixed temperature and a recovery run.

**Assessment.** Sound for excluding large heating (D-02, from the temperature dependence of the moment). Gap for mechanism: one intensity, no switch-off data, no recovery data; the liquid-helium statement is impossible at these temperatures.

**Claims affected.** B-08, D-01, D-02, D-04, D-05.

**What would close it.** Power series over two or more decades and light-off decay at 5 K.

## Topic 6: Raman, nitrogen content, stress and birefringence

**What the paper does.** Room-temperature Raman at four positions on two crystals; Eq. 3 for nitrogen; peak shift for stress; polarized images.

**What standard practice requires.** A measured stress-free reference and stated coefficient (2.87 cm−1/GPa hydrostatic [C-010]); instrumental width for line-width methods.

**Assessment.** Gap. The reference crystal control is sound and gives clear doped–undoped differences. The stress is computed against an unstated 1332.00 cm−1, the undoped nitrogen figure does not follow from Eq. 3, and no spatial link to magnetism exists.

**Claims affected.** A-03, A-05, F-01, F-02.

**What would close it.** Infrared absorption for nitrogen; Raman maps with instrumental resolution.

## Topic 7: Samples, uncertainty and availability

**What the paper does.** Two Element Six crystals (one for 14 T); data on request; no code.

**What standard practice requires.** Sample identifiers, masses, number of repeats, uncertainties on headline values.

**Assessment.** Gap. Hp and Hc2 carry plot error bars of unstated origin and none in the abstract; no repeats; the second crystal has no characterization.

**Claims affected.** E-02, E-03, E-04, C-11.

**What would close it.** A sample table and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | complies | on request; Topic 7 |
| P-2 | Analysis reproducible | departs | B-05; Topic 2 |
| P-3 | Same samples and values | departs | A-04, C-07, E-10 |
| P-4 | Derived numbers recompute | departs | E-07, A-03, A-05, E-09 |
| P-5 | Figures match text | departs | C-02, C-03, C-07, F-09 |
| P-6 | Separate data differ | complies | B-01; Figs. 2, 3, 5 differ |
| P-7 | Controls for absence | not enough detail to tell | 50 K nulls shown; no undoped magnetometry; B-08 |
| P-8 | Ordering against expectation | not enough detail to tell | B-03, B-08 |
| P-9 | Alternatives tested | departs | B-02, C-10, D-04 |
| P-10 | Tier-3 evidence | departs | F-08 |
| P-11 | Independent lines | departs | F-02, F-08 |
| P-12 | Conclusions match results | departs | B-07, C-02 |
| P-13 | Values beyond limits | not enough detail to tell | E-05, E-10; Tc is above B-doped values |
| P-14 | Processing described | departs | A-01, E-03 |
| P-15 | Unprocessed data shown | complies | Fig. 5(a); status of Figs. 2–3 cannot be told, A-01 |
| P-16 | Robust to processing | departs | E-04; Topic 2 |
| P-17 | Number of repeats | departs | Topic 7 |
| P-18 | Effect sizes with uncertainty | departs | B-06, B-07 |
| P-19 | Analysis choices disclosed | departs | B-05, C-06, C-08 |
| P-20 | Scatter consistent | complies | B-01, C-04 |
| P-21 | Uncertainty stated | departs | E-03, E-04 |
| P-22 | Uncertainty propagated | departs | E-05 to E-08, A-03, A-05 |
| P-23 | Calibration described | departs | Topic 1 |
| P-24 | SQUID artefacts excluded | departs | Topic 1 |
| P-25 | Critical-state consistency | departs | E-07, E-08 |
| P-26 | Relaxation distinguished | departs | C-09, C-10 |
| P-27 | Stress referencing | departs | A-05 |

## Effect on verdicts

No verdict changed.
