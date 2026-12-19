# Phase 5: Methods deep-dive

## Topic 1: Fit model and identifiability of the two components

**What the paper does.** Ho ZF and LF spectra are fitted with two exponentials plus a fixed background (Eq. 2, p. 3); Gd with an exponential plus a Gaussian (Eq. 3, p. 4). Parameters are plotted against T and H (Figs. 3, 6, 7, 8) with error bars; Fig. 4 plots A1/A2.

**What standard practice requires.** Components are justified by a physical model (sites, static and dynamic fractions); amplitudes of components with similar rates are tied or tested for covariance; goodness of fit is reported (P-24, unverified judgement C-003, C-004).

**Assessment.** Gap. The Ho fits describe the spectra (Fig. 2a), but A1 and A2 swap while their sum stays constant (Fig. 3a at 20–46 K, Fig. 8b, Fig. 6 at 30–60 K), with error bars of up to ±4; the paper acknowledges the covariance (p. 8) but shows no constrained fit, χ² or covariance matrix. Fixed backgrounds (0.907, 1.5, 2.4 % for Ho; 11 % for Gd) differ by data set without a stated reason.

**Claims affected.** B-01, B-02, B-07, B-08, C-06, D-03.

**What would close it.** Fits with shared or constrained site fractions above the transition, covariance matrices, and χ² per data set.

## Topic 2: Two instruments, two backgrounds, one comparison

**What the paper does.** Ho on EMU, ZF 2–100 K, LF; Gd on HIFI, ZF 5–50 K only; α = 0.984 and 1.256; Abg 0.9 % vs 11 % (pp. 2–4).

**What standard practice requires.** A comparison of two compounds uses the same protocol, or shows that instrument and holder effects are small, since background and α enter the fitted amplitudes (P-5, P-6).

**Assessment.** Gap. The Gd sample signal at 5 K is ≈ 5 % on an 11 % constant background (Fig. 2b), so ≈ 70 % of the sample amplitude is lost and the constant 11 % background exceeds the remaining sample signal; the Ho fits have a background of under 1 % of the 22 % full asymmetry. The Ho–Gd differences in line shape (F-02) cannot be separated from these differences. No Gd LF data exist.

**Claims affected.** D-01, D-03, F-02.

**What would close it.** The same protocol (ZF and LF, same instrument) on both compounds.

## Topic 3: Time resolution, missing fraction and LF field range

**What the paper does.** No oscillations; the sample asymmetry falls by ≈ 80 % (Ho) and ≈ 70 % (Gd) on cooling (Figs. 2, 3); LF up to 3000 G (Figs. 5–7) and 2000 G (Fig. 8).

**What standard practice requires.** At a pulsed source, fast precession and fast relaxation fall outside the time window, so the missing fraction is accounted for, and decoupling is interpreted against the field range (P-26, P-27, unverified judgement C-003, C-004).

**Assessment.** Gap. The paper mentions the time resolution possibility once (p. 4) and does not use it when interpreting incomplete decoupling (C-02) or the Gaussian width (D-01, E-03). The Ho fields (0.8–1.7 kG, i.e. 10–23 MHz) and Gd fields (3–5 kG, 44–69 MHz) are both near or above what a pulsed source resolves. The sample-fraction is not measured by wTF.

**Claims affected.** B-05, C-02, D-01, E-03, F-01.

**What would close it.** wTF measurements for the magnetic volume fraction; continuous-source or high-field ZF; LF to higher field.

## Topic 4: Redfield analysis

**What the paper does.** Eq. 4 fitted to λ2(H) at five temperatures; λ1 not fitted; Table I without uncertainties (p. 7).

**What standard practice requires.** Fit parameters with uncertainties, with a model that matches the stated assumptions (single correlation time, exponential relaxation), plus a check that amplitude and units are consistent (P-3, P-4, P-15, P-25).

**Assessment.** Gap, with an inconsistency. Eq. 4 with Table I values gives zero-field rates 47–690 µs⁻¹ against 0.27–0.85 µs⁻¹ in Fig. 7 (C-03); the decoupling scale 1/(γµτc) is compatible with the curve shapes. The 50 and 60 K fits are set by the last point only.

**Claims affected.** C-03, C-04, C-05, E-04, E-05.

**What would close it.** The fit table with uncertainties and units; global fits to both components.

## Topic 5: Muon-site and dipolar-field calculation

**What the paper does.** MEOWN [35]; 80³ grid; sites and fields for K1 and K2 (Ho) and a Gd structure not described in the paper (pp. 9–10, Fig. 9).

**What standard practice requires.** Site predictions are validated against measurements independent of the case studied, report site energies and distances, and compare field distributions, not one number per site (P-28, P-29; C-001).

**Assessment.** Gap. The Ho input moments match Table 1 of [18] at 8.1 K (C-002). The method's own benchmark for these two compounds cites this paper (C-001), the code is not available, there are no site energies, and no distribution is computed. The Gd structure (propagation vector k1 = (0.5, 0, 0) and moments 7.94 and 1.7 µB per C-001) is not given in the paper, and 7.94 µB is the effective paramagnetic moment, not the saturation moment gJ·J = 7 µB (standard physics).

**Claims affected.** E-02, E-03, E-04, E-05, F-05.

**What would close it.** Site energies, distances, DFT+µ cross-check, the Gd structure, and a full powder-averaged field distribution.

## Topic 6: Sample characterization, uncertainties and statistics

**What the paper does.** One polycrystalline sample per compound; no characterization shown; fit errors plotted; Table I without errors (pp. 2–7).

**What standard practice requires.** Phase purity and a bulk transition check on the measured sample; uncertainties on every tabulated fit parameter (P-3, P-20–P-23).

**Assessment.** Gap (modest). Transition temperatures are taken from earlier papers; the Ho TN1 of 46 K has no source (A-01). The point-to-point scatter in Fig. 3a at 43–46 K and in Fig. 6e is larger than the error bars imply (single-point excursions of ≈ 5–7 % in A1, A2).

**Claims affected.** A-01, B-06, C-04.

**What would close it.** Bulk data and a diffraction pattern of the measured sample; tabulated errors.

## Topic 7: Availability of data and code

**What the paper does.** No data or code availability statement; beamtime proposals [47], [48] are cited by title; MEOWN is under a "copyright agreement" [35].

**What standard practice requires.** A repository or stated reason (P-1, P-2; FAIR principles, not opened).

**Assessment.** Gap. The µSR data cannot be reanalysed and the calculation cannot be rerun from what is given.

**Claims affected.** E-02, C-03, B-07.

**What would close it.** Deposit the raw muon histograms (ISIS data are normally archived) and release the code and inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or repeatable analysis | departs | Topics 1, 4, 5, 7 |
| P-3 | Uncertainty stated | departs | Topics 4, 6; C-03 |
| P-4 | Uncertainty propagated | departs | Topic 4; E-04 |
| P-5 | Calibration described | complies | Topic 2 (α given; method stated) |
| P-6 | Control comparison | departs | Topic 2; D-01, F-02 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 1 |
| P-8 | Alternatives tested | departs | B-02, C-02, E-05, F-01, F-03 |
| P-9 | Processing steps described | not enough detail to tell | Topic 1 |
| P-10 | Unprocessed data shown | complies | Figs. 2, 5, 8 show spectra |
| P-11 | Robustness to processing choices | departs | Topic 1; C-06 |
| P-12 | Evidence vs size of claim | departs | B-08, F-01, F-02, F-03 |
| P-13 | Independent lines of evidence | departs | B-06, C-05, E-05, F-02 |
| P-14 | Conclusions no stronger than results | departs | F-01, F-02, F-04 |
| P-15 | Values beyond limits | departs | C-03, E-03, E-04 |
| P-16 | Same values everywhere | departs | A-01 (46 K vs ~50 K); figure numbering |
| P-17 | Numbers recomputable | departs | B-03, C-03 |
| P-18 | Figures show what text says | departs | B-06, C-01, D-03 |
| P-19 | Separate measurements, separate data | complies | Fig. 3a vs Fig. 8b show different values; no duplicated traces found |
| P-20 | Sample size, unit of replication | departs | Topic 6 (one sample each) |
| P-21 | Effect sizes with uncertainties | departs | Topic 4 |
| P-22 | Analysis choices disclosed | departs | Topic 1 (Abg, fit ranges) |
| P-23 | Scatter fits measurement | departs | Topic 6 |
| P-24 | Fit function identifiable | departs | B-02, C-06 |
| P-25 | Field scale vs fitted rates | departs | C-03, D-01, E-03 |
| P-26 | LF decoupling vs field range | departs | C-02 |
| P-27 | Time window, missing fraction | departs | Topic 3 |
| P-28 | Muon-site method validated independently | departs | E-02, E-05 |
| P-29 | Moments and structures from neutron work | departs | E-03 (Gd), E-04 (8.1 K values) |

## Effect on verdicts

No verdict changed.
