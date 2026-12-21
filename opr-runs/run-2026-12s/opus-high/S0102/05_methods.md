# Phase 5: Methods deep-dive

## Topic 1: ZF and LF µSR at a pulsed source, as used

**What the paper does.** ZF on Ba3HoRu2O9 (EMU) from 2 to 100 K at about 30 temperatures; LF scans 25–3000 G at 5, 10, 30, 50, 60 K; LF 2000 G temperature scan 2–60 K (Figs. 2a, 3a,b, 5–8). ZF only on Ba3GdRu2O9 (HIFI), 11 temperatures from 5 to 50 K (Figs. 2b, 3c,d). α from 20 G TF in the diamagnetic mode (p. 3). The instrument used for the LF data is not stated.

**What standard practice requires.** In a powder with static order, about 2/3 of the polarization dephases in the local field and 1/3 relaxes only through dynamics. A longitudinal field restores the polarization of a static distribution only when it is large compared with the static width. Fast fluctuations give exponential relaxation whose rate falls as fluctuations speed up. A pulsed source cannot resolve precession above a cutoff set by the pulse width (C-001). Volume fractions are usually measured with a weak transverse field.

**Assessment.** Gap, with sound parts. Sound: temperature coverage of the Ho ZF data is good; raw spectra are shown for each data set; α calibration is standard; the ZF asymmetry loss below 10 K (Ho) and 14.5 K (Gd) is a clean, model-independent result. Gaps: (a) the analysis never identifies which fitted component is the 1/3 tail, so static and dynamic readings of each component are not separated (B-02, D-02); (b) the LF range stops at 3000 G, comparable to the static field scale the paper itself calculates, so incomplete recovery of the asymmetry cannot be read as dynamics (C-13); the finite LF rates do show dynamics, but not anomalous ones (C-04); (c) the absence of precession is not compared with the ISIS cutoff, although the paper's calculated fields (10–70 MHz) lie beyond it (B-06, E-06); (d) no weak-TF volume-fraction measurement, which is the standard test of "coexisting static and fluctuating regions" (C-05); (e) no LF on the Gd compound, so the comparison of the two compounds rests on ZF only (F-01).

**Claims affected.** B-02, B-06, C-04, C-05, C-13, D-02, D-03, E-06, F-01, F-02.

**What would close it.** Weak-TF scans through both transitions on both compounds; LF to ≥ 1 T (HIFI) at 2–5 K; ZF at a continuous source (PSI GPS) below the ordering temperatures to resolve the precession.

## Topic 2: Sample preparation and characterization

**What the paper does.** One polycrystalline sample of each compound, made by solid-state reaction "as described in Ref. [21]" (p. 2).

**What standard practice requires.** Phase purity (XRD or neutron) of the measured samples, so that impurity phases can be excluded as sources of relaxation components.

**Assessment.** Gap. No characterization is shown or cited for the measured batches. A minority phase (for instance unreacted Ho2O3 or a Ru oxide) could contribute a component, and a second component is central to B-02 and B-03. The size of the effect cannot be judged.

**Claims affected.** A-01, B-02, B-03.

**What would close it.** Rietveld refinement of XRD on the same batch, with impurity fractions.

## Topic 3: Fitting models, background and parameter covariance

**What the paper does.** Two exponentials plus a background for Ho (Eq. 2), exponential plus Gaussian plus background for Gd (Eq. 3), in WiMDA. Backgrounds of 0.907 % (Ho ZF), 1.5 % (Ho LF scans), 2.4 % (Ho LF 2000 G) and 11 % (Gd). Amplitudes and rates are plotted with error bars in Figs. 3, 6–8. No χ², no comparison of models, no statement of which parameters were fixed or shared.

**What standard practice requires.** The same model family on both compounds when the lineshape is compared; a fixed or calibrated background; global or constrained fits, or reported parameter correlations, when amplitudes are read physically (P-9, P-11, P-28).

**Assessment.** Gap. The contrast "only exponential" (Ho) vs "Gaussian" (Gd) is a consequence of the models chosen (B-10, F-01). For Gd the background is twice the sample signal below TN and is degenerate with a slow Gaussian (A-03). For Ho the amplitudes trade between components with the total conserved in exactly the regime where two-exponential fits are degenerate. ZF and 25 G LF at 50 K give opposite splits (C-14). The paper says covariance does not matter, but its A1/A2 arguments depend on the amplitudes (C-15). The rate anomaly at 10 K survives any reasonable model, since it is visible in both rates and in the raw asymmetry.

**Claims affected.** A-03, B-10, C-14, C-15, D-02, D-03, E-01, E-02, F-01.

**What would close it.** Fit both compounds with both models; report χ² and correlation coefficients; refit with constrained rate ratios or a global fit; fix Abg from a calibration run.

## Topic 4: Redfield analysis

**What the paper does.** Eq. (4) fitted to λ2(H) at five temperatures with 7–8 field points each; Table I gives Hloc, τc and ν = 1/τc without uncertainties (p. 7, Fig. 7).

**What standard practice requires.** Fitted parameters that reproduce the plotted curve, with uncertainties; use of the Redfield form only in the fast-fluctuation regime γµHlocτc ≪ 1 (C-001, motional narrowing); enough fields on both sides of the knee.

**Assessment.** Gap. Eq. (4) with the Table I values gives λ(0) = 47–691 µs⁻¹ against plotted plateaus of 0.28–0.84 µs⁻¹ (calculation in C-08). The τc values match the knee positions, but the Hloc values do not match the plateaus. With the tabulated values the validity condition fails at 5 and 10 K (γµHlocτc = 2.7, 1.5). At 30–60 K the knee lies between the last two fields, so τc rests on the 3000 G point, where the amplitudes swap (Fig. 6c–e). A single τc per temperature fits the data, so the analysis gives no evidence of a distribution of timescales at a given temperature (C-10).

**Claims affected.** C-08, C-09, C-10, C-11, E-08, E-10.

**What would close it.** Report the fitted parameters with uncertainties and the γµ used; plot Eq. (4) with them; add fields between 1 and 10 kG; test a stretched-exponential or two-τ model against the single-τ model.

## Topic 5: Muon-site and dipolar-field calculation (MEOWN)

**What the paper does.** Electrostatic-potential site search with a machine-learned component [35]; two sites per compound; dipolar fields from neutron-refined moments for Ho (K1, K2) and from "saturation moments of Gd = 7.94 µB and Ru = 1.7 µB" for Gd (pp. 8–9, Fig. 9).

**What standard practice requires.** Stated input structures and magnetic structures; validation of the sites for the structure type against DFT+µ, which [35] itself calls the gold standard (C-004); comparison of calculated static fields with a measured static quantity.

**Assessment.** Gap. The code is not available, the inputs are not stated, and the only benchmark for these compounds in [35] is this paper (C-004). Contact hyperfine fields are omitted. The Ho moments are the 8.1 K refinement values, not saturation values (C-002). The Gd moment 7.94 µB is the effective, not the saturation (7 µB), moment, and the Gd magnetic structure is an unstated assumption: the Ho K1 vector, per C-004, while C-005 says no Gd structure is known. Fig. 9 does not show the stars at minima of the plotted surface, and pairs of panels look identical. The calculated fields are compared with a fluctuating-field amplitude (E-08) and with a nuclear-size Gaussian width (E-06), neither of which is the static quantity they predict. Sound: the site search is reported with coordinates and Wyckoff labels, which makes it checkable by anyone who repeats it with DFT+µ.

**Claims affected.** A-04, E-03, E-04, E-05, E-06, E-07, E-08, E-10.

**What would close it.** Publish input CIF/mCIF and outputs; DFT+µ cross-check; compare the fields with continuous-source precession frequencies.

## Topic 6: Consistency between µSR and the neutron results it relies on

**What the paper does.** Uses TN1, K1/K2 and the moments from [18] and [20]; places TN1 at 46 K from µSR (Abstract) and attributes decoupling up to 46 K to K1/K2 coexistence (p. 9).

**What standard practice requires.** Imported results applied within their regime; any disagreement between techniques acknowledged.

**Assessment.** Gap. (a) K2 coexists with K1 only below TN2 ([18], [20]; and p. 9 itself), yet the coexistence is invoked up to 46 K (E-09). (b) [18] reports static K1 order at 30 K with Ho ≈ 1.04 µB and Ru ≈ 0.82 µB. Scaling the paper's own dipolar fields gives ≈ 150–700 G static fields (calculation in B-09, sensitivity factor ≈ 2), which ISIS would see as a large fast-relaxing or lost fraction. The ZF data show full asymmetry and λ1 ≈ 1 µs⁻¹ between 12 and 46 K (Fig. 3a,b). The paper does not discuss the discrepancy. (c) TN1 = 46 K vs ≈ 50 K (A-05).

**Claims affected.** A-05, B-09, E-09, E-10, F-02.

**What would close it.** A discussion of why the µSR data show no static K1 fields between 10 and 46 K (dynamic on the µSR time scale? small volume? different sample?), backed by weak-TF data.

## Topic 7: Uncertainty, statistics and sample size

**What the paper does.** Error bars on fitted amplitudes and rates; none on Abg, A1/A2 (Fig. 4), Table I, site coordinates or dipolar fields. One sample per compound; "selected temperatures" in Figs. 2, 5, 8.

**What standard practice requires.** Uncertainties on derived quantities that conclusions use (P-3, P-4); one sample per compound is common in µSR and acceptable if stated.

**Assessment.** Gap for derived quantities, sound for the primary fits. The ratio argument (E-01, E-02) and the Redfield comparison (E-08) use quantities without uncertainties. The scatter of A1, A2 in Figs. 3a, 6e, 8b exceeds the plotted error bars in places (e.g. 43–46 K; 52–60 K), consistent with fit degeneracy (P-23). The 46 K anomaly is a single point (B-09).

**Claims affected.** B-09, C-08, C-09, E-01, E-02, E-08.

**What would close it.** Propagated uncertainties; repeat measurements at 40–50 K.

## Topic 8: Availability of data and code

**What the paper does.** No data statement; the MEOWN code is "protected by a copyright agreement" ([35]).

**What standard practice requires.** Data for the main results in a repository or the facility archive with an identifier; code or an equivalent description (C-AVAILABILITY).

**Assessment.** Gap. ISIS data are normally archived and released after an embargo, and the proposal numbers are given (p. 11), but no DOI is cited. The site calculation cannot be repeated.

**Claims affected.** E-03, E-04, E-05, E-10.

**What would close it.** Cite the ISIS data DOIs for RB2510553 and XB2590019; deposit the fit files; release the MEOWN inputs and outputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | µSR data availability | departs | Topic 8 |
| P-2 | Fitting and MEOWN reproducibility | departs | Topics 3, 5, 8; A-04 |
| P-3 | Uncertainties on reported quantities | departs | Topic 7; C-08 |
| P-4 | Uncertainty propagation to derived values | departs | Topic 7; E-01 |
| P-5 | Calibration (α, background, resolution) | not enough detail to tell | Topic 1, 3; A-02, A-03 |
| P-6 | Gd as a control analysed alike | departs | Topic 3; B-10, F-01 |
| P-7 | Blinding or pre-set analysis | not enough detail to tell | not stated; noted only |
| P-8 | Ordinary alternatives tested by measurement | departs | B-02, B-03, C-05, C-06, F-03 |
| P-9 | Processing steps described | departs | Topic 3 |
| P-10 | Raw spectra shown | complies | Figs. 2, 5, 8; Topic 1 |
| P-11 | Robustness to fit model | departs | Topic 3; C-14 |
| P-12 | Claim strength vs evidence | departs | F-02, F-05, F-06 |
| P-13 | Independent second technique | departs | B-09, F-02 (neutron imported, not independent test of µSR inferences) |
| P-14 | Conclusions match body | departs | F-01, F-04, F-11; B-06 (Conclusion) |
| P-15 | Values beyond limits / inconsistent | departs | C-08, E-06 |
| P-16 | Consistent values and samples | departs | A-05, E-02, E-05, E-09 |
| P-17 | Derived numbers recomputable | departs | C-08 (ν = 1/τc complies) |
| P-18 | Figures match text | departs | C-01; Q-20 figure numbering; Fig. 2a duplicate "2 K" label |
| P-19 | Separate panels show different data | not enough detail to tell | Fig. 9 (b)/(c), (e)/(f) look identical; Topic 5 |
| P-20 | Number of samples stated | complies | one per compound, p. 2; Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | B-09, E-01 |
| P-22 | Selection of temperatures shown | not enough detail to tell | Figs. 2, 5, 8 "selected"; D-05 |
| P-23 | Scatter vs error bars | departs | Topic 7; C-14 |
| P-24 | Identification of the 1/3 tail | departs | Topic 1; D-02, C-05 |
| P-25 | LF ≫ static width before inferring dynamics | departs | C-04, C-13 |
| P-26 | Pulsed-source frequency cutoff considered | departs | B-06, E-06 |
| P-27 | Redfield validity and reproduction of rates | departs | Topic 4; C-08, C-10 |
| P-28 | Uniqueness of multi-component fits | departs | Topic 3 |
| P-29 | Muon-site validation and inputs | departs | Topic 5 |
| P-30 | Static fields compared with static quantity | departs | E-06, E-08 |

## Effect on verdicts

No verdict changed.
