# Methods deep-dive

## Topic 1: RF drive and deflection measurement

**What the paper does.** Sine drive from a signal generator at a nominal 125 mA through wire bonds and coax; deflection read from time-averaged diffraction patterns at 80 keV (Sec. II A, IV; Fig. 2(b)).

**What standard practice requires.** Delivered current or reflection over the band; in a comparable RF-biased TEM the line was monitored and damped against standing waves [C-002].

**Assessment.** Gap: no S-parameters, current, repeat or camera-length calibration. The direct optical readout of the deflection is a sound, sensitive method.

**Claims affected.** A-04, A-05, C-07, C-09.

**What would close it.** S11 and current monitoring; a chip without pole pieces on the same line.

## Topic 2: magnetic characterization (MOKE and FMR)

**What the paper does.** Kerr loops and images of the yoked piece; broadband FMR maps at three heights and two field orientations.

**What standard practice requires.** Description of background handling; comparison with the device under its own drive.

**Assessment.** Sound for identifying stripe domains and extra low-field branches; gap in that no zero-field line cuts or frequencies are tabulated and FMR was on different samples. A field-independent band near 6 GHz is not explained.

**Claims affected.** C-05, C-06, C-09.

**What would close it.** Line cuts on the same axis as the deflection sweep.

## Topic 3: stroboscopic imaging

**What the paper does.** Two synchronized generators, phase stepped, 50 MHz, no chopping aperture, nine delays, 1.5 s frames.

**What standard practice requires.** A measured pulse or window duration [C-004, C-005].

**Assessment.** The time-resolved sense is convincing (arc advances with phase). The 6 ns window is not measured. The velocity analysis rests on single-pixel brightness, without uncertainties, and its normalization disagrees with the images. The experimental defocus (-13.73 mm) and the simulated defocus (2 um) differ by more than three orders of magnitude and in sign; the paper does not say why, so the simulated image contrast is not a like-for-like comparison.

**Claims affected.** D-03, D-05, D-06, D-09.

**What would close it.** Tracked positions with uncertainties; a measured window; simulation at the experimental defocus.

## Topic 4: micromagnetic simulation

**What the paper does.** mumax3 with Zhang-Li torques; no Oersted field; one cell through the thickness.

**What standard practice requires.** Convergence and input values; values agree with the cited sources [C-011, C-012].

**Assessment.** Resonance frequency is reproduced. Orbit size is about 4 times too small at resonance and 6 times at 50 MHz; the paper states the Oersted omission. No convergence test.

**Claims affected.** D-01, D-02, D-10.

**What would close it.** Include the Oersted field from the strip and contacts; refine z.

## Topic 5: data, code, supplementary material

**What the paper does.** Deposit promised on publication; on request until then. Videos are in the arXiv source.

**Assessment.** Gap for now; adequate if the deposit happens.

**Claims affected.** none.

**What would close it.** The OPARA identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 5 |
| P-2 | consistent samples and values | departs | A-02, E-05 |
| P-3 | figures match text | departs | B-03, D-06 |
| P-4 | capability backed by example | departs | A-03, E-06 |
| P-5 | drive measured versus frequency | departs | Topic 1 |
| P-6 | control measurement | departs | C-07 |
| P-7 | MOKE processing described | complies | B-02 |
| P-8 | deflection versus input | departs | B-03 |
| P-9 | uncertainties and calibration | departs | B-04, D-06 |
| P-10 | ellipticity quantified | departs | C-03, C-08 |
| P-11 | FMR background handling | not enough detail to tell | Topic 2 |
| P-12 | same-axis comparison | departs | C-06 |
| P-13 | alternatives measured | departs | C-07 |
| P-14 | pulse duration measured | departs | D-03, E-03 |
| P-15 | derived numbers recompute | departs | D-06, E-05 |
| P-16 | structural image for cause | departs | D-05 |
| P-17 | derived values and scatter | departs | D-06, E-05 |
| P-18 | convergence shown | departs | D-10 |
| P-19 | citations say what is claimed | departs | E-01, E-02 |

## Effect on verdicts

No verdict changed.
