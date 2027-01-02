# Methods deep-dive

## Topic 1: Critical-current definition

**What the paper does.** Pulsed I-V (0.1 ms), Ic at 5 µV over an 80 µm bridge (Fig. 4 caption, p. 14). The positive branch jumps; the negative branch rises gradually and jumps later.

**What standard practice requires.** A stated criterion, and where one branch is gradual, the sensitivity of the result to it (unverified judgement).

**Assessment.** Gap. The criterion is stated once; its effect is not examined. The efficiency read from the paper's own curves runs from about 85% (5 µV) through 64-70% (43 µV) and 20-25% (1 mV) to 4-11% between the jumps.

**Claims affected.** C-03, C-04, C-05, F-05.

**What would close it.** Efficiency against criterion for each temperature.

## Topic 2: Magnetic preparation and controls

**What the paper does.** Saturation at 0.5 T at a chosen angle, zero-field I-V; reverse excursions (p. 10).

**What standard practice requires.** A control where the effect should be absent.

**Assessment.** Sound for reversal and angle: the polarity mirrors and the nonreciprocity is small for preparation near the current direction, which argue against a fixed geometric or instrumental origin. Gap: no sample without FePt stripes, no insulating spacer, no width series; preparation temperature and residual-field zeroing are not stated.

**Claims affected.** E-01, E-02, D-01.

**What would close it.** FePt below stripe onset on the same Mo2N; an insulating interlayer; several widths.

## Topic 3: Micromagnetics

**What the paper does.** MuMax3 remanent state, in-house C++ field reconstruction (SI).

**What standard practice requires.** Stated parameters and discretization.

**Assessment.** Largely sound: parameters and cell size (4 nm, equal to the exchange length of 4.0 nm) are given, limits stated. Gaps: relaxation field given as 0.8 T and then ramped "from 0.3 T"; edge peak values have no mesh or height study; code not released.

**Claims affected.** B-01, B-02.

**What would close it.** Correct the protocol; show the peak field at two mesh sizes.

## Topic 4: Internal consistency of figures and values

**What the paper does.** Figs. 1, 4 and 5 carry the values.

**What standard practice requires.** One value per quantity.

**Assessment.** Gap, small: Tc(10 nm) 4.5 K in text against 4.7 K in Fig. 1a; Fig. 4a "2.8 K" jump at the 3.0 K value of Fig. 4d; Fig. 4c "3.6 K" curve at the 4.0 K values of Fig. 4e; Fig. 5b legend labels both series Ic-. Recomputed efficiencies and depairing currents otherwise agree.

**Claims affected.** A-01, C-03.

**What would close it.** Corrected labels and Tc.

## Topic 5: Replication, uncertainty and availability

**What the paper does.** States two or more devices per thickness; no error bars; data on request.

**What standard practice requires.** Device count and spread shown; uncertainties on derived quantities.

**Assessment.** Gap: no second-device data, no uncertainty on any quantity, no repository.

**Claims affected.** A-07, C-06.

**What would close it.** Device-to-device table and deposited I-V data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Code and analysis detail | not enough detail to tell | Topic 3 |
| P-3 | Uncertainties stated | departs | Topic 5 |
| P-4 | Assumptions carried into estimates | departs | C-06 |
| P-5 | Calibration and field zeroing | not enough detail to tell | Topic 2 |
| P-6 | Null comparison | complies | C-01, D-01, D-03 |
| P-7 | Alternatives tested | departs | E-01, E-02 |
| P-8 | Processing described | complies | Topic 1 |
| P-9 | Robust to criterion | departs | C-04 |
| P-10 | Evidence matches claim | departs | C-04, F-05 |
| P-11 | Independent mechanism evidence | departs | E-02, E-04 |
| P-12 | Values agree | departs | Topic 4 |
| P-13 | Numbers recomputable | complies | A-02, C-03, C-07 |
| P-14 | Figures and labels | departs | Topic 4 |
| P-15 | Device number shown | departs | A-07 |
| P-16 | Choice of data shown | not enough detail to tell | Topic 5 |
| P-17 | Efficiency against criterion | departs | C-04 |
| P-18 | Uniform-magnetization edge mechanism | departs | E-01 |
| P-19 | Interface diode effect excluded | departs | E-01, E-02 |
| P-20 | Depairing formula within form | complies | C-06 |
| P-21 | Field profiles against magnetostatics | complies | B-02 |

## Effect on verdicts

No verdict changed.
