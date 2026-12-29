# Phase 5: Methods deep-dive

## Topic 1: Separating magnetic from optical signals

**What the paper does.** Compares normalized rotation and ellipticity at 5.8 K to 4 ps (Fig. S1); applies 0.1 T in one stated direction.

**What standard practice requires.** Separation by reversing the magnetization, with rotation and ellipticity compared on the separated signal [C-001].

**Assessment.** Gap. No reversal, one temperature, sub-ps to 4 ps only; a non-magnetic E^2 signal [C-002] is not addressed. Sound: both rotation and ellipticity were measured.

**Claims affected.** B-03, B-05, E-01, E-02.

**What would close it.** Odd/even separation at several temperatures and both time ranges; pump-polarization dependence.

## Topic 2: Amplitudes, scaling and reproducibility

**What the paper does.** Window averages against temperature and field (Figs. 2(b), 3(b), S2).

**What standard practice requires.** Error bars or repeats; consistency between data sets.

**Assessment.** Gap. No error bars; 172 K slow-window value differs by 2.5 times between Figs. 3(b) and S2(d); the low-field points lie above the quadratic curves (free exponent about 1.3-1.5; an unreported offset could also explain it). No static Kerr angle, so no demagnetized fraction. Sound: dense temperature sampling around Tc, and raw traces shown.

**Claims affected.** B-04, B-05, C-04.

**What would close it.** Repeats, error bars, the static Kerr angle, an explanation of the 172 K difference.

## Topic 3: Rise-time fitting

**What the paper does.** Single exponential plus offset, t0 = 1 ps, start time 2, 10 or 50 ps by temperature (SM p. 8). The ranges share their end points (155, 175 K).

**What standard practice requires.** Uncertainties and a start-time test.

**Assessment.** Gap, small for the trend. The traces and fits are shown (Fig. S3(c)), which is good practice. Below 160 K the rise is a few per cent of the window and weakly constrained.

**Claims affected.** C-02 (confidence only), C-03.

**What would close it.** Fit errors; fits with a common start time.

## Topic 4: The TDGL model

**What the paper does.** Table I parameters from M(T); temperature step from energy balance; Gamma fitted at 175 K, then 1.9 times larger for Fig. S7.

**What standard practice requires.** One parameter set; sensitivity of the result to inputs.

**Assessment.** Sound: parameters and equations are complete enough that the reviewer reproduced Figs. 4(b) and S7. Gap: two values of Gamma; no sensitivity analysis; no magnetic specific heat; amplitude compared only after normalization.

Reviewer's sensitivity runs (rise time in ps at base 170, 172, 175, 177 K; nominal 136, 299, 383, 229): temperature offset -1 K gives 104, 192, 530, 288; +1 K gives 192, 482, 288, 190; temperature rise halved gives 124, 273, 452, 253; doubled gives 165, 331, 293, 193.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** A single Gamma with a fitted temperature offset and stated ranges.

## Topic 5: Temperature of the probed spot

**What the paper does.** Gives a single-pulse temperature rise (about 0.9 K near Tc) and assumes no heat diffusion over 600 ps.

**What standard practice requires.** Repetition rate, average heating, thermometry.

**Assessment.** Gap. The diffusion assumption is reasonable: diffusion length sqrt(D t) for D of order 5e-6 m2/s (an assumed, typical metallic value) and t = 600 ps is about 55 nm, well below the 510 nm pump depth. Average heating from both beams is not discussed, and the model shows that 1 K matters.

**Claims affected.** D-02.

**What would close it.** Repetition rate, an in-situ check of Tc from the static Kerr signal under the same illumination.

## Topic 6: Availability and samples

**What the paper does.** Growth recipe and lattice constants; no data or code statement; number of crystals not stated.

**What standard practice requires.** Data for main figures; sample count.

**Assessment.** Gap for data; the growth description is sound.

**Claims affected.** none.

**What would close it.** Deposit of traces and model code; statement of the crystal(s) used.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | code or analysis detail | complies | Topic 4 |
| P-3 | same values everywhere | departs | C-04, D-01 |
| P-4 | recomputable numbers | complies | A-02, D-05, Topic 4 |
| P-5 | figures match text | departs | B-04, B-02 |
| P-6 | no duplicated data | complies | traces compared by eye; no repeats seen |
| P-7 | controls for absence | departs | B-03, Topic 1 |
| P-8 | alternatives measured | departs | B-03 |
| P-9 | uncertainties and calibration | departs | Topics 2, 3 |
| P-10 | processing described, robust | not enough detail to tell | Topic 3 |
| P-11 | repeats and scatter | departs | B-06, C-04 |
| P-12 | odd/even in magnetization | departs | Topic 1 |
| P-13 | rotation vs ellipticity coverage | departs | Topic 1 |
| P-14 | THz Kerr excluded | departs | B-03 |
| P-15 | static Kerr reference | departs | Topic 2 |
| P-16 | one model parameter set | departs | D-01, D-03 |
| P-17 | model sensitivity | departs | Topic 4 |
| P-18 | local temperature | departs | Topic 5 |
| P-19 | conclusions in proportion | departs | E-01, E-03, E-07 |

## Effect on verdicts

No verdict changed.
