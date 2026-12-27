# Phase 5: Methods deep-dive

## Topic 1: Sample identity and characterization

**What the paper does.** One CVT crystal "from the same growth batch" as [15]; Co ≈ 28% from EDS of other crystals in that batch (p. 5). No XRD, EDS, dimensions, mass, thickness, orientation or photographs of the measured crystal.

**What standard practice requires.** Composition and phase checks on the measured specimen, its dimensions and orientation, and a statement of single-grain character where anisotropy matters (P-24, P-27). [15] reports that the 28% batch has "a large degree of stacking disorder" [C-001].

**Assessment.** Gap. For the parameter values (C-03, C-04) batch-level composition is adequate. For the headline interpretation of the second mode (F-01) the unknown homogeneity, stacking and grain structure of this particular crystal leave the main ordinary alternatives open, and the unknown thickness prevents any eddy-current estimate (F-06).

**Claims affected.** A-01, F-01, F-06, G-01.

**What would close it.** Dimensions and mass; Laue or XRD orientation of the measured crystal; EDS maps over its surface.

## Topic 2: Broadband FMR on a bulk metallic crystal

**What the paper does.** NanOsc cryo-FMR, two-port CPW, sample on the signal line, in-plane field swept down from saturation in 3 Oe steps, 2-17 GHz, constant (unstated) power, 490 Hz modulation of unstated amplitude, lock-in dP/dH (pp. 5, 7). Eq. 3 is the thin-film in-plane Kittel relation.

**What standard practice requires.** Stated microwave power and modulation amplitude with a check for saturation and modulation broadening (P-20); a field calibration or g standard for quoted g (P-5); for a conducting bulk crystal, awareness of skin depth and eddy-current damping [C-005], and of non-uniform demagnetizing fields in a non-ellipsoidal sample (P-25).

**Assessment.** Sound for detecting resonances and their frequency dependence. Gap for absolute parameters: no calibration, no power/modulation checks, and the thin-film Kittel form is applied to a crystal whose aspect ratio is not given. In a bulk metal the CPW field penetrates ≈ 0.5 µm [C-005], so the measured response may be weighted toward the surface.

**Claims affected.** C-03, C-04, D-05, D-06, F-01, F-06.

**What would close it.** Sample dimensions; modulation amplitude relative to ΔH; a reference sample (e.g. a Permalloy film) measured on the same CPW to check field calibration and the eddy-current/radiative baseline.

## Topic 3: Lineshape fitting and the number of components

**What the paper does.** Eq. 2 (symmetric + antisymmetric Lorentzian derivative + linear background) per spectrum (p. 8). Below T*, each feature is fitted separately in its own field window; window edges shifted by ±200 Oe to estimate a systematic error, said to be added in Fig. 4(b,c) (p. 11).

**What standard practice requires.** A joint model for overlapping lines, residuals, and a justified number of components (P-31, P-32); error bars shown where stated (P-33). The mixed symmetric/antisymmetric Lorentzian is the usual stand-in for a Dysonian lineshape in a conductor (P-21).

**Assessment.** Sound for single-line spectra at 200-350 K (Fig. 2(b) fits well). Gap below T*: separate-window fits cannot separate overlapping lines, the third feature near 2500-3000 Oe at 50 K is left unfitted (E-03), and the stated error bars are not visible in Fig. 4(b,c). The paper is candid that linewidths below T* are not constrained (p. 13, Fig. S5(b)), which the abstract does not reflect (E-08).

**Claims affected.** E-03, E-04, E-07, E-08.

**What would close it.** A global multi-Lorentzian fit with residuals and a model-comparison criterion; error bars plotted.

## Topic 4: Kittel and linewidth analysis with correlated parameters

**What the paper does.** Fits f(Hr) to Eq. 3 with g and 4πMeff free at each temperature from 200 to 350 K; α from the ΔH(f) slope using the fitted g; KU from 4πMs and 4πMeff (pp. 8, 13-16). Frequencies included per temperature not stated; Fig. 2(d) uses 3-13 GHz though spectra to 17 GHz exist.

**What standard practice requires.** Joint uncertainty or correlation of g and Meff, a test of fitting-range dependence, and propagated uncertainties for derived α and KU (P-4, P-22) [C-003].

**Assessment.** Gap, and the one with the widest reach. At 200-275 K the data sit in the regime Hr ≪ Meff in which [C-003] shows g and Meff cannot be separated. The paper flags the correlation, but still reports the individual trends (g → 1.8, 4πMeff → 17 kOe, KU → −2.5×10⁶ erg/cm³, α → 0.096). Recomputation shows the well-determined combination g²·Meff rises smoothly and robustly, the sign of KU is robust, but the magnitude of KU and about half of the α decrease depend on the poorly determined g. α and KU carry no propagated uncertainty. This one processing choice affects D-03 to D-08 together.

**Claims affected.** C-05, D-03, D-04, D-05, D-06, D-08, F-03, G-01.

**What would close it.** Refit with g fixed (e.g. at the 300 K value) and report Meff, α and KU with propagated uncertainties; report the ΔH-f slope directly; add out-of-plane FMR at a few temperatures.

## Topic 5: Static magnetization and its use

**What the paper does.** In-plane VSM M(T) at 200 and 1000 Oe on cooling (4 K/min) and in-plane M(H) to ±15 kOe at 50-350 K (Fig. 1(b), S1). Ms converted to 4πMs in kOe (Fig. S2(a)) without stating density or volume; uncertainty "±0.0006 kOe".

**What standard practice requires.** Normalization stated with its uncertainty (P-24); H ∥ c data when anisotropy is discussed; demagnetizing correction where internal field matters (P-25).

**Assessment.** Sound for TC and for the absence of a pronounced in-plane M(T) anomaly. Gap for KU: the Ms uncertainty (dominated by mass and density, not fit noise) is understated by orders of magnitude, and no hard-axis magnetization is given, although it would test the FMR-derived anisotropy directly. The "no anomaly" argument rests on one orientation and low field.

**Claims affected.** B-01, D-06, D-07, E-09, E-10.

**What would close it.** H ∥ c M(H) at 50-300 K on the same crystal; stated mass, density and their uncertainty.

## Topic 6: Replication and controls

**What the paper does.** One crystal, one mounting, one field orientation; "reproducibly observed over multiple thermal cycles" without data (p. 10).

**What standard practice requires.** A second sample or remounting for an unexpected spectral feature, and controls that would distinguish intrinsic from geometric or inhomogeneity origins (P-6, P-7, P-17).

**Assessment.** Gap. Thermal cycling tests stability, not origin.

**Claims affected.** E-05, F-01, F-06, G-01.

**What would close it.** A second crystal (ideally of different thickness), angle-dependent FMR, and overlaid repeat spectra.

## Topic 7: Internal consistency of reported values

**What the paper does.** Values repeated across text, figures and SI.

**What standard practice requires.** One value and unit per quantity (P-13).

**Assessment.** Several small inconsistencies, none affecting a conclusion: 4πMeff "2.7 ± 0.3 Oe ... 17 ± 3 Oe" (p. 15) vs kOe in Fig. 5(c) and S2; α(200 K) 0.096 (text) vs ≈ 0.091 (Fig. 5(b)); S5 caption separation "750 Oe at 12 GHz to 1800 Oe at 17.5 GHz" vs plotted ≈ 860-1400 Oe at 13-17 GHz; single-mode ΔH at 300 K ≈ 1480 Oe in Fig. 4(c) (14 GHz) vs ≈ 1150-1200 Oe at 13-14 GHz from Fig. 2(d); "Plot given in ... SI Fig. S4" for the ΔH-f fit, which is Fig. 2(d) (S4 shows ΔH0 vs T); Fig. 3(b) first axis tick "200"; Fig. 4 caption omits the frequency; "room temperature" (Fig. 2 caption) vs 300 K in the panels.

**Claims affected.** D-05, D-08, E-07; otherwise Cosmetic.

**What would close it.** Corrections in a revised version.

## Topic 8: Data availability

**What the paper does.** No data or code statement; no raw data or fit tables.

**What standard practice requires.** A repository for the data behind main figures (P-1).

**Assessment.** Gap; it prevents a reader from re-running the fits of Topic 4.

**Claims affected.** none directly.

**What would close it.** Deposit spectra and fit results.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 8 |
| P-2 | Analysis described to repeat | departs | Topic 4; D-03 |
| P-3 | Uncertainties on quantities | departs | C-04; D-06; Topic 4 |
| P-4 | Uncertainty propagated to α, KU | departs | D-06; D-08; Topic 4 |
| P-5 | Field/frequency calibration | not enough detail to tell | C-03; Topic 2 |
| P-6 | Control for sample/mounting artefact | departs | F-01; Topic 6 |
| P-7 | Alternatives for second mode tested | departs | F-01; Topic 6 |
| P-8 | Processing creates features? | complies | E-01 (raw spectra in S3) |
| P-9 | Raw spectra shown | complies | E-01; Figs. 3(b), S3 |
| P-10 | Independent technique for crossover | departs | E-09; F-01; Topic 5 |
| P-11 | Abstract matches body | departs | E-04; E-08 |
| P-12 | Values beyond limits acknowledged | departs | D-03 (g = 1.8) |
| P-13 | Same value and units throughout | departs | Topic 7 |
| P-14 | Derived numbers recomputable | complies | C-04; D-06 |
| P-15 | Figures show what text says | departs | E-07; Topic 7 |
| P-16 | Separate panels are separate data | complies | Fig. 3(a)/S3 stated as the same data; Fig. 2 vs 4 differ (Topic 7) |
| P-17 | Number of samples, replication | departs | E-05; Topic 6 |
| P-18 | Analysis choices disclosed | departs | C-04 (14-17 GHz excluded) |
| P-19 | Scatter vs error bars | not enough detail to tell | D-08 |
| P-20 | Power and modulation stated | departs | Topic 2 |
| P-21 | Lineshape and ΔH definition | complies | C-04; Topic 3 |
| P-22 | Kittel range, g/Meff separation | departs | D-03; D-05; Topic 4 |
| P-23 | Extrinsic damping separated | departs | C-04; D-08; F-06 |
| P-24 | Dimensions, normalization | departs | D-06; Topics 1, 5 |
| P-25 | Shape and demagnetizing effects | departs | D-05; Topic 2 |
| P-26 | TC definition and field | complies | B-01 |
| P-27 | Measured crystal characterized | departs | A-01; Topic 1 |
| P-28 | Residue or minority phases | not enough detail to tell | Topic 1 |
| P-29 | Transition vs crossover, bulk signature | departs | E-10; F-01 |
| P-30 | Onset width intrinsic? | not enough detail to tell | E-01 |
| P-31 | Number of components justified | departs | E-03; Topic 3 |
| P-32 | Residuals shown | departs | C-02; E-03 |
| P-33 | How fit uncertainties obtained | departs | E-07; Topic 3 |
| P-34 | Like-for-like damping comparison | departs | F-04; F-06 |

## Effect on verdicts

No verdict changed.
