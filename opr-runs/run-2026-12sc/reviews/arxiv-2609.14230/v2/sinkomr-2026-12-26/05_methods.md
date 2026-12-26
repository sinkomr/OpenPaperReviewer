# Phase 5: Methods deep-dive

## Topic 1: Coherence statistics and thermal cycles

**What the paper does.** 50 repetitions over 10 h (Fig. 3D–F) and summary points for five cooldowns (Fig. 3G). Sound: distributions are shown, maxima are labelled as maxima, and all five cooldowns appear.

**What standard practice requires.** Repeated measurements with spread, because times fluctuate in time and between cooldowns [C-010] [C-014].

**Assessment.** Gap: the headline averages come from one cooldown that is not named; histogram counts (53, 50, 44) do not match the stated 50.

**Claims affected.** B-05, B-06, B-07, B-09, D-05.

**What would close it.** A per-cooldown table with trace counts, exclusion rule and setup changes.

## Topic 2: Spectroscopy, fitting and derived parameters

**What the paper does.** Fits the transitions to Eq. (1) (Table 1; Sec. 6 not supplied). Sound: one parameter pair reproduces f01, f02/2, f12 and f03 when EC is taken as 0.134 GHz.

**What standard practice requires.** Fit values with uncertainties, given to the precision the data support [C-006].

**Assessment.** Gap: no uncertainties; EC rounded so far that Table 1 does not reproduce f01; the Rabi frequency in the text disagrees with Fig. 2B by about 2π.

**Claims affected.** A-05, B-02.

**What would close it.** Three-figure values with fit errors and a corrected Rabi frequency.

## Topic 3: Offset-charge monitoring

**What the paper does.** Interleaves f03 spectroscopy with Ramsey and echo for 4 h (Fig. 4). Sound: the offset charge is read in situ and the correlation with T2R is visible without processing.

**What standard practice requires.** An independent monitor of ng and parity compared with calculated dispersion [C-006] [C-008].

**Assessment.** Sound. A parity switching rate is not reported, which the claims do not need.

**Claims affected.** C-04, C-05, C-06, C-07, C-09.

**What would close it.** Parity-switching-time measurement.

## Topic 4: Device description and capacitance budget

**What the paper does.** Fabrication steps (p. 5), images (Fig. 1).

**What standard practice requires.** For a merged-element device, junction area, barrier thickness and capacitance participation [C-011] [C-002].

**Assessment.** Gap: none of the three is in the main text; layer number is given two ways; chip labels and the measured resonator frequency cannot be matched.

**Claims affected.** A-02, A-03, A-09, D-06, D-07.

**What would close it.** A device table and a simulated capacitance matrix.

## Topic 5: Controls and comparison

**What the paper does.** An Al transmon is on the chip (Fig. 1D); its data are not in the main text.

**What standard practice requires.** A reference device when a materials platform is compared with the conventional one.

**Assessment.** Gap: the comparison with Al qubits and the exclusion of thermal photons both lean on it.

**Claims affected.** C-12, D-05, D-06.

**What would close it.** Its T1, T2R and T2E in the same cooldowns.

## Topic 6: Availability

**What the paper does.** Data on request, with sponsor cognizance; no code; supplement not posted on arXiv.

**What standard practice requires.** Data and supplement accessible with the preprint.

**Assessment.** Gap: eight supplementary figures, a table and a section cited but unavailable.

**Claims affected.** A-08, C-10.

**What would close it.** Post the supplement and the data behind Figs. 2–4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 6; A-08 |
| P-2 | Uncertainties and calibration | departs | Topic 2; A-05 |
| P-3 | On-chip and other controls | departs | Topic 5; C-12, D-05 |
| P-4 | Alternatives for interpretations tested | complies | Topic 3; C-07 |
| P-5 | Processing and fitting described | not enough detail to tell | Topic 2; B-06 |
| P-6 | Conclusions matched to results | departs | B-07, D-05, D-07 |
| P-7 | Consistent samples, values, counts | departs | A-03, A-09, B-05, B-06 |
| P-8 | Numbers recomputable | departs | B-02, A-05; B-08, C-03 recompute |
| P-9 | Device number and trace choice | departs | A-08, B-03 |
| P-10 | Distributions and all cooldowns | complies | Topic 1; Fig. 3G (attribution missing: B-07) |
| P-11 | 2T1 limit and noise model | complies | B-08, C-01, C-02 |
| P-12 | In situ offset-charge monitoring | complies | Topic 3 |
| P-13 | Capacitance budget and participation | departs | Topic 4; A-02, D-07 |

## Effect on verdicts

No verdict changed in this phase (Phase 7 later changed D-06; see the verification log).
