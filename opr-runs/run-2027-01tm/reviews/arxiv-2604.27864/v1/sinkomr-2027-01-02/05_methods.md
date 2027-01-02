# Phase 5: Methods deep-dive

## Topic 1: Harmonic detection and controls

**What the paper does.** QCL pump, Ta high-pass filter, step-scan FTIR, bolometer with lock-in (pp. 6, 14, 17). Sample A: two devices, crossed-polarization trace (Fig. 2c). H1, H2: one trace per device (Fig. 5).

**What standard practice requires.** Film-free resonator control and polarization test, as in [C-003]; power exponent per harmonic and a trivial-material control, as in [C-001].

**Assessment.** Sound for sample A in part: two separately fabricated devices and a polarization null. Gap elsewhere: no film-free control, no detection criterion, no repeats or polarization test for H1/H2.

**Claims affected.** C-01, F-01, F-02, F-03, G-01.

**What would close it.** Repeated spectra with stated rms noise, bare DSRR on sapphire/(InBi)2Se3, crossed polarization.

## Topic 2: Conversion efficiency and derived quantities

**What the paper does.** CE "after accounting for the acquisition conditions" (p. 6); χ3 from CE (p. 15).

**What standard practice requires.** Calibrated spectral response, filter transmission, stated incident field and propagated uncertainty [C-003].

**Assessment.** Gap: no formula, calibration or uncertainty origin; 2, 4 and 1 mm filters in different sections; E0 corresponds to source output on a 0.4 mm spot; Table 2 does not recompute.

**Claims affected.** C-03, C-04, F-10, F-11, F-12.

**What would close it.** Raw signals, gains, filter curve, spot profile, per-sample inputs.

## Topic 3: Power dependence

**What the paper does.** Filtered bolometer signal at fixed mirror position, 1.8-2.5 W, cubic fits (SI S11).

**What standard practice requires.** Log-log dependence of each spectral line with a free exponent [C-001].

**Assessment.** Gap: broadband signal, narrow range, negative offsets, quadratic coefficient consistent with zero.

**Claims affected.** F-05, F-06, F-07.

**What would close it.** Line-resolved power series.

## Topic 4: Electromagnetic and nonlinear modelling

**What the paper does.** COMSOL linear simulations, an analytical hot-electron model and a surface-current model (pp. 5-10, SI).

**What standard practice requires.** One consistent geometry and conductivity set, convergence checks, correct zero-drive limit (unverified judgement).

**Assessment.** The geometry, boundary conditions and most input parameters are given (p. 16, SI S1), which is useful. Gaps: Figs. 1a and 1h disagree; SI S3 and Fig. 1d disagree; amplification maxima are about 10-13, not 100; analytical CE nonzero at zero field; sapphire absorption taken from data ending at 6.5 THz [C-007] and used to 12 THz. The plotted sapphire k (up to 0.029) is about 100 times k = αc/4πν for α = 1.45 cm⁻¹ at 12 THz (2.9e-4).

**Claims affected.** B-04, B-05, B-06, B-07, B-09, D-02, D-03.

**What would close it.** Rerun with one parameter set and show convergence.

## Topic 5: Materials and transport

**What the paper does.** Raman, AFM, Hall-bar magnetotransport (SI S7, S9, S12).

**What standard practice requires.** Stated degeneracy in SdH analysis and marked extrema (unverified judgement).

**Assessment.** Sound: growth recipe is given and H1/H2 were characterized by three techniques. Gap: topology assignment rests on a long extrapolation from second derivatives; density uses g = 2; no R(T); no like-for-like comparison with sample A.

**Claims affected.** E-01 to E-05.

**What would close it.** Higher-field or gated SdH; same-substrate control film.

## Topic 6: Availability

**What the paper does.** Data and code on request (p. 17).

**What standard practice requires.** Public deposit or stated reason.

**Assessment.** Gap: the Fig. 5 raw interferograms decide the main question and are not available.

**Claims affected.** F-01, F-02.

**What would close it.** Deposit raw interferograms and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code and analysis detail | departs | Topics 2, 6 |
| P-3 | Uncertainties and origin | departs | Topic 2; C-03 |
| P-4 | Propagation to derived values | departs | F-06, F-10 |
| P-5 | Spectral calibration | not enough detail to tell | Topic 2 |
| P-6 | Null comparison | departs | Topic 1 |
| P-7 | Protection against expectation | departs | F-02 |
| P-8 | Alternatives measured | departs | F-01, G-01 |
| P-9 | Processing described | departs | Topic 2 |
| P-10 | Unprocessed data shown | departs | Topic 6 |
| P-11 | Robustness to processing | not enough detail to tell | F-02, E-04 |
| P-12 | Evidence against claim size | departs | G-03, F-11 |
| P-13 | Independent lines | departs | Topic 1 |
| P-14 | Conclusions match results | departs | G-01, G-06 |
| P-15 | Values beyond limits explained | departs | B-07, D-02 |
| P-16 | Consistent samples and values | departs | D-04, C-02 |
| P-17 | Recomputable numbers | departs | F-10, E-03 |
| P-18 | Figures match text | departs | Topic 4 |
| P-19 | Separate panels, separate data | complies | Figs. 2c and 5 traces differ in fine structure |
| P-20 | Sample and scan numbers | departs | Topic 1 |
| P-21 | Effect against noise | departs | F-01, F-02 |
| P-22 | Selection and stopping disclosed | departs | Topic 1 |
| P-23 | Scatter fits measurement | departs | F-07 |
| P-24 | Line-resolved power exponent | departs | Topic 3 |
| P-25 | Film-free control | departs | Topic 1 |
| P-26 | Polarization per harmonic | departs | F-01; done for C-01 |
| P-27 | Harmonic at n times pump | departs | F-01, C-02 |
| P-28 | Filter transmission applied | not enough detail to tell | C-03 |
| P-29 | SdH degeneracy | departs | E-03 |
| P-30 | Simulation self-consistency | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
