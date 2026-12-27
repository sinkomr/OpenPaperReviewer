# Phase 5: Methods deep-dive

## Topic 1: two-colour pump-probe and optical transduction

**What the paper does.** Fixed pump and probe bands on the flanks of one polariton resonance, cross-polarized, 4 K (pp. 2-3, SI I).

**What standard practice requires.** Detection of strain and spin angle depends on probe detuning; where the resonance moves with a control parameter, that dependence is measured or divided out (reviewer judgement).

**Assessment.** Sound setup with a gap: the resonance moves several meV across the sweep and this is neither measured for the Fig. 4 sample nor modelled.

**Claims affected.** E-04, E-06, E-07.

**What would close it.** Static reflectivity against field on the Fig. 4 spot, and the sweep repeated at a second laser detuning.

## Topic 2: suspended membranes and thickness

**What the paper does.** FIB holes, dry transfer, AFM heights, line scan (Fig. 3).

**What standard practice requires.** Thickness of each device whose data are used.

**Assessment.** Sound for Fig. 3; gap for Fig. 4, whose thickness is not given (16.8 GHz implies about 68 nm, against a 60 nm design and an "up to 75 nm" Fig. 1 slab).

**Claims affected.** C-01, C-05, F-03.

**What would close it.** A sample table: thickness, spot, figures.

## Topic 3: processing

**What the paper does.** Spline background removal, windowed FFT, sometimes a time derivative (SI I).

**What standard practice requires.** Stated parameters and window-resolution effects [C-009].

**Assessment.** Gap: spline parameters and window normalisation not given; the 1.8 ns window limits linewidths to about 0.7 GHz. Raw traces are shown for one field.

**Claims affected.** D-06, D-07.

**What would close it.** Raw traces for all fields and the script.

## Topic 4: coupled-mode model and fit

**What the paper does.** Second-order perturbation theory, two-delta magnon spectrum, three-step fit (SI II). I re-coded eq. (S47); with parameters read from Fig. S2 it reproduces Fig. 5(c).

**What standard practice requires.** Fit values with uncertainties, residuals, and tests of correlated parameters [C-009].

**Assessment.** The derivation is explicit and reproducible, which is a strength. Gaps: no uncertainties or residuals; smooth field-dependent curves for alpha and gM; equal launch phase assumed (Phase 7: does not affect the sign at equal drive strengths); the 2 v gP gM term at the magnon frequencies is dropped from eq. (S45) (about 1 % of gM squared, harmless).

**Claims affected.** E-01 to E-07.

**What would close it.** A global fit with covariance, free launch phase and overlaid residuals.

## Topic 5: controls and replication

**What the paper does.** Supported region (magnons only), zero field (phonons only), one resonance device, one sweep.

**What standard practice requires.** A case in which the coupling is absent or moved.

**Assessment.** The single-mode measurements are good controls for mode identity. No control moves the crossing.

**Claims affected.** D-04, E-06.

**What would close it.** A second membrane with a different phonon frequency.

## Topic 6: availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposited data and code [C-010].

**Assessment.** Gap.

**Claims affected.** E-04.

**What would close it.** Repository with traces and fit script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 6 |
| P-2 | analysis repeatable | not enough detail to tell | Topic 4; E-01 |
| P-3 | uncertainties stated | departs | E-04, E-07 |
| P-4 | uncertainties propagated | departs | E-04 |
| P-5 | calibrations | not enough detail to tell | Topic 2 |
| P-6 | null comparison | complies | D-04; Topic 5 |
| P-7 | alternatives measured | departs | E-05, E-06 |
| P-8 | processing described | departs | Topic 3 |
| P-9 | raw data shown | complies | Fig. 4(a) |
| P-10 | processing robustness | not enough detail to tell | Topic 3 |
| P-11 | evidence proportionate | complies | C-05; F-05 departs |
| P-12 | second line for V | departs | E-04 |
| P-13 | conclusions match | departs | E-02, F-04 |
| P-14 | consistent samples | departs | Topic 2 |
| P-15 | recomputation | departs | D-07, E-08, F-03, F-04 |
| P-16 | figures match text | departs | E-02, D-08 |
| P-17 | separate data | complies | none found repeated |
| P-18 | sample number | departs | Topic 5 |
| P-19 | choices disclosed | not enough detail to tell | E-03 |
| P-20 | scatter | not enough detail to tell | D-04 |
| P-21 | optical field dependence | departs | Topic 1; E-06 |
| P-22 | coupling fixed by independent feature | departs | E-04 |
| P-23 | launch phases | departs | E-05 |
| P-24 | residuals | departs | E-02 |

## Effect on verdicts

No verdict changed.
