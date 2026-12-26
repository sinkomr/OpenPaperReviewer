# Phase 5: Methods deep-dive

## Topic 1: Resonator measurement and differential analysis
**What the paper does.** Hakki–Coleman resonator with end-wall replacement; ΔRs and ΔXs from Q and fr shifts, G from simulation (Sec. III B).
**What standard practice requires.** A differential method with stated G and references.
**Assessment.** Sound. Field and temperature sweeps agree (Fig. 3), and the raw data of one sample are shown. Gap: the sign of the plotted frequency shift (A-03), and the current distribution on the sample is not shown (B-04).
**Claims affected.** A-02, A-03, B-04.
**What would close it.** A simulated current map and a corrected axis.

## Topic 2: Data processing
**What the paper does.** Four field branches averaged; an EPR line subtracted; ΔXs at 26.5 GHz left out of the fit (Appendix).
**What standard practice requires.** Each step described and shown not to carry the result.
**Assessment.** Sound for the EPR step, shown on one example (Fig. 12). Gap: the excluded curve is the only redundant datum, and the statement that using it gives consistent results is not shown; in a reconstruction made for this review it differs by 8–17 % at 82.5 K (C-03).
**Claims affected.** A-05, C-03.
**What would close it.** Measured against predicted ΔXs(26.5) at all temperatures.

## Topic 3: Model inversion and uncertainty
**What the paper does.** Three observables, three unknowns (η, fc, χ), λ0 = 150 nm fixed, Monte Carlo from assumed input errors.
**What standard practice requires.** Propagation of model inputs and a test of the model against redundant data [C-001].
**Assessment.** Gap. The parameters are reproducible from the plotted data to within about 25 % (C-01). But λ0 = 120–180 nm moves kp by about +20/−14 % and η by +16/−9 % at 76 K; a 5 % change in ΔRs(26.5) moves η by about 20 % (76 K); removing the pair-breaking term moves η by about −30 %. The stated input errors do not lead to the bands shown (A-04).
**Claims affected.** A-04, C-02, C-03, E-05, D-03.
**What would close it.** A stated error model including λ0, Tc, Bc2 and correlations.

## Topic 4: Samples, controls and replication
**What the paper does.** Three pieces from one tape (Table I); no unprocessed and no APC-free reference.
**What standard practice requires.** Controls matched to the claim.
**Assessment.** Sound for piece-to-piece reproducibility. Gap for claims about industrial tapes in general, effect of the removal process, and effect of APCs.
**Claims affected.** B-02, D-05, E-08, F-06.
**What would close it.** Tapes from other batches, with and without APCs, and a before/after measurement.

## Topic 5: Comparison with literature
**What the paper does.** η, kp, Up, τ and l plotted against films, one crystal and earlier coated conductors.
**What standard practice requires.** Comparison at matched conditions, or a statement of the differences [C-006].
**Assessment.** Gap. Frequencies range up to 48 GHz, λ0 and creep treatment differ, and [26] flags its values above 70 K. The large kp ratio is robust to these; finer statements are less so.
**Claims affected.** D-04, D-05, E-02, E-03, E-04, D-11, D-12.
**What would close it.** A table of frequency, field, λ0 and model per data set.

## Topic 6: Frequency extrapolation
**What the paper does.** Computes Zs from 0.1 to 100 GHz from two-frequency parameters (Fig. 11).
**What standard practice requires.** Validation at a frequency not used in the fit, or a stated range [C-008].
**Assessment.** Gap. No independent frequency; the paper states the low-frequency limitation in part.
**Claims affected.** F-01, F-02, F-04, F-05.
**What would close it.** A measurement at a third frequency well outside 16–26 GHz.

## Topic 7: Consistency and availability
**What the paper does.** Equations, figures and derived quantities; no data or code statement.
**What standard practice requires.** Consistent units and formulas; data available.
**Assessment.** Gap: Fig. 6 η unit; Eq. 12; Bc without π; inset τ against the stated Bc2(T); curve labels "Eq. 11/12" for Eqs. 10/11; f011 written as 16.5 and 16.3 GHz (sample #1 is at 16.49 GHz, Table I); "x = 011, 012" for 021; the EPR model cited as Eq. 13 instead of 14; "He-gas" and "N2 gas" pressure. No data or code statement.
**Claims affected.** D-01, D-10, E-06, E-09.
**What would close it.** Corrections and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, repeatability | departs | Topic 7; C-01 |
| P-2 | Uncertainty on derived values | departs | A-04; Topic 3 |
| P-3 | Model-input uncertainty carried | departs | A-04, E-05 |
| P-4 | Controls | departs | Topic 4 |
| P-5 | Processing shown harmless | not enough detail to tell | Topic 2 |
| P-6 | Conclusions matched to evidence | departs | B-02, D-06, F-04 |
| P-7 | Internal consistency | departs | Topic 7 |
| P-8 | Sample number and spread | departs | B-01, B-02 |
| P-9 | Model tested by redundant data | departs | C-03 |
| P-10 | Creep treatment in comparisons | departs | E-04; Topic 5 |
| P-11 | Comparable conditions | departs | Topic 5 |
| P-12 | Extrapolation validated | departs | F-05 |

## Effect on verdicts

No verdict changed.
