# Methods deep-dive

## Topic 1: FMR linewidth extraction and coupling correction

**What the paper does.** Complex Lorentzian on linear background; dB = dB_L 10^(-D/20) (p. 2).

**What standard practice requires.** A validated treatment of radiative coupling [C-010], built on a resonator model [C-007].

**Assessment.** Gap. The model is right for one homogeneous mode; the broadened film line is not tested against it, loaded widths are not shown, and the correction (up to one third) is large.

**Claims affected.** C-10, D-03.

**What would close it.** Table of dB_L and D; a spacer measurement.

## Topic 2: Reproducibility of the linewidth across frequency

**What the paper does.** Error bars are fit statistics (Fig. 3); neighbouring-frequency scatter is given as about 1 mT.

**What standard practice requires.** Uncertainty that includes the observed spread (general metrology; judgement, no source opened).

**Assessment.** Gap. Near 67 GHz the 30 mK widths span about 5.45 to 7.4 mT, and the low value repeats at other temperatures, so it is structured by frequency. Sound: two setups agree at 1.8 K, and temperature trends at fixed frequency are smooth.

**Claims affected.** C-04, D-03, D-04, D-08.

**What would close it.** Frequency-window averages with standard deviations; a second transmission line.

## Topic 3: Magnetometry and phases

**What the paper does.** VSM 1.8-10 K, 300 K background, nominal volume; transitions from dM/dH.

**What standard practice requires.** Up/down behaviour and history where phases are hysteretic (judgement; EuSe films are hysteretic [C-008]).

**Assessment.** Sound for transition fields at 1.8-4 K. Gap: up/down splitting at FiM-FM and remanence above 1.8 K are not reported as such.

**Claims affected.** A-02, A-04, A-06, A-08.

**What would close it.** Table of transition fields and remanence per temperature, with sweep rate and uncertainty.

## Topic 4: Kittel analysis

**What the paper does.** Eq. (1) with two parameters above 40 GHz (55 GHz at 4 K).

**Assessment.** Sound at millikelvin; no uncertainties or cutoff dependence given; the field dependence of M at higher T is named but not modelled.

**Claims affected.** B-04, B-05, B-06, B-08.

**What would close it.** Uncertainties, cutoff variation, out-of-plane FMR.

## Topic 5: Cross-study comparisons

**What the paper does.** Compares with bulk EuSe, Permalloy and YIG (p. 5).

**Assessment.** Gap. Frequencies, temperatures or width definitions differ in each comparison (E-01 to E-04).

**Claims affected.** E-01, E-02, E-03, E-04, D-10.

**What would close it.** Matched-condition comparisons.

## Topic 6: Availability

**What the paper does.** Data on request; no code.

**Assessment.** Gap. No repository.

**Claims affected.** none individually.

**What would close it.** Deposit of S21 traces and fit results.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Consistent samples and values | departs | C-02, B-03, C-11 |
| P-3 | Figures match text | departs | A-02, A-04 |
| P-4 | Controls and alternatives | not enough detail to tell | D-02, D-08 |
| P-5 | Evidence matches claim size | departs | E-07, C-02 |
| P-6 | Values beyond established limits | not applicable | no value exceeds a known limit |
| P-7 | Processing stated and robust | departs | Topic 1; A-07 |
| P-8 | Scatter against uncertainties | departs | Topic 2 |
| P-9 | Uncertainties on headline values | departs | C-04, B-05 |
| P-10 | Radiative correction validated | departs | Topic 1 |
| P-11 | Comparisons at matched conditions | departs | Topic 5 |
| P-12 | Magnetic history reported | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
