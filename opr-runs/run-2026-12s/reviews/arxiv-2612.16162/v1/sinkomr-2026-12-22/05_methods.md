# Phase 5: Methods deep-dive

## Topic 1: Samples

**What the paper does.** Four low-cis polybutadienes from three suppliers, Mn 0.45k–3.3M, microstructure and Tg in Table I (p.2).

**What standard practice requires.** A series meant to isolate Mn holds microstructure, end groups and preparation fixed, or tests them.

**Assessment.** Gap. Vinyl content runs 8–15 %, trans 40–51 %; end groups are not stated; the 3.3M sample is from an unnamed commercial source; the short samples are liquid or viscous in plastic cells. Table I itself is a strength: composition and Tg are given.

**Claims affected.** C-01, C-02, D-05.

**What would close it.** Matched-microstructure samples at more Mn values; end-group and NMR characterization.

## Topic 2: μSR measurement and raw fits

**What the paper does.** ZF/LF (0–20 Oe) and weak-TF spectra at two facilities; Eq. 12 with one Kubo–Toyabe term, a constant and a radical exponential; global fit over fields per temperature (p.4). One spectrum set is shown (Fig. 2).

**What standard practice requires.** Field decoupling to separate static and dynamic relaxation [C-006]; goodness of fit; asymmetry accounted for.

**Assessment.** Sound: LF series with a TF cross-check, background and yield stated (A-01). Gap: the Ad dip (A-05); no χ²; the facility for each data set is not given; Sec. II says TF ≈ 20 Oe and Sec. IV 20–30 Oe; Fig. 2 uses 30 Oe, within the Sec. IV range.

**Claims affected.** A-05, B-01, C-01.

**What would close it.** χ² per fit, TF data against temperature, facility labels.

## Topic 3: Effective-parameter model and its fits

**What the paper does.** Eqs. 5–11 applied to Λeff(T) (upper rows of Table III) and νeff(T) (lower rows).

**What standard practice requires.** Validated model [C-002], parameters with uncertainties that regenerate the curves.

**Assessment.** Gap. This review evaluated the printed equations with the printed parameters, taking ν in μs⁻¹.

1. Upper rows reproduce Fig. 3b's dashed curves (for example 1.9k at 150 K: 0.29 against about 0.32; 32.5k at 125 K: 0.63 against about 0.61). This fixes the unit reading.
2. Lower rows do not reproduce Fig. 3c:

| Sample | Computed νeff at 100 / 150 / 175 / 200 K (MHz) | Dashed curve, read (MHz) at 100 / 150 / 175 / 200 K |
|---|---|---|
| 3.3M | 0.000 / 0.002 / 0.029 / 0.20 | 0.24 / 0.14 / 0.15 / 0.27 |
| 33k | 0.000 / 0.031 / 0.063 / 0.012 | 0.27 / 0.42 / 0.39 / 0.31 |
| 2k | 0.000 / 0.026 / 0.30 / 1.00 | 0.37 / 0.45 / 0.89 / 1.11 |
| 0.5k | 0.000 / 0.054 / 0.36 / 0.39 | 0.38 / 0.62 / 0.72 / 0.73 |

(Reading uncertainty about ±0.03 MHz.) The m = 0 rate is ν0 = 10¹² exp(−E0/kT + Ed²/2k²T²) s⁻¹; at 100 K with E0 = 0.065, Ed = 0.022 eV this is 1.4×10¹⁰ s⁻¹ = 1.4×10⁴ μs⁻¹, so 2Λp²ν/(2Λp² + ν²) ≈ 2Λp²/ν = 3×10⁻⁵ MHz for Λp = 0.487 MHz. Using Λ in angular units changes this by less than the factor of thousands needed.

3. Fig. 5 draws ν0 as a plain Arrhenius line with E0 (about 5×10⁹ s⁻¹ at 143 K), without the Ed² term of Eq. 10.
4. Weights: a refit of Eq. 8 to Fig. 3b points digitized from a 400 dpi crop (approximate errors), E energy held in 0.10–0.135 eV, other parameters free, gives χ² at ΦE = 0, 0.25, 0.5, 0.75, 1:

| Sample (points) | χ² | Table III ΦE |
|---|---|---|
| 3.3M (10) | 67, 52, 39, 10, 78 | 0.42 |
| 33k (8) | 88, 78, 77, 77, 80 | 0.92 |
| 2k (7) | 40, 30, 27, 27, 145 | 0.04 |
| 0.5k (9) | 106, 106, 106, 198, 473 | 0.0015 |

For three samples a wide range of ΦE fits equally well. χ² is large because the model misses the abrupt drop (for example 0.45k at 200 K: data 0.03, curve about 0.2 MHz); the absolute values depend on the digitized errors.

**Claims affected.** B-02, E-01, E-02, E-05, E-07.

**What would close it.** Fitting code, covariance matrices, simulation test with Lorentzian multi-mode input.

## Topic 4: Static width and Mn scaling

**What the paper does.** Λ from fit plateaus (Fig. 4a), Eq. 14 second-moment argument, Eq. 18 power law.

**What standard practice requires.** A measured plateau and a second-moment sum from stated coordinates [C-007].

**Assessment.** Gap: no data below 90 K although 50 K is stated as the lower limit; Fig. 4a error bars (±0.09–0.16) are much larger than the point errors in Fig. 3b and unexplained; Λintra has no derivation (C-04). Refit of Eq. 18: β = 0.070±0.017 with all four points (agrees with the paper), 0.005±0.05 without 3.3M (fitted with ln c free; an earlier value of 0.02 came from a bound on c).

**Claims affected.** C-01 to C-06.

**What would close it.** Data to 20–50 K; calculation from coordinates.

## Topic 5: Thermal analysis and scaling

**What the paper does.** DSC Tg, Fox–Flory fits (Eqs. 15–17).

**What standard practice requires.** Heating rate, Tg definition and uncertainty.

**Assessment.** The fits are arithmetically sound (D-03, D-04, C-07); DSC conditions are not stated.

**Claims affected.** D-02, D-03.

**What would close it.** DSC protocol and uncertainties.

## Topic 6: Consistency with other probes and availability

**What the paper does.** Compares E energy with literature [6]; no comparison of JG energies or times with dielectric or neutron data; no data or code statement.

**What standard practice requires.** Comparison with independent probes [C-003]; data availability.

**Assessment.** Gap. The JG assignment would be tested by published β-relaxation data on 1,4-PB.

**Claims affected.** B-03, E-04, F-01.

**What would close it.** Relaxation-map overlay; deposited spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | E-02; Topic 3 |
| P-3 | Uncertainties stated | departs | Table III; Topic 3 |
| P-4 | Uncertainty propagation | departs | C-06; Topic 4 |
| P-5 | Control without effect | departs | E-08, B-04 |
| P-6 | Alternatives measured | departs | C-02, D-05 |
| P-7 | Processing described | not enough detail to tell | Topic 2 |
| P-8 | Robustness to fit choices | departs | E-05; Topic 3 |
| P-9 | Evidence for tier-3 claims | departs | C-02, E-04 |
| P-10 | Abstract matches results | departs | C-02, E-04, E-06 |
| P-11 | Consistent values | departs | E-06, E-05; Topic 2 |
| P-12 | Recomputable numbers | complies | A-01, C-07, D-03, D-04; exceptions C-03, E-02 |
| P-13 | Figures match text | departs | E-02 |
| P-14 | Sample number for trends | departs | C-01, C-06 |
| P-15 | Scatter and fit quality | departs | B-01; Topic 3 |
| P-16 | Field-dependence test with χ² | not enough detail to tell | Topic 2 |
| P-17 | Second-moment calculation | departs | C-04; Topic 4 |
| P-18 | Model validated for this use | departs | B-02 |
| P-19 | Parameters match curves | departs | E-02 (lower rows); upper rows comply |

## Effect on verdicts

No verdict changed.
