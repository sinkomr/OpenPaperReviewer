# Methods deep-dive

## Topic 1: Scanning SQUID imaging of remanence

**What the paper does.** DC flux maps and line profiles at 2 K with a 0.75 µm pickup loop at constant, unstated height (p. 9).
**What standard practice requires.** A stated sensor height and point-spread function when profiles are compared with models.
**Assessment.** Sound for detecting the remanence (ZFC and 2 K field-cycling controls, maps on a common scale). Gap: height unstated; the maps are relative, so a uniform field is invisible in them.
**Claims affected.** D-01 to D-06.
**What would close it.** Height and resolution from a vortex or field-coil fit.

## Topic 2: Residual real field

**What the paper does.** Zero field is about 3 mG; no reference superconductor.
**What standard practice requires.** An independent field probe through the same protocol; Persky et al. used an NbSe2 flake [C-001].
**Assessment.** Gap within this paper. The 2 K field-cycling null (Fig. 1d3) excludes remanence in shields or coil that does not depend on temperature, but not flux held by an element warmed through its own transition. The prior control (0.25 Oe, from 4.2 K) argues against it for that set-up.
**Claims affected.** E-02, E-03, E-04.
**What would close it.** The reference-flake control on the same chip, up to 4 Oe.

## Topic 3: Flux-to-field calibration and ratios

**What the paper does.** Linear fit of zero-field-cooled response (Fig. S5); peak-to-peak ratios.
**Assessment.** Sound: recomputed values agree (A-04, C-01). Gaps: no uncertainty on slope or intercept; ± values are line-cut scatter; five-flake data absent.
**Claims affected.** B-07, B-08, C-03.
**What would close it.** A per-flake table with repeat-cycle spreads.

## Topic 4: Source modelling

**What the paper does.** Ginzburg–Landau solution for an infinite cylinder (κ = 10, rb = 10λ or 30λ), a height correction at h = λ, and a thin-disc Fourier argument (S7).
**What standard practice requires.** The measured quantity (B_z at sensor height) computed for the sample geometry, for every source compared.
**Assessment.** Gap. Fig. 3 plots interior fields; the amplitude in Eq. (15) depends on the grid as written; the limit used in Eq. (23) is not met; S7.2 sums only the superconducting current, so S7f omits the magnetization's bound current.

A check made for this review (calculation, not a fit to the data). A thin disc of radius R with London screening, K = −A/(μ0 λp), λp = λ²/d = 2.5 µm, A the total vector potential (source plus screening currents, zero fluxoid). Sources: a uniform applied field, A = B r/2; or a uniform perpendicular magnetization, a bound edge current M·d. The disc was divided into 600 rings (strip self-term radius 0.223 Δr) and the linear system solved; B_z was then evaluated at height h. Check: in the strong-screening limit the moment is within 0.2% of −(8/3)R³B/μ0; doubling the rings changes the results by less than 0.1%. Shape difference is the rms difference of the two profiles, each divided by its central value, over 0 to 2.5 R.

| R (µm) | h (µm) | Shape difference (rms) | Screened / unscreened magnetization signal (peak to peak) |
|---|---|---|---|
| 4 | 1 | 0.46 | 0.88 |
| 4 | 2 | 0.22 | 0.81 |
| 4 | 4 | 0.092 | 0.83 |
| 4 | 6 | 0.052 | 0.85 |
| 12 | 1 | 1.78 | 0.88 |
| 12 | 2 | 0.96 | 0.80 |
| 12 | 4 | 0.46 | 0.69 |
| 12 | 6 | 0.28 | 0.62 |

So shape can separate the two sources when the sensor is close compared with the radius, and hardly at all when the height reaches the radius. Screening leaves most of the magnetization signal: there is no near cancellation. The rms figure divides each profile by its central value, which inflates it where the magnetization signal is weak at the centre (R = 12 µm).

Where the profiles peak (Phase 7 extension, same code, R = 12 µm, the Fig. 3 flake). The magnetization profile has its extremum at 0.93 R, 0.87 R, 0.74 R and 0.57 R for h = 1, 2, 4 and 6 µm, and at the centre for h = 9 and 12 µm. The applied-field response is largest at the centre at all these heights. Fig. 3i has a single extremum at the centre. So, within this model, a uniform magnetization fits the data poorly unless h is above about 6 µm, and an applied-like source fits the shape. The assumptions are a circular disc (the flakes are elongated), a uniform perpendicular M, λp = 2.5 µm (itself asserted), no pickup averaging, and h not known.

**What Fig. S7f contains (calculation).** S7.2 takes the loop current to be j = j_SC. Thin rings at h = λ, rb = 30λ, with exponential edge currents of decay length λ, were summed. One factor, the unstated radial step, was set so that the screening part of panel c gives −0.017 at the centre. The screening current of panel d (total sheet current equal to M = 0.05, edge at 28λ) then gives −0.008 at the centre, a minimum of −0.031 at 26λ and +0.022 at the edge; panel f reads −0.009, −0.032 at 26λ and +0.023. Adding the bound current M at 28λ gives +0.001 at the centre, +0.021 near 27λ and −0.016 near 29λ. Panel f is therefore the screening current's field alone, not the field above a magnetized sample.

**The argument that does work (calculation).** A static uniform M unchanged through Tc gives above Tc a signal at least as large as its screened signal below (ratios above are below 1; 0.61–0.93 over h = 0.5–12 µm). Fig. 3f shows ≲0.5 mΦ0 against about 60 mΦ0 below Tc, so such an M explains at most about 1% of the signal, assuming the two maps were taken at the same height and location, and Fig. 3f below T* (its temperature is not stated).
**Claims affected.** D-01 to D-07, D-09.
**What would close it.** Forward models of B_z for each flake outline at the measured height.

## Topic 5: Vortex trapping

**What the paper does.** Takes flakes to be vortex-free because λ is small compared with their size.
**What standard practice requires.** Compare the cooling field with the width-dependent trapping field [C-007].
**Assessment.** Gap. BK = 1.65 Φ0/W² gives 0.53 G at W = 8 µm (1.65 × 2.07e-15 Wb / (8e-6 m)² = 5.3e-5 T) and 0.065 G at 23 µm. Training at 1.5–2 G would be expected to trap vortices; the images show none and the field-cooled response is larger, not smaller, than the zero-field-cooled one. The observation stands; it is unexplained. It could also mean the field was off before Tc in some runs, which the text does not say.
**Claims affected.** A-02, B-04, E-01.
**What would close it.** Widths, thicknesses, cooling protocol per data set, and a measured trapping field.

## Topic 6: Protocols for history and time dependence

**What the paper does.** TRM loops (Fig. 2, S6); waiting-time test (Fig. S3).
**Assessment.** The loops are a sound design, and their zero-training-field points test zero-field recooling. Gaps: one branch at 3.49 K, differing maximum fields, no error bars, and S3 tests waiting in field, not retention.
**Claims affected.** B-05, B-12, C-03, C-04.
**What would close it.** Full loops at a common maximum field; a field-off retention test.

## Topic 7: Availability and reporting

**What the paper does.** Data on request; no code; thicknesses, widths, height and which flake each figure shows are missing.
**Assessment.** Gap. The model cannot be rerun from the text (grid and tolerance unstated). Sign conventions differ between Figs. 1, S2 and S4; the Fig. 1e caption mislabels the dashed curve; no blinding or selection rule is stated.
**Claims affected.** B-06, B-08, B-10.
**What would close it.** A data and code deposit and a sample table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs (on request) | Topic 7 |
| P-2 | Code and analysis detail | departs | Topic 7 |
| P-3 | Uncertainties stated | departs | Topic 3; B-07, C-03 |
| P-4 | Uncertainties propagated | departs | Topic 3 |
| P-5 | Calibration described | complies | A-04 |
| P-6 | Null comparisons | complies | B-02, B-03 |
| P-7 | Expectation bias | not enough detail to tell | Topic 7 |
| P-8 | Alternatives measured | departs | E-02, D-07 |
| P-9 | Same values everywhere | departs (sign conventions) | B-06, Topic 7 |
| P-10 | Numbers recomputable | departs in part (D-04) | B-07, D-04 |
| P-11 | Figures match text | departs | B-10, B-12, D-01 |
| P-12 | Separate panels, separate data | complies (S6 is a replot of Fig. 2 data, as the text implies) | C-02 |
| P-13 | Evidence against tier-3 size | departs | E-02 |
| P-14 | Independent lines | departs | E-02 |
| P-15 | Conclusions match results | departs | B-12, D-07, E-03 |
| P-16 | Processing described | not enough detail to tell (background subtraction) | Topic 7 |
| P-17 | Independent units stated | departs | B-08 |
| P-18 | Selection disclosed | departs | B-08 |
| P-19 | Scatter against noise | complies | B-11, B-12 |
| P-20 | Residual-field probe | departs (done only in prior work) | Topic 2 |
| P-21 | Trapping field compared | departs | Topic 5 |
| P-22 | Sensor height applied | departs | Topic 1, D-06 |
| P-23 | Model compares same quantity | departs | D-01, D-03 |
| P-24 | Model geometry matches sample | departs | D-04, D-05 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed D-02 (07_verification.md).
