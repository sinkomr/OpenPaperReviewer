# Phase 5: Methods deep-dive

## Topic 1: Homodyne spin noise detection in two geometries

**What the paper does.** cw probe below the exciton, polarization-filtered (1/1000), mixed with an LO and detected by an APD, Fourier-transformed on a digitizer; spectra in shot-noise units (Sec. II, Fig. 2a). The same probe enters the same face in both geometries; only the detection side differs. Powers down to 7 W/cm2.

**What standard practice requires.** Background removal by a reference spectrum, normalization to shot noise described, non-perturbative conditions shown by power series [C-010], [C-009]; in homodyne detection the detected amplitude depends on the LO phase and the carrier's detuning [C-003].

**Assessment.** Sound in design: identical excitation for both geometries is a real strength, and low-power homodyne detection gives usable spectra at 7 W/cm2. Gap: the reference/background procedure, LO power, acquisition time, number of averages and the VPR (homodyne phase) setting in each geometry are not stated. The last matters for comparing amplitudes between geometries.

**Claims affected.** A-03, E-04, E-05.

**What would close it.** A methods paragraph stating background subtraction, normalization, averaging, and the homodyne phase used in each geometry, plus a control spectrum with the phase changed.

## Topic 2: Lineshape model and fitting

**What the paper does.** Five components (3 Voigt, 2 zero-frequency Lorentzians); σ fixed to σ0 = f0/√2 from the field series in all later fits; γ free; widths fixed between geometries in Sec. VII (Secs. III, IV, VII).

**What standard practice requires.** Justified number of components with a model comparison and residuals; parameter correlations; stated uncertainty method; sensitivity to fixed parameters (T-MODEL-FITTING items 1, 2, 4–7).

**Assessment.** Gap. No residuals, no single- vs double-hole comparison (B-02), no correlations, no uncertainty method (Table I values carry uncertainties of unstated origin), and the check with all parameters free is asserted (C-04). Because the hole lines, the two background Lorentzians and (in back-scattering) the weak h1 overlap, area and width trade-offs propagate into T2*, Table II and the σ comparison together. The authors' own caveat that h1/h2 are an effective description (Sec. VIII) is appropriate.

**Claims affected.** B-02, C-03, C-04, C-06, E-03, E-05.

**What would close it.** Residual plots, fit covariance or bootstrap uncertainties, and a table comparing constrained and free fits.

## Topic 3: Hyperfine model and derived localization

**What the paper does.** Eq. (1) for fL(B); Eq. (2) σ0 = f0/√2; Eq. (5) activated γ(T); Eq. (6) hydrogenic aloc with m = 0.2 m0; Eq. (7) HF width from aloc with A_Pb = 72 µeV (Secs. III, VI).

**What standard practice requires.** Model inside its stated regime [C-004]; constants traced to sources; model inputs propagated (P-18, P-44).

**Assessment.** Formulas are correctly reproduced from [28], [30] (C-003, C-004) and the numbers recompute. Gaps: δe τs ≈ 2–3.5, only marginally in the frozen-field regime; A_Pb = 72 µeV is not found in the sources opened ([3] gives about 100 µeV); masses, A and vc are not propagated; Ea interpreted as a binding energy although hopping within an impurity band is also allowed. Electron constants for σe are not given. The σ0 "dephasing rates" are not independent of f0 (D-07).

**Claims affected.** D-04, D-05, D-07, D-08.

**What would close it.** Source and convention of A; an uncertainty budget for σ from aloc; electron HF constants.

## Topic 4: Field and temperature calibration

**What the paper does.** Helmholtz coil, 2.5–20 mT; closed-cycle cryostat cold finger, 3.2–15 K; temperature series at 350 W/cm2 (Secs. II, VI).

**What standard practice requires.** Field calibration including residual/remanent field at the sample (T-SPIN-RESONANCE 1); thermometer location and laser heating checks (T-CRYOGENICS 1, 2, 7).

**Assessment.** Gap. No field calibration or offset check is described; the electron f0 (25 MHz) equals the effect of a 0.68 mT transverse residual field, so it is not separated from an offset (B-03, D-08). Hole offsets cannot be explained by a common residual field. The temperature series uses the highest probe power, at which hole T2* is already reduced by power (C-05), and the sample sits on glass on a cold finger; heating is not checked, which would bias Ea.

**Claims affected.** B-03, B-04, D-02, D-03, D-08.

**What would close it.** Spectra at ± B or a magnetometer reading at the sample position; the T series repeated at low power, or a spectroscopic temperature check.

## Topic 5: Absorption and the depth model

**What the paper does.** Eqs. (9)–(10) model absorption weighting; α not measured; cites a factor of 100 variation [40] (Sec. VII).

**What standard practice requires.** A measured α(Ep) for the sample (T-OPTICAL-SPECTROSCOPY 1) and accounting for detection-response differences (P-43).

**Assessment.** Gap. Without α, the depth inference is qualitative; the paper's own Eq. (10) implies at least about 45% absorption at the lower energy to reach the observed double ratio of 0.3 (E-04). "Vanishing transmission" at 1.624 eV coexists with the strongest forward SN (Fig. 4a), which the paper does not discuss (Q-9). The probe polarization relative to the crystal axes in a birefringent orthorhombic crystal (P-39) is not stated.

**Claims affected.** E-04, E-05.

**What would close it.** Transmission spectrum of the same crystal at the probe energies; face-reversal comparison.

## Topic 6: Samples, replication and comparison with other work

**What the paper does.** One crystal; compares with PL-based results on other crystals [4] and with SN on a gel-grown crystal [7] (Secs. I, VIII).

**What standard practice requires.** Number of samples; independent preparations; stated differences when comparing laboratories (T-REPRODUCIBILITY 1, 2, 5, 6).

**Assessment.** Gap. Everything rests on one crystal and, as far as stated, one cool-down; no ageing/surface history, which matters for a claim about near-surface electrons. Differences from [4] (30 µm crystal, 1.6 K, above-gap excitation) and [7] (different growth) are not used to discuss why results differ; the nuclear-field scales from SN and Hanle differ by factors of 3–14 (F-01).

**Claims affected.** E-05, F-01, C-08.

**What would close it.** A second crystal (or the same crystal from the other face) and a same-crystal Hanle/SN comparison.

## Topic 7: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data for the main results in a repository or a stated reason (C-AVAILABILITY 1, 2).

**Assessment.** Gap. Raw spectra and fit code would allow the fit-uniqueness questions (Topic 2) to be answered by readers.

**Claims affected.** none directly.

**What would close it.** Deposit raw spectra and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis reimplementable | departs | Topic 2, 7 |
| P-3 | Same value throughout | departs | B-06 (electron HF statement); E-01 (1–2 aloc) |
| P-4 | Derived numbers recompute | complies | B-08, D-04, D-05, E-01; except σe (D-08) |
| P-5 | Figures match text | complies | C-01, C-06 (non-monotonic point noted) |
| P-6 | Separate panels separate data | complies | Fig. 5(b) and Fig. 7(a) lowest T stated to be the same spectrum; Fig. 8 panels differ in noise |
| P-7 | Control where effect absent | not enough detail to tell | Topic 1 (reference spectrum not described) |
| P-8 | Alternatives tested by measurement | departs | C-02, D-02, E-04, E-05 |
| P-9 | Independent lines of evidence | departs | complies for D-06; departs for E-05 |
| P-10 | Conclusions match body | departs | D-07, E-05 (hypothesis in Sec. VII, finding in abstract) |
| P-11 | Processing steps described | departs | Topic 1 |
| P-12 | Robust to processing choices | departs | C-04 |
| P-13 | Number of samples stated | complies | one crystal (Topic 6) |
| P-14 | Effect sizes with uncertainties | departs | D-05, D-08 |
| P-15 | Analysis choices disclosed | complies | fixed σ and widths stated (Sec. III, VII) |
| P-16 | Scatter matches uncertainty | not enough detail to tell | C-06, C-07 (error bars missing) |
| P-17 | Uncertainties stated with method | departs | Table I (method unstated), Table II (none) |
| P-18 | Uncertainties propagated incl. model | departs | D-04, D-05 |
| P-19 | Calibration described | departs | Topic 4 |
| P-20 | Number of components justified | departs | B-02, Topic 2 |
| P-21 | Parameter correlations | departs | Topic 2 |
| P-22 | Residuals shown | departs | Topic 2 |
| P-23 | Added component tested | departs | B-02 |
| P-24 | Fixed parameters and sensitivity | departs | C-04, D-04 |
| P-25 | Fit uncertainty method | departs | Topic 2 |
| P-26 | Widths vs instrument resolution | not enough detail to tell | digitizer resolution not stated; widths 30–90 MHz likely well resolved |
| P-27 | Field calibration | departs | B-03, Topic 4 |
| P-28 | Linewidth definition consistent | complies | B-08 (Eq. 3 coefficients checked) |
| P-29 | Background at measurement frequency | not enough detail to tell | A-03 |
| P-30 | Noise floor stated | complies | spectra in shot-noise units |
| P-31 | Thermometer and calibration | departs | Topic 4 |
| P-32 | Sample vs sensor temperature under probe | departs | D-02, D-03 |
| P-33 | Settling time | not enough detail to tell | Topic 4 |
| P-34 | Number of samples, typical | departs | Topic 6 |
| P-35 | Independent preparations | departs | Topic 6 |
| P-36 | Sample history, ageing | departs | Topic 6 |
| P-37 | Comparison with other labs states differences | departs | F-01, Topic 6 |
| P-38 | Absorption coefficient known | departs | E-04, Topic 5 |
| P-39 | Polarization vs crystal axes | departs | Topic 5 |
| P-40 | Non-perturbative regime shown | departs | C-08, C-09 (holes nearly comply; electrons do not) |
| P-41 | Assignment by g over field range | complies | B-01 |
| P-42 | Reference spectrum / normalization | not enough detail to tell | Topic 1 |
| P-43 | Kerr vs Faraday / homodyne phase response | departs | E-04, E-05 |
| P-44 | HF model within validity | departs | Topic 3 (δe τs ≈ 2–3.5) |

## Effect on verdicts

No verdict changed.
