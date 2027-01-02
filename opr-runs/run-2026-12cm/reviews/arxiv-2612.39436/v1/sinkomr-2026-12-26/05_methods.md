# Phase 5: Methods deep-dive

## Topic 1: What the pair-pulse signal ΔI is

**What the paper does.** Delay-time modulation between td and td + 1 µs, lock-in at 477 Hz (Methods 4). Fig. 2b,c describe a saturating (negative) correlation term.

**What standard practice requires.** Delay-time rather than intensity modulation, to keep the thermal load constant [C-009]. A stated sign and phase convention, and evidence that the current depends on bias and tip height as the model says (unverified judgement).

**Assessment.** Sound: the modulation scheme. Gap: ΔI is positive everywhere while the schematic is negative; no sign convention; no bias-off or height dependence; FL^2 fluence scaling holds only with an unexplained constant offset (B-03).

**Claims affected.** B-02, B-03, E-02, E-05.

**What would close it.** ΔI with its sign against I(∞), against tip height, and through zero bias.

## Topic 2: Time domain

**What the paper does.** Delays from 0.4 ps; pulse width 240 fs; τ = 0.33 ps quoted (Fig. 2h).

**What standard practice requires.** A measured pulse cross-correlation at the junction and data through zero delay [C-009].

**Assessment.** Gap: no cross-correlation, no short or negative delays, no fit function. With the plotted baseline the points give τ of 0.16 to 0.24 ps.

**Claims affected.** B-01, C-04, C-05, C-06, E-01.

**What would close it.** Cross-correlation, full delay scan, stated convolution fit with uncertainties.

## Topic 3: Normalization and the bias series

**What the paper does.** Constant tip height setpoints across bias (a sound choice); ΔI divided by the terrace level (Fig. 4b,c); terrace level divided by setpoint (Fig. 4d).

**What standard practice requires.** Both the ratio and the absolute difference, with the region and statistic stated.

**Assessment.** Gap: the absolute edge excess (0.36 pA at -200 mV, 0.13 pA at -80 mV) reverses the bias trend of the ratio; the statistic in Fig. 4c is not the "maximum" the caption names.

**Claims affected.** D-01, D-04, D-05, D-08.

**What would close it.** Plot ΔIedge, ΔIterrace and their difference against bias.

## Topic 4: Controls

**What the paper does.** One x = 0.1 odd step (Fig. 3); polarization tests (Supp. Figs. 6, 7); odd and even steps at x = 0.3 (Supp. Figs. 8, 9).

**What standard practice requires.** dI/dV on the same steps as the ΔI maps, for the trivial and TCI samples [C-001].

**Assessment.** Sound: showing even steps and several polarizations. Gap: no S2 or S3 spectra, one trivial step at one bias, different samples (and possibly tips) compared; the even-step result is not discussed in the main text.

**Claims affected.** A-05, D-02, D-03, D-04, D-07.

**What would close it.** Trivial and TCI steps, odd and even, with one tip over one bias range, with dI/dV on each.

## Topic 5: Replication and uncertainty

**What the paper does.** Odd-step enhancement on S1, S3 and S4; vertical averaging; no error bars.

**What standard practice requires.** Uncertainties on ratios and fit parameters and the number of repeats.

**Assessment.** Sound: the main observation repeats on three samples. Gap: no uncertainties; the ratio varies with fluence (1.2 to 1.65) and sample (1.45 to 1.78); ΔI/I differs about tenfold between S1 and S3.

**Claims affected.** C-03, B-05, C-02.

**What would close it.** Repeats with scatter; a table of ΔI/I and ratio per sample, tip and fluence.

## Topic 6: Availability

**What the paper does.** Says data "will be available at the Illinois Databank"; no identifier, no code.

**Assessment.** Gap: a future promise without a link.

**Claims affected.** none.

**What would close it.** A deposited data set with a DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties and calibrations | departs | Topic 5; B-05, C-05 |
| P-3 | control with effect absent | complies in part: one step, one bias | Topic 4; D-02 |
| P-4 | alternatives measured | departs | E-02, D-04 |
| P-5 | fits, normalization, regions | departs | Topics 2, 3 |
| P-6 | conclusions match results | departs | C-01, D-01, D-02, D-04 |
| P-7 | values consistent | departs | D-05, A-06 |
| P-8 | replication | complies for TCI odd steps; departs for trivial | Topic 5 |
| P-9 | delay-time modulation | complies | Topic 1 |
| P-10 | instrument response | departs | Topic 2 |
| P-11 | sign, height and bias checks of signal | departs | Topic 1 |
| P-12 | dI/dV on same steps | departs (only one x = 0.3 spectrum pair) | Topic 4 |

## Effect on verdicts

No verdict changed.
