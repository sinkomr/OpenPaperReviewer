# Phase 5: Methods deep-dive

## Topic 1: Waveform construction

**What the paper does.** Inverts single-mode UCM exactly (Eqs. (4), (6), A4-A7), then approximates the strain piecewise (Eq. (A34)) with a single viscosity-weighted τ.

**What standard practice requires.** For a model-based design, a check of the delivered quantity on the real material.

**Assessment.** Sound algebra and approximations (maximum rate error 9.4 %, recomputed). Gap: the fluid is multimode (3.5 ms to 8.3 s) and the delivered effective rate is not checked. At nominal Wi = 0.4 (α = 0.56 s⁻¹) the slowest mode has Wi ≈ 4.7.

**Claims affected.** A-01, A-02, A-07, B-03, E-07.

**What would close it.** αeff(ε) from the measured σxy,p and N1; a multimode or nonlinear closure fitted to the fluid.

## Topic 2: Transducer limits and the finite-extensibility reading

**What the paper does.** Draws the 1 mN and 20 N limits and fades out-of-range segments (Fig. 4).

**What standard practice requires.** Out-of-range readings carry no quantitative content; ref. 2 states the same ARES range [C-001].

**Assessment.** Fading is good practice. Gap: the text reads plateaus from curves whose levels are the limit (D-01), and quotes a strain range that passes it (D-03).

**Claims affected.** D-01, D-03, D-04, F-01.

**What would close it.** Smaller geometry or lower-range stresses; report the last in-range strain.

## Topic 3: Sample integrity

**What the paper does.** Fresh load for each repeat in Fig. 4; imaging in the Fig. 5 sequence up to ε = 10.78.

**What standard practice requires.** Edge video through the whole strain range used, as ref. 2 reports for exponential shear [C-001].

**Assessment.** Imaging is a strength. Gap: nothing covers the post-overload parts.

**Claims affected.** D-01, E-01, E-05.

**What would close it.** Edge video for all runs and after cessation; recovered-mass or repeat-SAOS check.

## Topic 4: Post-scission characterization

**What the paper does.** Chirp, five-mode Maxwell fit, with G' extrapolated below about 4 rad/s; pre-MEOW fit from a frequency sweep.

**What standard practice requires.** A mean relaxation time needs the low-frequency G' limit (identity τ̄η ηp = lim G'/ω²).

**Assessment.** The extrapolation is disclosed in the Fig. 7 caption. Gap: it sets τ, and the text and abstract carry τ forward as measured.

**Claims affected.** E-01, E-02, E-07.

**What would close it.** Longer chirps or a post-MEOW sweep with a geometry that has the torque resolution.

## Topic 5: Statistics and processing

**What the paper does.** n = 3 with reload, ±1 SD shading; viscosity per repeat then averaged; Savitzky-Golay windows stated.

**Assessment.** Sound for Fig. 4. The chirp-MEOW sequence has no stated replication or control. The σxy,p subtraction uses a fitted ηs = 0.58 Pa s with no uncertainty. The CaBER relaxation time of the same fluid in ref. 26 is 0.96 s [C-004], against 0.71 s used here.

**Claims affected.** E-01, E-08.

**What would close it.** State n for Fig. 5, add a chirp-only control, give the effect of τ = 0.71 against 0.96 s.

## Topic 6: Availability

**What the paper does.** No data or code statement; appendix gives the waveform formulas.

**Assessment.** Gap: the raw stresses needed to check αeff and εf are not available. The formulas allow the waveforms to be rebuilt.

**Claims affected.** none directly.

**What would close it.** Deposit raw stress, strain and image data and the analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on headline numbers | departs | E-02; Topic 5 |
| P-3 | Calibration and limits | complies | C-01; Topic 2 |
| P-4 | Control for the sequence | departs | E-01, E-08 |
| P-5 | Ordinary explanations tested | departs | D-01, E-01 |
| P-6 | Processing described | not enough detail to tell | Topic 4 |
| P-7 | Evidence proportional to claim | departs | A-01, F-01 |
| P-8 | Abstract matches results | departs | A-02, D-03 |
| P-9 | Recomputable, consistent values | departs | B-05, D-04, E-04 |
| P-10 | Number of runs stated | departs | E-01; Topic 5 |
| P-11 | Out-of-range data excluded | departs | D-01, D-03 |
| P-12 | Edge integrity through strain range | departs | E-05 |
| P-13 | Effective rate checked on data | departs | A-01 |
| P-14 | Data range fixes relaxation time | departs | E-02 |
| P-15 | Imaging sensitivity to failure | not enough detail to tell | E-05 |

## Effect on verdicts

No verdict changed.
