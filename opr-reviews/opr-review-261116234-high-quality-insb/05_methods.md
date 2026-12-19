# Phase 5: Methods deep-dive

## Topic 1: Growth conditions and their reporting

**What the paper does.** Methods (p. 7) give substrate preparation (HF, piranha-type oxide), GaAs stem conditions (Ga 2 min, 25 min at V/III 20 and 550 °C, 5 min As soak), and InSb conditions (400 °C, In 1 min, then Sb at V/III 1.5). Results (pp. 10-11) give In and Sb BEPs for two flux levels and two times.

**What standard practice requires.** Enough to repeat the growth: all fluxes (BEP and calibrated growth rates), how temperature is measured, cooldown procedure, number of runs (T-THIN-FILM-GROWTH 1; P-37, P-62).

**Assessment.** Gap, moderate. Ga and As BEPs are not given; temperature measurement is not stated; the V/III ratio differs between Methods (1.5) and Results (1.58); the cooldown sequence (whether Sb was kept on, relevant to the tip composition in Fig. 3e-g) is not stated; and the sample from which TEM wires and devices were taken is not identified. The In and Sb BEPs that are given are internally consistent (ratios 1.58 and 1.59).

**Claims affected.** A-01, B-01..B-03, C-06 (As background from As₄ is acknowledged, p. 15).

**What would close it.** A growth table with all BEPs, growth rates, thermocouple/pyrometer details, cooldown, and the sample used for each later figure.

## Topic 2: Morphology statistics and the time series

**What the paper does.** One cross-sectional SEM image per condition (Fig. 2), values given as "about" and "approximately"; two time points per flux.

**What standard practice requires.** Length and diameter distributions over many wires and several times before stating a functional dependence ([C-008] describes such data for GaAs/GaP; AH-2, P-20, P-21, P-38).

**Assessment.** Gap. The flux effect on width is large and visible, which the images establish. Linearity and "nearly constant" diameter rest on two images per flux, and 2.6 μm is called a maximum. Yield of InSb segments is not reported though Fig. 2c shows many stems without them (P-61). The equal 25-min lengths at fluxes differing by ~6× are not discussed.

**Claims affected.** B-03 (Partially Supported), B-04 (Unsupported); B-01, B-02, B-05 are Supported at Medium confidence for this reason.

**What would close it.** Histograms at three or more times per flux; yield per condition.

## Topic 3: TEM structural evidence

**What the paper does.** HRTEM of three regions of one wire (Fig. 3b-d) with FFTs (Fig. 3c), HAADF-STEM and EDS (Fig. 3e-j), and a FIB cross-section along <111> (Fig. 4). Preparation is described (sonication onto carbon film; FIB with Pt and low-voltage cleaning).

**What standard practice requires.** For phase-purity and defect-density claims, whole-segment imaging along a <110> zone, more than one wire, stated zone axes and dose; for interface coherence, Fourier-filtered imaging or strain mapping, compared with the expected critical dimensions [C-017] (P-24..P-28, P-40, AH-1).

**Assessment.** Sound in preparation description and in the choice of a cross-section to check radial uniformity; gap in sampling and in the inference. Fig. 4 is taken along <111>, in which stacking faults and rotational twins on the perpendicular (111) planes are not visible, so it cannot add support to "free of twins, stacking faults". The HRTEM field of Fig. 3b covers a few tens of nm of a ~1.4 μm segment. Dose is not reported (P-25). The FFT zone axes are given, which is good practice (P-27).

**Claims affected.** C-01, C-02, C-04, C-05.

**What would close it.** <110> zone images of full segments for several wires with a planar-defect count; GPA across the junction.

## Topic 4: EDS composition and quantification

**What the paper does.** EDS maps and line scans (Fig. 3f-j), a point-EDS value of ~4% As (p. 15), oxygen map (Fig. 5d); Ga content and cross-sectional maps in S3/S4 (missing).

**What standard practice requires.** Quantification method (k- or ζ-factors), uncertainties and detection limits, attention to In L/Sb L overlap and to signals from surface oxide or carbon film, and comparison of interaction volume with feature size (T-ANALYTICAL-EM 2-5; P-31..P-34).

**Assessment.** Gap. Line scans are raw intensities but are called "quantitative" (p. 13); "near zero" Ga/As in InSb is contradicted in degree by the ~50-count level visible in Fig. 3g and 3j, which the text elsewhere acknowledges as ~4% As. The junction width is limited by the taper and the probe, so abruptness is bounded only to tens of nm. The maps do show the In-rich tip and the separation of Ga/As and In/Sb sides clearly, which is what A-06 needs.

**Claims affected.** A-06 (Supported), C-03, C-04, C-06.

**What would close it.** Quantified spectra with uncertainties and detection limits; atomic-resolution HAADF across the junction.

## Topic 5: Field-effect mobility extraction

**What the paper does.** Fits G(VBG) of one device with the model of [36] ([C-001]), C from FEM on the device cross-section, Rs fitted, filter resistance subtracted; one forward sweep.

**What standard practice requires.** As in [C-001]: a stated fit range, consideration of the capacitance uncertainty (and the ~20% quantum correction), forward and reverse sweeps, several devices with mean and spread, residuals and parameter uncertainties (P-46..P-50, P-54..P-58).

**Assessment.** Sound in using a published model and a measured cross-section for C; gap in statistics and uncertainty. μ ∝ 1/C, so an unstated capacitance uncertainty passes directly into μ. The fit shows systematic deviations (Fig. 5b), and Rs (2.2 kΩ) and μ are correlated in this model. Only the forward sweep, which in [C-001] gives the higher value, is shown. Gate leakage is not shown.

**Claims affected.** D-01 (Partially Supported), D-02, D-03.

**What would close it.** All devices, both sweep directions, fit range and parameter uncertainties, C uncertainty.

## Topic 6: Quantum transport analysis

**What the paper does.** Two-terminal differential conductance of a 320 nm device versus VBG and B, with 1 kΩ "assumed" contact resistance subtracted; g ≈ 25 from plateau size; QD/Kondo in S5.

**What standard practice requires.** Series resistance determined independently (for example from bias-spectroscopy diamonds), bias spectroscopy for the lever arm and g-factor ([C-002]), zero-field data, several devices (P-52, P-53, AH-3).

**Assessment.** Gap. The first plateau is robust to the assumed resistance (~4% for ±1 kΩ), but the 1.0 and 1.5 features are not (~12% at 1.5). g ≈ 25 cannot be reproduced. A mean free path of ~0.23 μm estimated from device A's mobility (Group D) makes quasi-ballistic transport in a 320 nm channel plausible, consistent with the abstract's "quasi-ballistic".

**Claims affected.** D-05, D-06, D-07, D-08, E-07.

**What would close it.** Bias spectroscopy at several fields; zero-field data; S5 and S6.

## Topic 7: Replication and selection of representative data

**What the paper does.** One growth per condition, one wire per TEM result, one device per transport result; the TEM wire is called "representative" and the devices are not said to be typical or best.

**What standard practice requires.** Numbers of samples, wires and devices made and measured, and how examples were chosen (P-20, P-22, P-59, P-60).

**Assessment.** Gap. No numbers are given anywhere in the main text. This is the common thread behind the Partially Supported verdicts on the headline claims C-01, D-01, D-06 and E-09.

**Claims affected.** B-03, C-01, D-01, D-06, E-09.

**What would close it.** A statement of how many growths, wires and devices were examined, with yields and spreads.

## Topic 8: Availability of data and supplementary material

**What the paper does.** No data statement. Six supplementary items are referred to; none were available (no arXiv ancillary files; ACS page blocked). Two supplementary figure numbers are each used for two different contents (S3, S4).

**What standard practice requires.** Data for the main figures in a repository, and the supplement with the preprint (P-1, P-2).

**Assessment.** Gap. Six claims (A-02, A-04, A-05, C-06, D-08, E-07) are Cannot Evaluate because their evidence is only, or mainly, in the missing material.

**Claims affected.** A-02, A-04, A-05, C-06, D-08, E-07 (and partly C-03, C-05, D-01, D-06).

**What would close it.** Posting the supplement with the arXiv version and depositing the data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described enough to repeat | departs | D-07; Topics 4, 6 |
| P-3 | Uncertainties stated | departs | B-01..B-05, D-01, D-07; Topics 2, 5 |
| P-4 | Uncertainty carried through | departs | D-01; Topic 5 |
| P-5 | Calibration described | not enough detail to tell | Topic 1 |
| P-6 | Control comparison | departs | A-05, B-04 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 7 |
| P-8 | Alternatives tested | departs | A-05, B-04, C-01, D-04 |
| P-9 | Processing steps described | complies | D-01 (Rfilter), D-05 (1 kΩ) |
| P-10 | Unprocessed data shown | departs | D-05 |
| P-11 | Robustness to processing | departs | D-05; Topic 6 |
| P-12 | Evidence proportional to tier-3 claims | departs | C-02, C-04 |
| P-13 | Independent lines of evidence | departs | C-01, D-06 |
| P-14 | Conclusions matched to results | departs | B-03, C-04, D-06, E-07, E-08, E-09 |
| P-15 | Values beyond limits discussed | complies | D-03 (mobility below best values, acknowledged) |
| P-16 | Same value throughout | departs | Topic 1 (V/III 1.5 vs 1.58); C 2.44 vs 2.4 consistent after rounding |
| P-17 | Numbers recomputable | complies | B-01, B-02 (BEP ratios); D-02 order of magnitude |
| P-18 | Figures show what text says | departs | C-03 ("near zero"), A-06 ("quantitative"); Fig. 3j caption |
| P-19 | Separate panels show different data | complies | C-05 (Fig. 4b-i differ) |
| P-20 | Number of samples stated | departs | Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | B-03; Topic 2 |
| P-22 | Choice of representative data disclosed | departs | C-01; Topic 7 |
| P-23 | Scatter consistent with measurement | complies | D-01 (Fig. 5b shows noise and systematic deviation from fit) |
| P-24 | TEM preparation described | complies | Topic 3 |
| P-25 | Electron dose reported | departs | Topic 3 |
| P-26 | Contrast interpretation justified | departs | C-02, C-05 |
| P-27 | Zone axes of FFTs stated | complies | C-01, C-05 |
| P-28 | How much sample examined | departs | C-01; Topic 3 |
| P-29 | SEM conditions given | complies | Methods (10 kV); B-01 |
| P-30 | EDS geometry/thickness | departs | Topic 4 |
| P-31 | Peak overlaps checked | not enough detail to tell | A-06; Topic 4 |
| P-32 | Quantification, uncertainty, detection limit | departs | A-06, C-03, C-06 |
| P-33 | Signal from analysed feature | not enough detail to tell | C-03, D-04 |
| P-34 | Interaction volume vs feature | departs | C-03 |
| P-35 | Map denoising stated | not enough detail to tell | Topic 4 |
| P-36 | EDS dose reported | departs | Topic 4 |
| P-37 | Growth conditions to repeat | departs | Topic 1 |
| P-38 | Growth-rate measurement | departs | B-03; Topic 2 |
| P-39 | Composition measured on material | complies | C-06 (measured by EDS; details missing) |
| P-40 | Strain state at interface | departs | C-02 |
| P-41 | Interface chemical width | departs | C-03, C-04 |
| P-42 | Signal from InSb, not stem/substrate | complies | Fig. 3i-j separate segments; devices on InSb segment (Fig. 5c cross-section) |
| P-43 | Terminal configuration and ohmic contacts | departs | D-01 (two-terminal stated; no I-V linearity shown) |
| P-44 | Geometry entering conversion | complies | D-02 (measured cross-section) |
| P-45 | Excitation level/heating | not enough detail to tell | D-01 (10 mV dc at <50 mK not discussed) |
| P-46 | Extraction model and fit range | departs | D-01 (model stated; fit range not) |
| P-47 | Contact resistance separated | departs | D-01 (Rs fitted, gate dependence not checked) |
| P-48 | Forward and backward sweeps | departs | D-01 |
| P-49 | Gate leakage | departs | Topic 5 |
| P-50 | Carrier density source | not applicable | no density is claimed |
| P-51 | Mobility compared on equal terms | departs | D-03 (temperature, device count differ) |
| P-52 | Series resistance for plateaus | departs | D-05, D-06 |
| P-53 | Coulomb blockade conditions | not enough detail to tell | D-08 (S5 missing) |
| P-54 | Fit model and free parameters | complies | D-01 |
| P-55 | Parameter correlations | departs | D-01 |
| P-56 | Residuals | departs | D-01 |
| P-57 | Fixed parameters and their effect | departs | D-01, D-02 |
| P-58 | Fitted-parameter uncertainties | departs | D-01 |
| P-59 | Yield; best vs typical | departs | Topic 7 |
| P-60 | Independent preparations | departs | E-09; Topic 7 |
| P-61 | Variation related to properties | departs | Topic 2 (yield in Fig. 2c) |
| P-62 | Preparation details for another lab | departs | Topic 1 |
| P-63 | Ageing/oxidation history | departs | D-04 |
| P-64 | Comparison with other labs | departs | D-03, D-07 |
| AH-1 | Interface coherence vs critical dimension | departs | C-02 |
| AH-2 | Length vs time over many wires and times | departs | B-03 |
| AH-3 | g-factor with lever arm | departs | D-07 |

## Effect on verdicts

No verdict changed.
