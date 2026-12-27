# Methods deep-dive

## Topic 1: Growth and structure

**What the paper does.** One-pot, water-assisted CVD of MoSe2-WSe2 stripes, with optical images and HAADF-STEM (Fig. 1a, b; p. 11).

**What standard practice requires.** A described recipe and proof of composition and interface quality.

**Assessment.** Sound. The recipe is given in detail and follows a published method [C-005]. Layer number and domain lengths of the measured devices are not given.

**Claims affected.** A-01, A-02.

**What would close it.** Domain lengths and layer number for each device.

## Topic 2: Current-driven transport

**What the paper does.** Sweeps the anode current and reads the voltage, which keeps the device safe through snapback and traces the whole S-type curve (p. 12).

**What standard practice requires.** Step, dwell, range, compliance and guarding for each data set; the potential of every terminal, the substrate included.

**Assessment.** The choice of current drive is sound. The record of it has a gap. The one protocol reported, 1 nA to 100 µA in 99 nA steps, cannot give the curves that break over at 0.1-25 nA. The silicon substrate is a doped gate 285 nm below the channel, and its potential is not stated. At 183 V it would induce up to 12.1 nF/cm² × 183 V / e = 1.4 × 10^13 per cm². At nA currents the charging of cables and pads can also shape the apparent breakover: 0.5 nC charges only 23 pF to 22 V.

**Claims affected.** A-07, C-06, D-03, D-04, D-09.

**What would close it.** A table of settings per figure, the substrate connection, and a test on a known resistor.

## Topic 3: Extraction of avalanche multiplication

**What the paper does.** Fits ln(1-1/M) against ln(V) and reports n = 32 (Fig. 1f).

**What standard practice requires.** M defined against a stated saturation current, on the curve named, below breakdown [C-001].

**Assessment.** Gap. The fitted voltages, 17-24 V, do not occur in Fig. 1d. The reference current is not given. The formula diverges at VB, yet points continue above it. The photocurrent map stops at 4 V and gives no gain.

**Claims affected.** C-01, C-02, C-03, C-04, F-02, F-03.

**What would close it.** M(V) from photocurrent at J2 up to breakover, referred to the low-bias plateau.

## Topic 4: Field and depletion width

**What the paper does.** Divides VBO by a KPFM width of about 1 µm (p. 5).

**What standard practice requires.** The width at the bias of interest; in 2D it is linear in the potential drop [C-004].

**Assessment.** Gap. The bias of the KPFM scan is not stated, and 183 V over 1 µm is 1.83 MV/cm, not 1.

**Claims affected.** A-05, B-02.

**What would close it.** A potential profile under bias.

## Topic 5: Controls for thyristor action

**What the paper does.** Infers regeneration from snapback, gate control and hysteresis.

**What standard practice requires.** The two transistor gains, or a device in which regeneration should be absent.

**Assessment.** Gap. No single-junction or two-junction device is shown under the same sweep, and no gain is given. S-type curves are known in TMDs without junctions [C-002] and in trap-rich double-injection diodes [C-003]. Joule heating is excluded by estimate for the nA devices (below 0.03 K) but not for the 183 V device (3-56 K, depending on the heated area).

**Claims affected.** C-06, G-01, D-06.

**What would close it.** Gains up to breakover, and p-n and p-n-p devices from the same flake.

## Topic 6: Device statistics

**What the paper does.** Shows box plots with individual points for VBO, VH and ΔV (Figs 2d, 2e, 2g, 3e, 4c).

**What standard practice requires.** Number of devices and how examples were chosen.

**Assessment.** Largely sound: showing every point for 6 to about 20 devices is good practice, and these plots carry several of the claims that stand. Two gaps: the headline 183 V device is outside the population shown, and the number of devices is not stated.

**Claims affected.** B-01, B-03, B-04, D-01, E-01, F-01.

**What would close it.** A device list with all parameters and the gate condition.

## Topic 7: Separate measurements, separate data

**What the paper does.** Presents Figs 2a, 2f and 3a as the effect of gate voltage, slew rate and temperature.

**What standard practice requires.** Independent measurements differ in fine detail; a reused trace is stated.

**Assessment.** Gap. Five on-state branches coincide across the three panels to within 0.11 V at eight current levels, and neighbouring on-state branches within Fig. 3a mostly differ by a constant voltage. The branches below breakover differ. The inset of Fig. 2h, labelled holding current, repeats the points of its main panel. Figures 3a and 3c, said to be the same data, differ tenfold in current. The review describes what is seen and draws no conclusion on how it came about.

**Claims affected.** D-02, D-03, D-08, E-02, E-04.

**What would close it.** The raw files, with time stamps, for Figs 2a, 2f, 2h, 3a and 3c.

## Topic 8: Dynamic tests

**What the paper does.** Millisecond pulses for latching; current ramps from 0.001 to 0.1 µA/s.

**What standard practice requires.** Voltage-time traces at fixed bias for latching and speed; pulsed high-current tests for ESD (reviewer's judgement, no source opened).

**Assessment.** Gap. No time trace is shown. The trace with no gate pulse is the same as those with one.

**Claims affected.** D-06, F-02, G-03, G-05.

**What would close it.** Transients with and without a gate or light pulse.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | A-03 to A-06, F-03, G-06 |
| P-2 | Separate panels, separate data | departs | D-02, D-08, E-04; Topic 7 |
| P-3 | Uncertainty and calibration | departs | B-02, A-05; Topic 4 |
| P-4 | Numbers and figures agree | departs | B-03, B-04, C-01, D-05, E-02 |
| P-5 | Number and choice of devices | not enough detail to tell | B-04; Topic 6 |
| P-6 | Multiplication properly extracted | departs | C-01, C-04; Topic 3 |
| P-7 | Controls and rival mechanisms | departs | C-06, D-06, G-01; Topic 5 |
| P-8 | Depletion width at right bias | not enough detail to tell | A-05, B-02; Topic 4 |
| P-9 | Time-resolved tests and settings | departs | D-04, D-06, G-03, G-05; Topic 8 |
| P-10 | Substrate potential and polarity | not enough detail to tell | A-03, C-06; Topic 2 |
| P-11 | Conclusions match results | departs | C-02, E-05, G-03 to G-05 |

## Effect on verdicts

No verdict changed.
