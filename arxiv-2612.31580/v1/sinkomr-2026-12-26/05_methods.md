# Phase 5: Methods

## Topic 1: Geometric phase analysis and model comparison

**What the paper does.** Raised-cosine GPA on one dislocation; synthetic Volterra, smectic and phase-vortex images processed with the same filter (SI Note 3).

**What standard practice requires.** Models processed like data, a stated resolution, a measured background (unverified judgement).

**Assessment.** Sound in forward-processing the models and in stating the noise floor; gap in the metric. An aspect ratio is scale-free and was used to argue compactness. One defect; λ fitted below the 21 nm PSF.

**Claims affected.** B-02, B-03, B-05, B-07.

**What would close it.** Contour area or radial decay after background subtraction, several defects.

## Topic 2: Stroboscopic recovery and controls

**What the paper does.** Compares a −65 ps and a +20 ps image (Fig. 3); relies on fringe visibility for phase memory.

**What standard practice requires.** A pristine or laser-off reference of the same field, position-by-position comparison, delays before and after (unverified judgement).

**Assessment.** Gap. No laser-off image, one positive delay, one pair, no phase map. The I0 matching against bend-contour change is a sound control.

**Claims affected.** C-02, C-05, E-03, E-04.

**What would close it.** Laser-off, −65 ps and +20 ps images of one field at matched dose, with phase-difference maps and a static sharpness target.

## Topic 3: Specimen temperature (speculation, order of magnitude)

**What the paper does.** Calls the drive moderate and tests for "cumulative thermal depolarization" through contrast; no temperature is estimated or measured, and the window size is not given.

**What standard practice requires.** An estimate of single-pulse and steady-state temperature rise (unverified judgement).

**Assessment.** Gap. Derivation from the paper's absorbed fluences, with assumed heat capacity C = 3 × 10^6 J m^-3 K^-1 and thickness d = 58 nm (oxide plus Si3N4):

Single pulse: ΔT1 = F_abs/(C d). At 0.20 mJ/cm², F_abs = 0.083–0.82 J/m² (8.3–82 µJ/cm²), C d = 0.174 J m^-2 K^-1, so ΔT1 ≈ 0.5–5 K. At 0.75 mJ/cm², ≈ 2–18 K.

Steady state, Gaussian spot (w = 50 µm) in a thin membrane held cold at radius R: ΔT ≈ P_abs [ln(2R²/w²) + 0.577] / (4π k d). Incident power at 0.20 mJ/cm²: F πD²/4 × f = 15.7 nJ × 200 kHz = 3.1 mW; absorbed 0.13–1.3 mW. Assumed kd = (1.2–5.8) × 10^-7 W/K and R = 100–250 µm (ln term 2.7–4.5).

| case | P_abs (mW) | k d (W/K) | ln term | ΔT (K) |
|---|---|---|---|---|
| low | 0.13 | 5.8 × 10^-7 | 2.7 | ~50 |
| middle | 0.47 | 3 × 10^-7 | 3.5 | ~440 |
| high | 1.3 | 1.2 × 10^-7 | 4.5 | ~3,900 (not physical for a surviving film) |

The result is most sensitive to the absorbed fraction (factor 10) and then kd (factor 5), weakly to R. It fails if the spot sits near thick frame or if conduction is better than assumed. The high case is excluded by the film's survival. It shows that a static rise of tens of kelvin or more is plausible and unexamined; it does not show what the temperature was. A rise would not contradict the observed survival, but it changes what "recovery" at −65 ps starts from.

**Claims affected.** C-05, D-03, E-04 (no verdict rests on this topic).

**What would close it.** Electron-diffraction thermometry or an unpumped/pumped lattice-parameter comparison at 200 kHz, and the window dimensions.

## Topic 4: Image processing and provenance

**What the paper does.** Extensive, parameterized steps (p. 14–17); mixes 16-bit preconditioned, raw 32-bit and 8-bit gain-normalized data; adaptive Wiener filter for display of Fig. 5a–c.

**What standard practice requires.** Every step from detector to figure, and robustness on raw data (unverified judgement).

**Assessment.** Sound: no neural-network denoising; many parameters given. Gap: the ImageJ pre-conditioning is not described and the 16-bit SNR is about 25 times the raw one.

**Claims affected.** A-03, A-05; B results use the 16-bit stack.

**What would close it.** Defect analysis repeated on raw frames.

## Topic 5: Statistics and uncertainty

**What the paper does.** Block bootstrap (Fig. 4), Newey–West intervals on 20 groups (Fig. 5), threshold spreads (ED 3).

**What standard practice requires.** Named independent units and noise-corrected estimators (unverified judgement).

**Assessment.** Sound intervals for the time trend; gap in that the headline text uses the undebiased one, and every result comes from one field with no repeat.

**Claims affected.** B-02, E-01, E-02, E-04.

**What would close it.** Replicate fields and membranes; report debiased values.

## Topic 6: Availability

**What the paper does.** Data and nine scripts "upon publication" or on request (p. 17).

**What standard practice requires.** Deposited data and code (unverified judgement).

**Assessment.** Gap for now; the plan is specific.

**Claims affected.** none.

**What would close it.** A public deposit with an identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties carried through | departs | E-02, B-04; Topic 5 |
| P-3 | unpumped and post-run controls | departs | C-05, E-04; Topic 2 |
| P-4 | alternatives tested | departs | C-02, B-05 |
| P-5 | processing described, raw data | departs | A-05; Topic 4 |
| P-6 | conclusions match results | departs | E-04, F-01 |
| P-7 | independent lines of evidence | departs | every headline rests on one technique |
| P-8 | consistency and recomputation | departs | A-06, E-02, E-05, F-02 |
| P-9 | number of regions and repeats | departs | Topic 5 |
| P-10 | resolution at positive delay | departs | C-02 |
| P-11 | specimen temperature | departs | Topic 3 |
| P-12 | GPA resolution and models | complies | Topic 1 |
| P-13 | recovered against unpumped state | departs | C-05 |

## Effect on verdicts

No verdict changed.
