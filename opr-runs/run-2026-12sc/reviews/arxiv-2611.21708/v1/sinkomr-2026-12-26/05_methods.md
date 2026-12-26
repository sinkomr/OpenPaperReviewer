# Methods deep-dive

## Topic 1: Multidimensional THz acquisition and channel separation

**What the paper does.** Non-collinear reflection geometry, differential chopping at 500 and 333 Hz, electro-optic sampling in ZnTe (pp. 4, 10), as in an earlier study of the same compound [C-003].

**What standard practice requires.** Stated delay windows, windowing, zero filling, scan number and spectrum type (magnitude or phased).

**Assessment.** Sound in design; the low-temperature maps peak where expected. Gap: none of the acquisition or Fourier parameters is stated.

**Claims affected.** C-01, C-06, E-01.

**What would close it.** A processing description and the time-domain data.

## Topic 2: Separating fluctuation and mean-field responses

**What the paper does.** One drive spectrum centred at 2 THz, set on the low-temperature plasma frequency (p. 4).

**What standard practice requires.** A variation that moves the two candidates differently; the cited theory proposes tuning the carrier frequency [C-001]. Pulse-shaped features also arise without any resonance [C-006].

**Assessment.** Gap, and the central one. At 2 THz the fluctuation channel, an unsoftened plasmon and a non-resonant response coincide.

**Claims affected.** C-05, C-07, C-08, D-05, E-02, F-01.

**What would close it.** Maps at 34-40 K at two or more drive frequencies, and a field-strength series.

## Topic 3: Lineshape decomposition

**What the paper does.** Integrates over w_tau and draws two shaded peaks at 1.35 and 2.0 THz (Fig. 4).

**What standard practice requires.** Stated model, free and fixed parameters, baseline, residuals, uncertainties.

**Assessment.** Gap: none is given.

**Claims affected.** C-05, C-03.

**What would close it.** Free fits with residuals and a one-component comparison.

## Topic 4: Noise floor and uncertainty

**What the paper does.** A shaded "noise floor" at 0.030 and single points without error bars (Fig. 5c).

**What standard practice requires.** A definition of the floor, its scatter, and uncertainties on each area.

**Assessment.** Gap. The point at 1.1 Tc is 1.3 times the floor. Two points at the floor at 1.23 and 1.37 Tc are a useful control: a temperature-independent setup nonlinearity is excluded at that level.

**Claims affected.** E-01, E-02, E-04, E-08.

**What would close it.** Repeated scans near and above Tc with error bars.

## Topic 5: Mean-field baseline

**What the paper does.** A curve from an assumed 1 - (T/Tc)^4 superfluid density and the drive strength at wp (p. 8), with the law taken from x = 0.15 crystals [C-004].

**What standard practice requires.** wp(T) measured on the same crystal and an explicit formula.

**Assessment.** Gap. The law gives wp near 1.0 THz at 0.93 Tc while Fig. 4 places the mean-field peak at 1.35 THz.

**Claims affected.** E-05, E-04, C-09.

**What would close it.** Linear c-axis reflectivity at each temperature of Fig. 5c.

## Topic 6: Linear characterisation, drive field and consistency

**What the paper does.** Fig. 1c reflectivity scaled to literature data; fields of 38 and 21 kV/cm (pp. 3, 10). Temperatures and T/Tc values are mutually consistent (15 K = 0.41 Tc, 34 K = 0.93 Tc, 40 K = 1.1 Tc).

**What standard practice requires.** Reflectivity not above 1; transition measurement; one composition label.

**Assessment.** Gap: R reaches 1.10; Tc is not shown; Figs. 1b and 3a read La1.84Sr0.17CuO4 against La1.83Sr0.17CuO4 in the text; the threshold field assumes d of about 1 nm.

**Claims affected.** B-02, B-03, B-05.

**What would close it.** Raw reflectivity ratios, a susceptibility curve, corrected labels.

## Topic 7: Theory, data and supplementary material

**What the paper does.** Refers to a Supplemental Information that is not in the PDF or arXiv listing; no data or code statement.

**What standard practice requires.** The supplement with derivation and parameters; data for the main figures.

**Assessment.** Gap.

**Claims affected.** D-01, D-03, E-07, B-03.

**What would close it.** Post the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Uncertainties on peaks and amplitudes | departs | C-02, C-05, Topic 4 |
| P-2 | Drive-frequency separation test | departs | C-07, Topic 2 |
| P-3 | Decomposition documented and tested | departs | C-05, Topic 3 |
| P-4 | Noise floor and error bars | departs | E-01, E-04, Topic 4 |
| P-5 | Measured linear inputs and fields | departs | B-02, B-03, E-05, Topic 5 |
| P-6 | Sources used within conditions | complies for most; departs for the mean-field law | A-02, E-05 |
| P-7 | Third-order field scaling | not enough detail to tell | Topic 2 |
| P-8 | Internal consistency of values | departs | E-05, E-08, Topic 6 |
| P-9 | Data, code, supplement | departs | Topic 7 |
| P-10 | Null controls | complies in part (high-temperature points) | Topic 4 |
| P-11 | Independent lines of evidence | departs | C-08, F-01 |
| P-12 | Analysis choices disclosed | departs | Topics 1, 3 |

## Effect on verdicts

No verdict changed.
