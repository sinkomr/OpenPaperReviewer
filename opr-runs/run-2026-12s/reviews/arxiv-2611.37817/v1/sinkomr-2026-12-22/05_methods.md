# Methods deep-dive

## Topic 1: samples and devices

**What the paper does.** One 15.4 nm film, patterned into Hall bars; one channel measured before and after ALD (Fig. 2); temperature series on the capped channel (Fig. 3); gate series "on a separate device" (p.7); the device for Fig. 4 is not named.

**What standard practice requires.** Name the device behind each figure, state how many were measured, and give the Hall density and mobility of the gated device.

**Assessment.** Gap. The gated device has σ = 0.049 mS (≈ 20 kΩ/sq) at Vg = 0, against ≈ 7.7 kΩ/sq for the capped Hall channel at 1.7 K, and Lφ = 48 nm against 112 nm. The two series are not the same transport state, and conductance, D, τtr and kF for the gated device cannot be checked.

**Claims affected.** C-02, C-03, C-09, D-04.

**What would close it.** A device table and gate-resolved Hall data.

## Topic 2: Hall analysis

**What the paper does.** Single-carrier n2D and μ from the antisymmetrized Hall slope (Eq. 1), with fit standard errors.

**What standard practice requires.** At low temperature in a disordered film, check the electron-electron correction to RH before reading density changes [C-001].

**Assessment.** Sound at 300 K, where Eq. (1) reproduces the resistivities. Gap below 20 K: the density drop is read as freeze-out. The exclusion of uncapped low-temperature data is disclosed and reasonable.

**Claims affected.** A-05, A-06, A-07.

**What would close it.** ΔRH and ΔR against ln T.

## Topic 3: weak-localization fitting

**What the paper does.** Linear-Rashba ILP with free prefactor A, referenced to 0.1 T, fitted 0.11-4 T (0.12-4 T for the gate series) (p.6).

**What standard practice requires.** Fit the data including B = 0, report A, show the dependence on fit window, and check that the fitted parameters give the observed low-field shape. For a spin precession length shorter than Lφ, ILP predicts antilocalization [C-003].

**How this review tested it.** Data and fit curves were read from the vector paths of Figs. 3(a), 3(b) and 5(a). The linear-Rashba Cooperon was evaluated numerically as a Landau-level sum (3 × 3 triplet blocks, coupling √(2k Bso/B), Bso = ħ/(4eLso²), energy cutoff 400 T), in units of e²/πh, and fitted by least squares on 46 fields sampled more densely at low field (18 from 0.11 to 0.6 T, 28 from 0.7 to 4 T). The window tests used 50 uniformly spaced points and started each fit at A = 0.7, Bφ = 0.015 T, Bso = 0.1 T. It reduces to ψ(1/2 + Bφ/B) − ln(Bφ/B) for Bso → 0, and it reproduces the plotted fit curves to 0.0006-0.0016 e²/πh rms when its parameters are free (the 1.7 K temperature curve with the printed parameters: 0.009). A second implementation, from the closed series form of the ILP expression (written from recollection, not taken from an opened source), agrees with the Landau-level sum to 0.0003 e²/πh in field differences.

**Results.**

| Test | Result |
|---|---|
| 1.7 K, printed parameters, field below 0.1 T | model Δσ(B) − Δσ(0) = −0.04, −0.08, −0.14 at 0.03, 0.05, 0.1 T; data +0.004, +0.013, +0.048 |
| 1.7 K data, window 0.11-1, 0.11-2, 0.11-4 T | Lφ = 52, 63, 113 nm; Lso = 54, 46, 40 nm |
| 1.7 K data, window to 6 or 9 T | Lφ runs away (no finite optimum) |
| 1.7 K data, 0.11-4 T, other samplings | Lφ = 90 nm (46 points), 80 nm (logarithmic) |
| 20 K data | Lφ = 23.2, Lso = 28.2 nm, as printed |
| Gate series, plotted fits | Lφ = 49-70 nm (printed 48-68); Lso = 31.5-37.0 nm (printed 38.5-44.5) |
| No-SOC form, data | rms 0.006-0.035 against 0.003-0.022 with SOC |

**Assessment.** Gap. The model describes the fitted window, but at 1.7 K the fitted spin-orbit term contradicts the data outside it, A is not reported, errors are fit standard errors only, and the printed gate-series Lso does not match the plotted curves. The reading uncertainty of the vector data is small compared with these differences; symmetrization and point weighting of the original fit are unknown.

**Claims affected.** B-02, B-03, B-04, B-05, D-01.

**What would close it.** Code, raw data, A, and fits from B = 0.

## Topic 4: from fit fields to times and mechanisms

**What the paper does.** τ = ħ/(4eDB), L = √(Dτ) (Eq. 5); D from Supplementary Note 3; AAK form (Eq. 8); DP scaling (Eq. 9).

**What standard practice requires.** One D per state; theory evaluated numerically against data in its validity range [C-002], with the self-consistent logarithm at small g [C-014]; spin-orbit strength from Bso [C-003].

**Assessment.** Gap. Lφ, τφ and σ agree with each other (D ∝ σ, m* ≈ 0.40 me [C-004]), which is sound. Lso²/τso differs from Lφ²/τφ by 1.32-1.44. Eq. (8) at the measured σ gives no rise in Lφ, because its ln g form is unreliable at these conductances; the self-consistent form gives 40-65 nm against 48-68 nm measured [C-014], so the data do not exclude interaction dephasing. Longer Lso is read as stronger coupling. kF l = σh/e² = 1.3-2.5 for the gated device, at the edge of the weak-disorder regime in which WL, ILP and AAK are derived; this adds an uncontrolled model error to all gate-series numbers.

**Claims affected.** C-04 to C-07, D-02 to D-04.

**What would close it.** A table of σ, n, D, τtr, Bφ, Bso, α at each Vg, and Eq. (8) overlaid on Fig. 5(d).

## Topic 5: angle dependence

**What the paper does.** Five angles from 15° to 75°, plotted against B and B cos(θ − θ0).

**Assessment.** Sound for the low-field collapse. θ0 is undefined; no near-parallel field sweep is shown.

**Claims affected.** B-07, B-08.

**What would close it.** State θ0 and add a 90° sweep.

## Topic 6: availability and supplement

**What the paper does.** Data on request; no code; the supplement is referred to but not posted with v1.

**Assessment.** Gap. Supplementary Notes 1-3 and 5 and Figs. S3-S5 carry the symmetrization, HLN comparison, D and the DP test.

**Claims affected.** B-04, B-05, C-03, D-02, D-04.

**What would close it.** Post the supplement and data with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties include model choices | departs | B-03, B-06; Topic 3 |
| P-3 | Calibration of angle, instruments | not enough detail to tell | B-07; Topic 5 |
| P-4 | Comparison with effect absent | complies | A-03; B-01 |
| P-5 | Alternatives tested by measurement | departs | A-04, C-07, D-04 |
| P-6 | Processing steps described | not enough detail to tell | Topic 6; Note 1 absent |
| P-7 | Robust to window, reference | departs | Topic 3 |
| P-8 | Evidence proportional to claims | departs | C-07, D-04 |
| P-9 | Conclusions match results | departs | C-09, E-06 |
| P-10 | Values agree across paper | departs | D-01, D-02; Topic 1 |
| P-11 | Derived numbers recomputable | departs | B-06, C-06, D-02 |
| P-12 | Figures and axes defined | departs | B-07 (θ0); Fig. 5 caption |
| P-13 | Number of devices | departs | Topic 1 |
| P-14 | Analysis choices disclosed | departs | B-03; Topic 3 |
| P-15 | Fit reproduces data to B = 0 | departs | B-03 |
| P-16 | Dephasing law in range, right σ law | departs | C-04, C-06 |
| P-17 | SOC strength from Bso, DP at fixed α | departs | D-03, D-04 |
| P-18 | Interaction correction to Hall | departs | A-05 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 revised C-06, C-07, D-02 and D-04 (see 07_verification.md).
