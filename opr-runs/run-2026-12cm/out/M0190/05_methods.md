# 05 Methods deep-dive

## Topic 1: Bend-contour 4D-UEM and polarization selection

**What the paper does.** Reads lattice motion from shifts of bend contours at 29°, 19° and [0001] (p3–5), with SVD demodulation per 11 nm strip (p17–18, S6).

**What standard practice requires.** The contrast mapping checked against diffraction theory and specimen geometry [C-018], [C-017].

**Assessment.** Sound as a way to find frequencies and to see travelling contrast; the SVD demodulation is checked against the measured contour gradient (r = 0.715) and by synthetic stacks. Gap: suppression of breathing contrast at [0001] is assumed, not measured, and bending at the step is not modelled.

**Claims affected.** A-01, A-04, C-01.

**What would close it.** Power at 43 and 60 GHz for the same pixels at both orientations.

## Topic 2: Drift registration

**What the paper does.** Phase-correlation shifts, smoothed with σ = 6 acquisition steps, applied to all frames (p17, S1–S3).

**What standard practice requires.** A registration step should not inject signal into the analysed band, or its effect should be shown.

**Assessment.** Gap. In the sequential scan one step is 1 ps, and Fig. S1B shows the smoothed x shift still has about 3 nm amplitude near 31 GHz and about 1.8 nm near 45 GHz (read ± 0.3 nm). The rocking amplitudes used in the synthetic tests are 11.8 and 18.9 nm. The main text's statement that drift is removed without attenuating contour oscillations does not address what is added. Fits with and without this correction are not shown. The randomized-order scans would break a delay-correlated shift, but their halo and Q fits are not given.

**Claims affected.** A-03, C-02, D-01, B-01 (caveat).

**What would close it.** Frequencies, Q and the 2D spectra with a drift correction that has no content above a few GHz.

## Topic 3: Q estimation

**What the paper does.** Damped-cosine fits over 14–215 ps on broadband traces; asymmetric intervals; binned profiles with a stated Q > 250 ceiling (p18–19).

**What standard practice requires.** One estimator, its bias shown, and the spread between scans carried into the quoted value.

**Assessment.** Sound: the paper avoids narrowband envelopes and shows that they saturate (Fig. S4A), and marks the finite-window ceiling. Gaps: the noisy synthetic test recovers 84 for an injected 69.5 and 19.5 for 14.0 (read from Fig. S4B); interior Q depends on baseline treatment (146.6 against 309.8 on 43L); between-scan spread is not in the quoted drop. The text's "even steeper 90%" for all 43L strips compares a different estimator (317.5 → 30.9) with the 146.6 → 34.0 figure; like for like the change is 88 % → 90 %. The waveforms in Fig. 2A show an interior strip with Q = 127, well above the terrace value of 69.5.

**Claims affected.** B-01, B-02, B-04.

**What would close it.** A table of Q∞ and Qstep for all scans from one pipeline.

## Topic 4: Spatial length fits and modulus inversion

**What the paper does.** Exponential fits, moving-block bootstrap (4 strips), inversion through a static strip determinant (p19, S4–S5).

**What standard practice requires.** Uncertainty robust to block length [C-020] and to model choice; an inverted constant validated by a forward model.

**Assessment.** Sound: wide, skewed intervals are reported and a welded-truth control is run. Gaps: 4-strip (44 nm) blocks are shorter than the 100–200 nm undulations in Fig. 4; the 43L exclusion was chosen after seeing the dip; the static-to-dynamic mapping is not tested, and the paper's own simulation needs an imposed ΔC33 profile to red-shift.

**Claims affected.** D-01 to D-05.

**What would close it.** A simulation that yields the measured f(d⊥) from a single physical change near the step.

## Topic 5: Dispersion and simulation against data

**What the paper does.** Chebyshev plate dispersion and a matched flat/stepped FDTD (p19, S11–S13).

**What standard practice requires.** A verified scheme [C-019], a known-answer case, and comparison in the measured quantity.

**Assessment.** Sound: the flat-plate control, energy closure ≤ 0.30 %, node convergence; the gap was reproduced independently for this review. Gaps: the simulation's forward spectrum has little power where the data peak (Fig. S6C against Fig. 3D); the plotted "Q" is a smoothed proxy (≈ 471 for a lossless flat plate against 6944 by damped cosine); no stepped run with C13 = 0; the compliant run uses C44 = 1.75 GPa while Fig. 5B's caption gives 0.7–0.9 GPa.

**Claims affected.** C-04, C-05, E-02, E-03.

**What would close it.** Simulated frames passed through the experimental pipeline.

## Topic 6: Replication, controls and availability

**What the paper does.** One step on one crystal, seven scans; no step-free region analysed; data and scripts to be released on publication (p23).

**What standard practice requires.** Independent specimens or a null region; data available to readers.

**Assessment.** Gap. Scans are repeat measurements of one object. The paper does not say whether the 2019 scans are those analysed in Ref. 20.

**Claims affected.** B-01, C-01, F-06.

**What would close it.** A second step, a uniform control region, and the public deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | complete uncertainties | departs | A-02, B-01, D-02 |
| P-3 | control without the effect | departs | Topic 6, C-01 |
| P-4 | alternatives tested | departs | B-03, C-05, D-03 |
| P-5 | processing shown harmless | departs | Topic 2 |
| P-6 | robust to choices | departs | Table S2 given; D-01, B-04 |
| P-7 | evidence matches tier 3 | departs | C-05, D-03 |
| P-8 | internal agreement | departs | E-02, D-05; Table 1 gives 8.0 km/s for 43L where the text gives 7.6–7.8 |
| P-9 | unit of replication | complies (stated); one step | Topic 6 |
| P-10 | exclusions disclosed | complies | disclosed, though chosen after inspection; D-01 |
| P-11 | contrast mapping | not enough detail to tell | Topic 1 |
| P-12 | data on the dispersion branches | departs | C-04, Topic 5 |
| P-13 | FDTD comparison | departs | E-02, Topic 5 |
| P-14 | length-fit uncertainties | not enough detail to tell | Topic 4 |
| P-15 | static length for dynamic mode | departs | D-03 |

## Effect on verdicts

No verdict changed.
