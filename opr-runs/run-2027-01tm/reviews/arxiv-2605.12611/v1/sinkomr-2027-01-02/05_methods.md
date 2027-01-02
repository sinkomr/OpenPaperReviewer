# Phase 5: Methods deep-dive

## Topic 1: Ellipsometric extraction of εc

**What the paper does.** Fits Ψ, Δ at 40–60° from one 59 nm flake with independent Drude-Lorentz sets for εab and εc, unweighted least squares (pp. 3–4, SI S6–S7). No Mueller matrix, as the paper states.

**What standard practice requires.** Demonstrated sensitivity to each fitted component. Far-field signals from a high-index layered film depend weakly on the out-of-plane component [C-001].

**Assessment.** Sound: multiple angles, thickness fixed by AFM, oxide fitted separately, uniaxial form justified by symmetry. Gap: no sensitivity or correlation analysis. Reviewer calculation: a transfer matrix following Eqs. S2–S11 (d_ox = 288 nm, SiO2 n = 1.46, Si constants approximated from textbook values) reproduces the plotted fit curves to 0.03–0.12° rms and gives Table 1 rms residuals of 0.52° (Ψ) and 1.13° (Δ) on 288 points digitized from the embedded Fig. 2 raster (ring-template matching; reading error about 0.2° in Ψ, 0.4° in Δ). Refits with bounded least squares, 6 starts:

| Model (ε∞, Drude, Lorentz) | rms Ψ (°) | rms Δ (°) | sum of squares (deg²) |
|---|---|---|---|
| Table 1 as printed | 0.52 | 1.13 | 219 |
| Table S1 isotropic as printed | 0.63 | 1.56 | 402 |
| refit, paper's oscillator form | 0.53 | 0.94 | 167 |
| same, Γ_D ≥ 0.1, ε∞ ≥ 0.5 | 0.58 | 0.96 | 178 |
| εc metallic at all E (Drude only, ε∞ ≤ 0) | 0.61 | 1.05 | 211 |
| same, Γ_D ≥ 0.1 | 0.68 | 1.09 | 234 |
| εc constant, Re ≥ 0 (hit bound 60) | 0.64 | 1.05 | 216 |
| εc constant, Re ≤ −5 (hit bound −60) | 0.62 | 1.06 | 214 |

The constant-εc runs end at their bounds and show only that large |εc| of either sign is tolerated. Residuals are systematic, so differences in sum of squares are not a likelihood test. The metallic-εc models have no Type-II window but are Type-I above about 1.45 eV, and their c-axis Drude weight is at or near its bound.

Check on a second digitization (384 points, marker tracks followed by eye and refined by ring matching; robust bounds except the first): Table 1 287; best anisotropic 227; metallic εc 276 (281 with c-axis Drude weight no larger than in plane); Type-II forbidden everywhere 271; any hyperbolicity forbidden 317; hyperbolicity forbidden at 1.9–2.6 eV only 243. On the first set the same three restrictions give 208, 217 and 186.

The conclusion drawn is limited: Table 1 is not a least-squares optimum, fits with no Type-II window do about as well as Table 1, a fit with no window at 1.9–2.6 eV does better, and the best anisotropic optima keep Re εc > 0 near 1.0–1.4 eV.

**Claims affected.** C-01, D-01, D-02, D-03, C-05, E-01, E-02.

**What would close it.** Publish Ψ, Δ, residuals, bounds and the correlation matrix; show Ψ, Δ sensitivity to εc; add thicknesses, an oxide chosen for interference sensitivity, or polariton imaging.

## Topic 2: Window edges and figures of merit

**What the paper does.** Reads windows and Qmax, |R| from the best-fit curves (pp. 5–6); shows 95 % bands from the local covariance (SI S7).

**What standard practice requires.** Propagate the bands into window edges, Q and R [C-001 for the sensitivity issue; otherwise logic].

**Assessment.** Gap. The bands are drawn but not used. |R| is evaluated at a zero of its denominator.

**Claims affected.** D-01, D-02, E-01, E-02, E-05.

**What would close it.** Quote each edge and value with an interval; drop |R| at the crossing.

## Topic 3: Reflectance validation

**What the paper does.** FTIR from 0.1–0.5 eV (SI S4) and one 635 nm map (SI S8).

**What standard practice requires.** Same sample, stated uncertainty, a spectral range overlapping the fit (reviewer judgement, unverified).

**Assessment.** Gap. FTIR does not overlap the ellipsometry range and lies about 0.12 below the model. The 635 nm value is 0.35 against 0.44, on a flake drawn as 200 nm. The bare-substrate check (0.34 measured, 0.35 simulated) does not recompute: a 285–300 nm oxide on Si gives 0.13–0.19. Normal incidence cannot test εc.

**Claims affected.** C-08, C-09, D-03.

**What would close it.** A 0.73–2.6 eV reflectance spectrum of the 59 nm flake.

## Topic 4: Sample and replication

**What the paper does.** One flake by ellipsometry; AFM thickness and tilt (SI S3).

**What standard practice requires.** At least a second flake or thickness when an anisotropic inversion is weakly conditioned (reviewer judgement).

**Assessment.** Sound AFM characterization; gap in replication. Surface oxidation of the flake is not discussed.

**Claims affected.** D-03, D-04.

**What would close it.** Two or more flakes of different thickness fitted with one dielectric tensor.

## Topic 5: DFT and comparison with experiment

**What the paper does.** PBE+D3 with SOC, linear optics on a 15×15×9 mesh (p. 11).

**What standard practice requires.** State broadening and the intraband (Drude) treatment for a metal (reviewer judgement).

**Assessment.** Gap: neither is stated. Structure agrees with experiment (sound). Agreement with ellipsometry is qualitative at best.

**Claims affected.** B-03, B-05, C-03, D-04, E-03.

**What would close it.** Give the broadening and plasma tensors, and compute Ψ, Δ from DFT εab and εc.

## Topic 6: Consistency and availability

**What the paper does.** Table 1 and Table S1 are given; no data files or code.

**Assessment.** Table 1 reproduces Qmax = 2.81 and the 0.444 reflectance at 635 nm (sound). Gaps: no raw data; SiO2 285/287/288 nm; Drude Γ = 0.100 eV on both axes and ε∞ = 0.500 look fixed or bounded without saying so; the Fig. S6 caption assigns (B) and (C) opposite to the panels; p. 3 cites Fig. S1 for SOC splitting, but S1 is the Brillouin zone; reference [15] is the preprint of [23].

**Claims affected.** A-05, C-01.

**What would close it.** Deposit Ψ, Δ, reflectance data and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Raw data available | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 1, 6 |
| P-3 | Uncertainty on headline values | departs | E-01, E-02 |
| P-4 | Uncertainty propagated | departs | Topic 2 |
| P-5 | Calibration described | not enough detail to tell | Topic 3 |
| P-6 | Non-hyperbolic control model | departs | Topic 1; C-01 |
| P-7 | Protection against expectation | not applicable | single fit study |
| P-8 | Alternatives tested | departs | C-01, D-02 |
| P-9 | Processing described | departs | Topics 1, 6 |
| P-10 | Robust to fit choices | departs | Topic 1 |
| P-11 | Independent evidence | departs | D-03 |
| P-12 | Conclusions match results | departs | D-09, E-04 |
| P-13 | Values beyond benchmarks | departs | E-02 |
| P-14 | Consistent samples and values | departs | A-05, C-09 |
| P-15 | Derived numbers recompute | complies | Topic 6 |
| P-16 | Figures show what text says | departs | C-03, C-08 |
| P-17 | Independent samples stated | departs | Topic 4 |
| P-18 | Fit quality and correlations | departs | Topic 1 |
| P-19 | Sensitivity to εc shown | departs | Topic 1 |
| P-20 | Axis and stack justified | complies | A-03, A-04 |
| P-21 | Reflectance agrees, same sample | departs | Topic 3 |
| P-22 | DFT broadening stated | departs | Topic 5 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 changed four (C-03, C-05, C-08, E-06); see 07_verification.md.
