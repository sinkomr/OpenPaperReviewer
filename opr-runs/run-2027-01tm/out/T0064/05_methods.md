# Phase 5: Methods deep-dive

## Topic 1: Phase extraction by LK fits

**What the paper does.** Separate four-parameter fits of Eqs. 6–7 with m* fixed (p. 5, Table I).

**What standard practice requires.** A shared frequency (same orbit, crystal and field direction) or a stated sensitivity of phase to frequency (unverified judgement, arithmetic).

**Assessment.** Gap. F differs by 2.05 T and dφ/dF is 0.19π per T at the window centre. Digitised curves confirm Table I, so the fits are faithful to the plots; the problem is what is compared. Fan-diagram rejection at Landau index above 10 is sound.

**Claims affected.** D-02, D-03, F-02, F-03

**What would close it.** Shared-F global fit after the field scales agree; window scan; covariance.

## Topic 2: Field scale and consistency between instruments

**What the paper does.** M in a PPMS VSM, V_ME in a 14 T Oxford magnet (p. 2).

**What standard practice requires.** Both field axes referenced to one standard, including remanence and sweep lag (unverified judgement).

**Assessment.** Gap. No calibration, sweep direction or rate given. A scale error leaves φ intact; an offset of 0.065–0.09 T changes the phase difference to about 0.54–0.58π.

**Claims affected.** D-03, E-03, E-05

**What would close it.** NMR or Hall-probe reference in both, up and down sweeps.

## Topic 3: ac composite magnetoelectric detection

**What the paper does.** Sample on PMN-PT, 1 Oe drive, lock-in (p. 2, Eq. 5).

**What standard practice requires.** Report ac frequency, reference phase, both channels and a reference sample; ref. [15] uses the real part [C-004].

**Assessment.** Gap. None reported. The choice to measure the derivative directly and to use one crystal is sound.

**Claims affected.** A-06, A-07, D-03

**What would close it.** Y channel, frequency and sweep-direction checks; reference sample.

## Topic 4: Background subtraction and fit windows

**What the paper does.** FFT "after background subtraction"; windows visible in Fig. 2c,f.

**What standard practice requires.** State the background model and show robustness (C-PROCESSING).

**Assessment.** Gap. Not stated. M has a large non-monotonic background with a maximum near 5 T (Fig. 2a) that is not explained; the two fit windows differ (M to 0.125 T⁻¹, V_ME to 0.160 T⁻¹). Raw traces are shown, which is good practice.

**Claims affected.** D-02, D-03

**What would close it.** Background procedure and alternative choices.

## Topic 5: Dingle temperature and mass

**What the paper does.** T_D 16.99 K (M) and 8.88 K (V_ME); m* = 0.22 from V_ME (Fig. 2i).

**What standard practice requires.** One crystal at one temperature should give one quantum lifetime for one orbit (Eqs. 14–15).

**Assessment.** Mass analysis sound (recomputed). The factor-1.9 T_D difference is not discussed; with T_D forced equal the M fit degrades (rms/std 0.18 to 0.25 in a refit of the digitised points). It indicates that a model, background or sample state differs between the probes.

**Claims affected.** D-01, D-02, C-02

**What would close it.** Explain or remove by joint fit.

## Topic 6: Angle-dependent thermopower control

**What the paper does.** S_xx at 6.5 K, 11 angles, one crystal (Fig. 3).

**What standard practice requires.** A control should vary the suspected cause.

**Assessment.** Sound as a measurement of F(θ) and of phase stability in S_xx; it does not test the M–V_ME mismatch and in fact shows that tilt cannot produce it. Fit function and error bars not given.

**Claims affected.** E-01 to E-05

**What would close it.** State the S_xx LK form; add uncertainties.

## Topic 7: Uncertainty and availability

**What the paper does.** Table I fit errors only; no data or code statement.

**What standard practice requires.** Components of uncertainty stated; data available (unverified judgement).

**Assessment.** Gap.

**Claims affected.** D-02, D-03

**What would close it.** Release traces and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | analysis detail sufficient | departs | Topic 4 |
| P-3 | values consistent everywhere | departs | D-01, Table I F and T_D |
| P-4 | numbers recomputable | departs | D-04 |
| P-5 | figures match text | complies | C-01, D-01 |
| P-6 | separate data for separate measurements | complies | Figs. 2, 3 differ |
| P-7 | null or reference control | departs | A-06 |
| P-8 | alternatives tested by measurement | departs | D-03, E-03 |
| P-9 | conclusions match results | departs | F-03 |
| P-10 | independent lines of evidence | departs | D-03 |
| P-11 | processing described and robust | departs | Topic 4 |
| P-12 | uncertainties carried through | departs | D-02 |
| P-13 | instrument calibration | departs | Topics 2, 3 |
| P-14 | phase compared at common F | departs | D-03 |
| P-15 | phase stable to fit window | departs | D-02 |
| P-16 | T_D and mass consistent | departs | Topic 5 |
| P-17 | sign ambiguities handled | complies | D-05 |
| P-18 | ac signal proportional to derivative | not enough detail to tell | A-06 |
| P-19 | lock-in phase and frequency reported | departs | Topic 3 |
| P-20 | sweep rate and direction independence | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed D-04 and F-02 (see 07_verification.md).
