# Phase 5: Methods deep-dive

## Topic 1: In-sample polarization rotation (probe-angle averaging, double pass, helicity half-difference)

**What the paper does.** An 800 nm probe, 40 um, reflected from the second face of a 35 um crystal at about 7 deg, analyzed with a half-wave plate, Wollaston prism and balanced diodes; pump on minus off on neighbouring pulses at 2 kHz; probe angle stepped from 0 to 355 deg in 5 deg steps and averaged; half-difference between helicities (p. 5, S3, S5).

**What standard practice requires.** Isolating the component that is odd in helicity and independent of the probe polarization needs the linear birefringence to average out and a check that the remainder is odd in helicity; the paper's own S1.3 gives the calculation (C-003, C-005 give the theory of the odd part).

**Assessment.** Sound for the design (S1.3, Fig. S1.1), with a gap: Fig. S5.1a,b shows a helicity-even part (-7.7 and +4.5 urad, reading uncertainty 0.5) larger than the odd part (4.7 urad) that is not discussed, and the peak of the odd part differs between Fig. 3b (3.0), Fig. S5.1c (4.7) and Fig. S9.1 (1.5 to 2 at 10 mJ/cm2).

**Claims affected.** B-01, B-02, B-05, B-06.

**What would close it.** The even part against pump purity and a linear-pump control, and one statement of the dataset behind each figure.

## Topic 2: Pump generation and circularity

**What the paper does.** 11.6 um DFG pulses narrowed by three band-pass filters; a wire-grid interferometric retarder (S4) with settings CP1 and CP2 calibrated by an analyzer scan at the sample position, "ellipticity of 0.95"; re-adjusted every 3 h from an interferogram (S3.2); spot 80 um (1/e2 diameter); about 500 fs.

**What standard practice requires.** Measuring the polarization state at the sample plane, and tracking it, since a metallic mirror train changes it.

**Assessment.** Sound: the state is measured at the sample position (Fig. S4.3) and re-adjusted. Gaps: "purity" and "ellipticity" are not defined and the field is given only as "5 MV/cm" in the abstract, which does not follow from the fluences (about 3.8 and 7.5 MV/cm for 10 and 40 mJ/cm2, my estimate for a vacuum Gaussian pulse; R is close to 1 at the pump frequency, Fig. 2c, so the in-crystal field is smaller).

**Claims affected.** A-01, B-05.

**What would close it.** The definition of the polarization measure and of the field (vacuum or in-crystal).

## Topic 3: GaP detector and its calibration

**What the paper does.** GaP (100) so that the Pockels effect vanishes for in-plane fields; Verdet constant of about 120 rad/T/m calibrated with a Helmholtz pair and a gaussmeter (Fig. S7.1: 115 urad at 11 mT); double pass in a wedge so that only the near-surface reflection is analysed; noise of about 5 nrad per point after about 9 h (S3.2).

**What standard practice requires.** An in-situ calibration with a known field in the same optical path, and a positive control in the geometry used (C-004 demonstrates the method with a superconductor at about 0.2 mT).

**Assessment.** Sound for the sensitivity (the calibration slope of 10.5 nrad per microtesla agrees with the text's 10 nrad per microtesla but not with the right axis of Fig. 4b (about 14.4), and the noise follows the shot-noise estimate). Gap: no positive control at the microtesla level in the SiC/GaP stack; the S7.2 demonstration is a different experiment at a field 200 to 400 times larger.

**Claims affected.** A-03, A-04, D-01, F-06.

**What would close it.** A known transient field of microtesla scale applied at the position of the pumped layer and detected through the stack.

## Topic 4: Device construction and geometry

**What the paper does.** A 35 um c-cut 6H-SiC, hand polished, fixed with varnish; a GaP wedge 50 um thick at the thin edge, 1.5 deg, lifted by about 70 um at the thick side; two SiC thicknesses (about 15 and 35 um) tried; linear-pump control for leakage (S6).

**What standard practice requires.** The detector-to-source distance and the detector thickness at the measurement position measured and carried into the bound.

**Assessment.** Gap. The simulation uses 5 um and 60 um; S6.1 describes a wedge, and the calibration implies a double-pass thickness of 87 um (about 44 um per pass). The bound scales with the gap (0.93, 0.48 and 0.14 microtesla for 2 mT at gaps of 5, 25 and 75 um in my calculation). The 15 um stack's leakage, which the Beer-Lambert estimate (about 60 absorption depths) does not predict, is not explained.

**Claims affected.** A-02, D-02, E-02.

**What would close it.** The measured gap and thickness at the probe position, and the control data for linear pump on both stacks.

## Topic 5: Finite-element calibration and the bound

**What the paper does.** COMSOL time-dependent Maxwell simulation in cylindrical coordinates with a magnetized thin disk of the pump diameter and a depth of 0.5 um (0.25 and 0.75 um as variants), M(t) following the in-sample rotation, field averaged over the GaP thickness and a 40 um probe width; calibration from the peak field to the peak magnetization (Fig. 5b, S8.3); band of +/-0.8 microtesla read as the bound.

**What standard practice requires.** A calibration that states the source profile, depth and detector position, propagates their uncertainty into the bound, and is checked against a known source.

**Assessment.** Gap. The model is physically sound (retarded fields, correct dielectrics, depth variants) and my independent quasi-static calculation reproduces the field to within 20 %: 0.47 microtesla per millitesla for a Gaussian profile and 0.87 for a uniform disk, against 0.4 (S8.2) and 0.75 (Fig. 5b, S8.3). Fig. 5b corresponds to the uniform disk although S8 states a Gaussian; with the Gaussian the bound is 1.7 mT, not 1 mT, and with the gap and thickness uncertainties 1 to 4 mT. The temporal averaging along the probe path is not described (S7 puts the time resolution at 1 ps for a 700 fs signal), and the confidence level of the band is not stated.

**Claims affected.** E-01, E-02, E-03, E-04, E-05, F-02.

**What would close it.** The simulation with the Gaussian profile and measured geometry, the probe-path temporal averaging stated, the bound stated at a confidence level, and a known-source check.

## Topic 6: Controls, nulls and alternatives

**What the paper does.** The helicity half-difference as the observable; a linear-pump control for GaP birefringence (reported in S6.2, data not shown); a cross-correlation on a bare GaP area for time zero (Fig. 4b); the chi(3) alternative argued from symmetry (S1).

**What standard practice requires.** For a null result: a control for leakage, a positive control, and a quantitative statement of what the experiment excludes.

**Assessment.** Partly sound. The helicity half-difference and probe averaging reject common-mode and linear effects by design; the leakage control exists in text. Missing: the data of the control and a positive control. The paper does not estimate the size of the chi(3) rotation, so the in-sample rotation is not attributed.

**Claims affected.** A-02, D-01, C-01, F-02.

**What would close it.** Shown control traces and a positive control.

## Topic 7: Statistics, noise and error bars

**What the paper does.** Long averaging (about 9 h per point, 110 h in all) with active stabilization; shot-noise estimate versus achieved noise; no fit of the Fig. 4 data; a band of +/-0.8 microtesla.

**What standard practice requires.** Error bars defined, the confidence level of a stated bound, and a matched-template estimate for a null result with a known expected time shape (S8.2 gives one).

**Assessment.** Sound for the noise (the error bars agree with the shot-noise estimate and the scatter, Fig. 4b). Gap: the error bars of Figs. 3b, 4b, S5.1 and S9.1 are not defined in the captions; the band is about 2 to 3 sigma of a single point, and a template fit over the 4 to 5 points under the expected signal would tighten the bound; the number of independent stacks is one.

**Claims affected.** A-04, D-01, E-02.

**What would close it.** The definition of the error bars and a template fit with its confidence interval.

## Topic 8: Consistency of values between sections and figures

**What the paper does.** Quotes the same quantities in the abstract, text, captions and the supplement.

**What standard practice requires.** One value per quantity, one list of samples.

**Assessment.** Gap in several places: "5 MV/cm" (abstract) against 10 and 40 mJ/cm2 (about 3.8 and 7.5 MV/cm); GaP "~60 um" against "50 um at the thin edge"; uniform disk (p. 8) against Gaussian (S8); 1 mT at 0.75 microtesla (Fig. 5b) against 2 mT at 0.8 microtesla (S8.2); Fig. 3b (3.0 urad at 10 mJ/cm2) against S5.1c (4.7) and S9.1 (1.5 to 2); F_sat = 6.17 against the plotted fit (about 25, range 16 to 43); "Eq. XX"; a cross-reference to S2 for the GaP preparation; 110 h against 16 points at 9 h.

**Claims affected.** B-01, B-05, B-06, D-02, E-01, E-02.

**What would close it.** A corrected version with one value for each.

## Topic 9: Availability of data and code

**What the paper does.** "Source data are provided with this paper. All other data ... are available from the corresponding authors."

**What standard practice requires.** A repository for the data of the main results and the simulation model or its parameters.

**Assessment.** Gap: the source data are not part of the PDF or the arXiv listing; the COMSOL model, the retarder settings and the control traces are not provided.

**Claims affected.** A-02, E-01, E-02.

**What would close it.** Deposit the traces of Figs. 3-5 and S5-S9 and the simulation file.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | not enough detail to tell | Topic 9 |
| P-2 | Analysis repeatable | departs | E-01; Topic 5 |
| P-3 | Uncertainty on headline quantities | departs | B-01, E-02; Topic 7 |
| P-4 | Calibration uncertainty carried into bound | departs | D-02, E-01, E-02; Topic 5 |
| P-5 | Calibration of instruments | complies | A-03, B-03; Topics 2, 3 |
| P-6 | Control showing effect absent | departs | A-02, D-01; Topic 6 |
| P-7 | Order, blinding, analysis fixed | not enough detail to tell | Topic 7 |
| P-8 | Alternatives tested by measurement | departs | B-02, C-01, F-02; Topic 6 |
| P-9 | Processing steps described | complies | A-04, B-02; Topic 1 |
| P-10 | Unprocessed data shown | departs | B-02, D-01; Topic 6 |
| P-11 | Robustness to modelling choices | departs | E-01, E-04; Topic 5 |
| P-12 | Evidence in proportion to claim | departs | F-01, F-06 |
| P-13 | Independent lines of evidence | departs | F-01, F-06 |
| P-14 | Conclusions match results | departs | B-05, F-04 |
| P-15 | Values beyond established limits | complies | F-04 |
| P-16 | Same values everywhere | departs | B-01, D-02, E-01; Topic 8 |
| P-17 | Numbers recomputable | departs | B-03, B-04, E-02, E-05; Topic 8 |
| P-18 | Figures show what text says | departs | B-06, E-03; Topic 8 |
| P-19 | Separate panels, separate data | departs | B-01; Topic 1 |
| P-20 | Number of independent samples | departs | Topic 4 |
| P-21 | Confidence level of the bound | departs | E-02; Topic 7 |
| P-22 | Analysis choices disclosed | not enough detail to tell | A-04; Topics 4, 7 |
| P-23 | Scatter fits noise | complies | A-04, D-01 (Fig. 4b); B-06 departs for Fig. S9.1 |
| P-24 | Detector positive control | departs | D-01, E-02, F-06; Topic 3 |
| P-25 | Pump isolation demonstrated, data shown | not enough detail to tell | A-02; Topic 4 |
| P-26 | Distance and thickness at the probe position | departs | D-02; Topic 4 |
| P-27 | Bound versus theory in the same units | departs | F-04, F-05 |
| P-28 | Size of the chi(3) rotation estimated | departs | C-01, B-05 |

## Effect on verdicts

No verdict changed. The verdicts of F-04 and F-05 were set with the Phase 4 files already read (Ref. 11), and those of D-02, E-01 and E-02 with the recomputation of this phase.

| Topic | Claims affected | Verdict before | Verdict after | Changed in Phase 3 file |
|---|---|---|---|---|
