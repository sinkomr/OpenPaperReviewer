# Methods deep-dive

## Topic 1: Device comparison design

**What the paper does.** One all-Al transmon (with resonator) against one Nb/Au transmon on another chip (Table I, App. A); resonators on Al and Nb.
**What standard practice requires.** Change one design element with the rest fixed; more than one device.
**Assessment.** Sound: a same-junction-recipe reference and material resonators measured in the same way. Gap: base metal, thickness, Au cap, etch, fabrication date, frequency and realized EJ all differ; one qubit per design.
**Claims affected.** G-01, G-02, B-06.
**What would close it.** Co-fabricated chips with and without bandages or with varied bandage gap; repeat devices.

## Topic 2: Optical power delivery

**What the paper does.** Fibre tip 5 mm from chip in a reflective copper box; loss 1.28 dB and split 0.55 dB, VOA within 0.5 dB (App. B).
**What standard practice requires.** Calibration per delivery path, or a swap of boxes or fibres.
**Assessment.** Sound: powers referred to the fibre tip with stated losses. Gap: not stated that both paths were calibrated; App. I shows packaging changes thresholds by about 100×.
**Claims affected.** B-06, F-06, F-07.
**What would close it.** State per-path calibration; swap chips between boxes.

## Topic 3: Coherence measurements and statistics

**What the paper does.** T1 from exponential fits (at least 2000 repetitions), Nb spread over three days (Fig. 2a); Ramsey for T2* and δω.
**What standard practice requires.** A measured zero-power reference and uncertainties on every series [C-001 interleaves dark frequency measurements].
**Assessment.** Sound: three-day spread for Nb, large contrasts. Gap: no zero-power points, no error bars for Al, order of power steps not stated; CW Al T1 at 1 nW differs between Fig. 2a (14.5 µs) and Fig. 9a (10.7 µs).
**Claims affected.** B-01, B-04, C-03, F-01.
**What would close it.** Interleaved dark measurements and uncertainties.

## Topic 4: Fitting of frequency shifts and loss

**What the paper does.** Dashed curve in Fig. 2d; Mattis–Bardeen estimates (App. C, D); HFSS sweeps (App. E).
**What standard practice requires.** Fit form and parameters stated; models evaluated at the measured values [C-014, unverified].
**Assessment.** Sound: resonator density estimate recomputes (E-02). Gap: fit has an unstated offset (C-02); D2 appears to drop the factor 1/2 of D1 and, with App. E, is not evaluated at the measured transmon Q (E-03, E-04).
**Claims affected.** C-02, E-03, E-04.
**What would close it.** Refit with stated form; redo ratios at Q = 2.5×10⁴.

## Topic 5: Readout and state preparation

**What the paper does.** Active reset, 2 µs readout, 10⁶ repetitions (Fig. 3); resonator spectra under light (Fig. 3e).
**What standard practice requires.** Frequency, weights and thresholds recalibrated at each condition; readout-power sweep for ionization [C-013, unverified].
**Assessment.** Sound: large sample and explicit out-of-class category. Gap: recalibration not stated while the resonator moves.
**Claims affected.** D-02, D-03, G-04.
**What would close it.** Per-power recalibration and readout-power dependence.

## Topic 6: Availability

**What the paper does.** No data or code statement.
**What standard practice requires.** A repository or stated reason.
**Assessment.** Gap.
**Claims affected.** none.
**What would close it.** Deposit raw traces and analysis.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and power calibration | departs | Topics 2, 3 |
| P-3 | Control isolating design element | departs | Topic 1; G-01 |
| P-4 | Alternatives tested by measurement | departs | D-03, G-02 |
| P-5 | Fits and processing described | departs | Topic 4; C-02 |
| P-6 | Conclusions match results | departs | C-08, G-03 |
| P-7 | Consistent and recomputable values | departs | E-03, E-04, B-09 |
| P-8 | Devices and repeats | departs | Topic 1 |
| P-9 | Frequency-shift power law | departs | C-02 |
| P-10 | Reference device against benchmark | departs | B-03 |
| P-11 | Readout recalibration | not enough detail to tell | Topic 5 |
| P-12 | Loss estimates follow from equations | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
