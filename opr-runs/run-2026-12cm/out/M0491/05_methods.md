# Phase 5: Methods

## Topic 1: Film preparation and as-grown transport

**What the paper does.** PLD at 193 nm from five targets on several substrates; O2 pressure of 2e-2 and then 7e-3 mbar; van der Pauw and Hall (Sec. 2, Tables 1, 2).

**What standard practice requires.** Mutually consistent ρ, n and µ; repeats; the undoped control under each growth condition.

**Assessment.** Gap. The low-pressure series (Table 2) is consistent to 1 % and tuning n by O2 pressure is well shown. Table 1 is inconsistent in four rows; no undoped film at 7e-3 mbar; no repeats; transport on silica and sapphire films is not reported.

**Claims affected.** A-05, A-06, A-16, B-05, D-03.

**What would close it.** Corrected Table 1, Hall data for each substrate, an undoped 7e-3 mbar film.

## Topic 2: Laser-processing comparisons

**What the paper does.** 1030 nm, 500 kHz, 350 or 800 fs, 2.5 m/s, 4 µm line spacing; chosen SEM fields at chosen fluences (Figs. 4, 5, 7, 8).

**What standard practice requires.** (Unverified judgement, P-24.) Matched dose relative to each sample's threshold, thresholds reported, one variable changed at a time.

**Assessment.** Gap. The spot size was measured by a stated method and fluences are quoted, which is sound. The undoped control uses other d and v; comparisons of substrate and pulse duration use different fluences; no thresholds except about 460 mJ/cm2 on sapphire; FFT periods are promised in Methods but not reported.

**Claims affected.** B-02, B-07, B-09, C-02, C-04.

**What would close it.** A fluence matrix under identical d and v with measured thresholds and periods.

## Topic 3: Four-point probing of the anisotropic areas

**What the paper does.** An Ossila probe (in-line geometry, C-010, not opened), 1.27 mm spacing, on ablation-isolated 6 × 6 mm² squares, one reading along and one across the ripples, software geometry correction; ξ = R⊥/R∥ (Sec. 2.3, p. 19).

**What standard practice requires.** A method that separates the two components: van der Pauw/Wasscher mapping, Montgomery, square probe or patterned bars. For an in-line array on an infinite anisotropic sheet both orientations read √(R∥R⊥) [C-001].

**Assessment.** Gap.

Calculation (this review). Stretching coordinates, x' = x √(R∥/Rm), y' = y √(R⊥/Rm), with Rm = √(R∥R⊥), maps the square a × a onto an isotropic rectangle A × B = a √(R∥/Rm) × a √(R⊥/Rm) with sheet resistance Rm (Ω/□). Current I enters at x1 and leaves at x4 on the line y = B/2; voltage is read at x2, x3, with insulating edges:

V/I (Ω) = Rm Σ_{m≥1} (2/A) [cos(k x2) − cos(k x3)] [cos(k x1) − cos(k x4)] coth(kB/2)/(2k), k = mπ/A (1/m), x_i the stretched probe positions.

The reading across the ripples follows by exchanging R∥ and R⊥. Assumptions: probe centred and parallel to an edge, a = 6 mm, spacing 1.27 mm, uniform anisotropy, one correction factor for both orientations. Check: for R∥ = R⊥ the series gives 1.33 × (ln 2/π), a finite-sample enhancement of the expected sign.

| Measured R⊥/R∥ | True R⊥/R∥ | R∥ read / R∥ true |
|---|---|---|
| 2 | about 6 | about 2 |
| 8 | about 100 | about 9 |
| 89 | about 1e4 | about 100 |

Sensitivity: a = 5 or 7 mm moves the true ratio at a reading of 8 to 80–120 and the R∥ factor to 8–10; shifting the probe line 1–2 mm off centre leaves the true ratio near 97 and moves the factor to 6.6–8.3. Rotation errors, ripple non-uniformity and leakage past the ablated frame are not modelled.

Checked in Phase 7: the series was re-evaluated independently and compared with a finite-difference solution on the unstretched square, which converges to it; readings of 2, 8 and 89 give true ratios of 5.8, 97 and 1.2e4 and R∥ factors of 2.2, 8.8 and 98.

Counter-evidence: [4] reports macroscopic and microprobe readings on FTO that differ by a factor of about 2.6 in R∥ [C-002], less than this model would suggest; the microprobe geometry is not analysed there.

Falsification: a patterned-bar measurement of R∥ on an area processed at 500 mJ/cm2 reading near 900 Ω/□ rather than near 100 Ω/□ would show the model does not describe this set-up.

**Claims affected.** D-01, D-02, D-03, D-04, D-05, D-06.

**What would close it.** Tensor-resolved measurements, and the raw I–V data with probe position and correction factor.

## Topic 4: Composition analysis

**What the paper does.** RBS against a Bi reference, NRA for oxygen, EDX at 15 kV after processing.

**What standard practice requires.** Report the values with uncertainties.

**Assessment.** Gap. RBS cation ratios are given and the reference areal density carries an uncertainty, which is sound. NRA and EDX results are not shown.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Tables of NRA and EDX values.

## Topic 5: Structure and morphology

**What the paper does.** XRD (Fig. 3), SEM, a cross-section.

**What standard practice requires.** (Unverified judgement, P-27.) Peak positions and widths; images of all compared samples.

**Assessment.** Sound for the loss of texture and for the cross-section of the ridges; gap for lattice deformation (extinction rule misapplied), grain size and the missing 5 wt% diffractogram.

**Claims affected.** A-09, A-11, A-12, C-07.

**What would close it.** Peak fits and a 5 wt% pattern.

## Topic 6: Replication, uncertainty, availability

**What the paper does.** Single values; representative images.

**What standard practice requires.** Stated numbers of samples and areas, uncertainties, available data.

**Assessment.** Gap: none of these is given; the SIF was not available.

**Claims affected.** D-01 to D-05, C-04, E-01.

**What would close it.** Repeats and a data statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | SIF and analysis supplied | departs | C-11 |
| P-3 | uncertainties stated | departs | Topic 6 |
| P-4 | uncertainty propagated | departs | A-15 |
| P-5 | calibrations described | not enough detail to tell | Topic 4 |
| P-6 | matched undoped control | departs | B-02 |
| P-7 | randomization or blinding | not applicable | — |
| P-8 | alternatives tested | departs | B-07, C-02 |
| P-9 | processing described | departs | Topic 3 |
| P-10 | raw I–V shown | departs | D-02 |
| P-11 | robust to processing choices | not enough detail to tell | Topic 3 |
| P-12 | evidence matches claim | departs | A-02, B-07 |
| P-13 | independent evidence | departs | B-07, C-08 |
| P-14 | conclusions traceable | departs | C-03 |
| P-15 | values within limits | complies | Topic 1 |
| P-16 | consistent values | departs | D-06 |
| P-17 | recomputable numbers | departs | A-05, B-04, D-03 |
| P-18 | figures match text | departs | A-03, A-09 |
| P-19 | separate data in panels | complies | C-01 |
| P-20 | sample numbers | departs | Topic 6 |
| P-21 | effect sizes with uncertainty | departs | D-02 |
| P-22 | image selection disclosed | departs | B-06 |
| P-23 | scatter plausible | complies | A-15 |
| P-24 | matched fluence comparison | departs | Topic 2 |
| P-25 | Hall consistency | departs | A-05 |
| P-26 | anisotropy-capable probe method | departs | Topic 3 |
| P-27 | XRD analysis | departs | A-11 |

## Effect on verdicts

No verdict changed.
