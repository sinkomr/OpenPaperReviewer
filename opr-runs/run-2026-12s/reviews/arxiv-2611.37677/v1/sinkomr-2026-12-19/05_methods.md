# Phase 5: Methods deep-dive

## Topic 1: Magneto-photoluminescence measurement

**What the paper does.** 4 K, B up to 9 T along growth, 785 nm linearly polarized CW excitation, back-scattering, 300 mm monochromator, Peltier-cooled InGaAs photomultiplier; sigma+ and sigma- obtained with a fixed circular analyser and reversal of B (Sec. II, p. 2-3). Spectra are shown for 19 field and polarization settings (Fig. 6a-c) and 13 in Fig. 2.

**What standard practice requires.** Excitation power and spot size (so the number of dots probed and the filling regime are known), a power dependence to separate shells from multi-exciton emission, and a calibration of the polarization optics. Power-dependent identification of shells is the practice in magneto-PL shell studies such as Raymond et al. (C-006, not opened: unverified judgement).

**Assessment.** Gap. The measurement is standard and clearly described, but the excitation power and spot size are not given, no power dependence supports the identification of the band 36-39 meV above the GS as ES emission (the paper itself discusses multi-carrier configurations, p. 6 and 8), and no analyser calibration is stated.

**Claims affected.** A-01, A-05, D-01, D-04.

**What would close it.** Power-dependent spectra at 0 T and one high field; spot size and power density; the residual linear polarization of the analyser.

## Topic 2: Spectral decomposition (data processing)

**What the paper does.** One Gaussian for the GS and three for the ES with a common linewidth, free energies and amplitudes, plus two line shapes for the GaSb and P3 tails and a constant background (Sec. III A, p. 3). Fits are shown in Fig. 2 and the fitted component energies in Fig. 6d-f.

**What standard practice requires.** A stated criterion for the number of components, residuals, parameter uncertainties, and a demonstration that the features used survive a change of fit model (C-008, Hogg et al., opened in full in Phase 7: it supports reporting uncertainties of best-fit parameters (its Sec. 4) and considering alternative models, but gives no criterion for the number of spectral components and says that model comparison is beyond its scope; the criterion is therefore a judgement of this review, not of the source).

**Assessment.** Gap. At 6-9 T the components are smooth. Below about 4 T the fitted bands in A and C show jumps and exchanges, with a common linewidth for a broad unresolved envelope; no uncertainties, residuals or alternative fits are shown, and "Two ES components were insufficient" is not shown. Unprocessed spectra are shown next to the fits (Fig. 6a-c and Fig. 2), which is sound practice.

**Claims affected.** A-03, D-01, D-02, D-03.

**What would close it.** Component energies with uncertainties from a covariance or bootstrap analysis; fits with two, three, four components and free linewidths.

## Topic 3: k·p model set-up and inputs

**What the paper does.** nextnano++ 3D 8-band k·p, strain and first and second-order piezoelectricity, periodic strain boundary conditions, material parameters "from the nextnano++ database", 10 electron and 18 hole states, an inverted cone and a 6 nm QW (Sec. II, p. 3).

**What standard practice requires.** Material parameters listed with sources (band gaps, band offsets, effective masses, Luttinger and Kane parameters, deformation potentials) compatible with a standard compilation (C-009, Vurgaftman et al., not opened: unverified judgement), and a statement of which states are included.

**Assessment.** Gap in reporting; the method is standard. The lattice parameters implied by the paper's strain numbers agree with those of [13] (B-05), which suggests the database values were standard. The 8-band Gamma-only model cannot include L-valley states, which [14] (C-002) shows matter in smaller GaSb dots; for the large effective dot of this paper [14] says the Gamma GS and first ES are below the L GS, so the first ES is probably unaffected, but the paper does not say so for the higher states in Fig. 5a (up to about 60 meV).

**Claims affected.** B-05, C-01, C-02, C-03, E-01, E-02.

**What would close it.** A table of parameters with sources; a statement on the L-valley.

## Topic 4: Effective geometry and offsets

**What the paper does.** Two parameters (width, height) are set from two observables (GS energy and ES-GS splitting) of Sample C, with a per-sample rigid offset of 8-12 meV (8.9, 9.3, 11.2 meV) to match zero-field GS emission; the result (34 x 31 nm) differs from the AFM nanohole (about 50 x 12 nm) (Sec. III B, IV).

**What standard practice requires.** Fit parameters with ranges, more observables than parameters or an independent structural check, and an independent value for the offset (here the CI exciton correction, C-001) (Schliwa et al., C-005, not opened: unverified judgement).

**Assessment.** Gap. The approach is reasonable and honestly labelled "effective", and transfer to Samples A and B without readjustment is a real test. But the geometry carries no range (my estimate from Fig. 4: about ±3 nm in width, ±4 nm in height, anti-correlated), the GS target band in Fig. 4a does not follow from the numbers in the text, and the 31 nm height is 2.6 times the AFM depth that [14] equates with the dot height. The offset is of the size [13] finds for the CI exciton correction (B-01).

**Claims affected.** B-02, B-03, B-04, D-01, F-01.

**What would close it.** The accepted region of (width, height, offset) with its definition; the same analysis with an AFM-based cone plus an interface-grading parameter.

## Topic 5: What the model-data comparison tests

**What the paper does.** Compares fitted component energies with calculated transitions (symbols) and electron levels (lines) for three samples (Fig. 6), with a statement that the orbital branches and the 25 meV splitting agree (Sec. IV).

**What standard practice requires.** A quantitative comparison with uncertainty, and a baseline model that shows what the comparison can discriminate (P-21, P-23).

**Assessment.** Gap. The p-like splitting at 9 T equals hbar*omega_c = 26.7 meV for m* = 0.039 m0 (C-02) whatever the confinement, so it tests the mass and the lz assignment, not the geometry; the zero-field GS and ES positions are fitted; the middle (lz about 0) branch and the diamagnetic GS shift carry the only geometry-dependent information, and the comparison with them is qualitative. The outer fitted separations at 9 T are 20.5, 21.7 and 25.0 meV for A, B, C (D-03). The plotted calculated transitions form a dense cloud (threshold 1 eV), which makes a by-eye match easier than a quantitative one would be.

**Claims affected.** D-01, D-02, D-03, D-04, F-01.

**What would close it.** Quantitative residuals for the strongest calculated transitions against the fitted energies; a Fock-Darwin baseline; the geometry range that keeps the agreement.

## Topic 6: Samples and sample set

**What the paper does.** Three samples (A: 16.0 ML with 3 % In; B: 18.6 ML GaSb; C: 20.0 ML GaSb), Table I; AFM data of the nanoholes are quoted from earlier work (Sec. II).

**What standard practice requires.** A sample set that separates the variables on which the conclusions rest; here the In-content conclusions would need several compositions at fixed thickness.

**Assessment.** Sound for the stated aim (electron shells at 0-3 % In): the samples are consistent with each other and with the slopes of [13] (A-01: predicted 833.0 and 838.2 meV against 832 and 838). Gap for the In-content conclusions: A is the only In-containing sample, differs from B in thickness as well, and the calculated range is 0-12 %. The QW thickness of Sample C is 6.10 nm in Table I and 6.0 nm on p. 6.

**Claims affected.** A-01, A-04, E-01, E-02, F-01.

**What would close it.** A composition series at fixed thickness measured in a field (the series of [13] has In up to 0.081).

## Topic 7: Statistics and uncertainty

**What the paper does.** No uncertainties on any measured energy or fitted parameter; no repeat measurements; ensemble spectra of three samples.

**What standard practice requires.** Uncertainties on the headline quantities and a statement of the unit of replication (JCGM 100:2008, cited in the checklist cards).

**Assessment.** Gap. Splittings and offsets are quoted as "approximately" or as ranges (8-12 meV, 25 meV). The fitted component energies carry no error bars, though their scatter between fields is visible in Fig. 6d-f. The measurement is an ensemble of one sample per composition, so sample-to-sample reproducibility is unknown.

**Claims affected.** A-03, B-03, D-01, D-03.

**What would close it.** Fit uncertainties, and a repeat series from a second piece of each wafer.

## Topic 8: Availability of data and code

**What the paper does.** No data or code statement. The software is commercial (nextnano++); no input files; the companion study [19] is "in preparation".

**What standard practice requires.** A repository for the spectra and fitted energies, and the model input files or a full parameter table (FAIR principles, Wilkinson et al.; the checklist card cites it).

**Assessment.** Gap. The calculation could be repeated by a nextnano++ user only from the described inputs; the spectra cannot be re-fitted.

**Claims affected.** All, through P-1 and P-2.

**What would close it.** A data deposit of the spectra, the fit outputs and the nextnano++ input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability stated | departs | Topic 8 |
| P-2 | analysis repeatable | departs | Topics 2, 3, 8 |
| P-3 | uncertainties on quantities | departs | Topic 7; B-03, D-03 |
| P-4 | uncertainty carried to derived | departs | Topic 4; B-02 |
| P-5 | calibration described | not enough detail to tell | Topic 1; A-05 |
| P-6 | control for ES assignment | departs | Topic 1; D-04 |
| P-7 | alternatives tested by measurement | departs | D-01, D-04, E-05 |
| P-8 | every processing step described | departs | Topic 2; A-03 |
| P-9 | unprocessed data shown | complies | Topic 2; A-02 |
| P-10 | features robust to fit choices | departs | Topic 2; A-03, D-02 |
| P-11 | evidence in proportion to claim | departs | F-01 |
| P-12 | independent lines of evidence | departs | F-01, D-04 |
| P-13 | conclusions match results | departs | F-01 |
| P-14 | values beyond established limits | complies | B-01, B-04 |
| P-15 | same samples and values throughout | departs | Topic 6; B-03, A-04 |
| P-16 | numbers recomputable | complies | B-05, C-02, E-04 |
| P-17 | figures show what text says | departs | B-03, C-03, F-05 |
| P-18 | separate measurements separate data | complies | Topic 1 |
| P-19 | number of independent samples | departs | Topics 6, 7 |
| P-20 | analysis choices disclosed | departs | Topics 2, 4 |
| P-21 | scatter fits the measurement | departs | A-03, D-01 |
| P-22 | ES assignment and excitation conditions | departs | Topic 1 |
| P-23 | splitting against cyclotron scaling | departs | Topic 5; C-02, D-01 |
| P-24 | component number justified, uncertainties | departs | Topic 2 |
| P-25 | material parameters listed with sources | not enough detail to tell | Topic 3 |
| P-26 | geometry constrained with range | departs | Topic 4; B-02, B-03 |
| P-27 | L-valley states | departs | Topic 3 |
| P-28 | composition trends tested | departs | E-01, E-02, E-03 |

## Effect on verdicts

No verdict changed.
