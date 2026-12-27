# Review of "Molecular Discrimination Using Core-Shell MOF-Coated SAW Devices"

| | |
|---|---|
| Paper | arXiv:2611.36314, version v1 (submitted 26 Nov 2026) |
| Notices on the paper | none found on the arXiv listing (opened 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high. Phase 7 in a separate sub-agent: claude-sonnet-5-5; effort: reasoning_effort 10 (numeric value shown to the sub-agent; no named level) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The run was automated, so the intake question was not asked and no supplementary material was requested; the paper has none.

## 1. Summary

The paper compares two SAW-type devices on 128° YX LiNbO3, one coated with ZIF-8 and one with a "core–shell ZIF-8@ZIF-67" material, by monitoring the linear |S21| at 301 MHz during methanol and acetone exposure at 0.5 to 20 ppm. All four response curves rise sublinearly and are well described by power laws (my refits of the plotted points reproduce Table I), the exponent ordering for methanol and acetone is opposite on the two devices, and the acetone response of the core-shell device is about 1.7 to 2.5 times larger. These measured results hold for the two devices shown. What does not hold as written is the attribution and the use made of them: the core-shell structure is not demonstrated (XRD cannot tell isostructural ZIF-8 from ZIF-67, and no elemental map is shown), each coating appears to be one device without replicates or matched loading, there is no bare-device or blank control for responses of only 0.005 to 0.015 dB, the single-frequency readout cannot separate electrical from acoustic loading (the paper says so itself, then writes "demonstrate"), and no discrimination test, mixture, humidity series or time trace is shown. The three Major findings (I-1 to I-3) are narrowings of the headline claims, none is Critical; the wording of "demonstrate" in Sec. III.B is a Minor point (section 4).

**In plain language.** The authors coated two small radio-frequency chips with two related porous crystals and watched how a radio signal through each chip changed when methanol or acetone vapour was added. The two chips respond differently to the two vapours, and the way the signal grows with vapour concentration is opposite on the two chips. That is a real observation on those two chips. But with one chip per material, no blank runs and no proof that the second coating has the structure its name says, it is not yet shown that the difference comes from the coating's architecture, nor that the pattern could be used to tell vapours apart.

## 2. What the paper establishes

- **The measured response curves (B-01, B-02, B-04, C-02, C-04, D-01, F-03).** For the two devices shown, |S21| changes by 0.05 to 0.17% over 0.5 to 20 ppm, increasing sublinearly; refits of values read from Fig. 3 give beta = 0.256 ± 0.005, 0.092 ± 0.011, 0.058 ± 0.006, 0.143 ± 0.012 (regression SE), matching Table I. The methanol responses of the two devices cross at 4.0 to 4.2 ppm, the 4.8-fold local-sensitivity ratio follows from Table I, the 20 ppm acetone amplitudes (0.075% and 0.168%) agree between Table II and Fig. 3, and on ZIF-8 methanol and acetone have overlapping magnitudes at 0.5 to 1 ppm but very different exponents.
- **The ordering reversal on these two devices (B-03, narrower form).** The opposite ordering of beta(methanol) and beta(acetone) between the devices survives a common additive offset up to 0.05% in my sensitivity check.
- **Cited background (G-02 to G-05, G-08).** The cited statements on ZIF-8 structure, linker flexibility, adsorption sites, the limits of adsorption selectivity and electrical effects on SAW propagation are supported by the sources I opened, within their regimes.
- **Methods done well.** Synthesis quantities are given and match their molar masses (the one inconsistency, the 0.25 g ZIF-8 seed against a 0.224 g maximum for the batch described, is under the minor points); the RF excitation level is stated (0.316 mW at -5 dBm agrees); the response is defined against the preceding N2 baseline, which removes slow drift; the response definition and the local sensitivity are written as equations that can be recomputed; the numbers recompute throughout, with the few exceptions listed under minor points. The paper states its own interpretive limits for the mechanism ("without directly establishing net molecular charge transfer experimentally", and that single-frequency data "do not uniquely separate static capacitance from motional contributions").

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The coating comparison is one device against one device, with no replicates or controls (B-03, C-03)

The central comparison (opposite exponent ordering; acetone amplitude 1.7 to 2.5 times higher) is between two separately coated devices (Sec. II.B). The paper does not say how many devices, batches or exposure cycles stand behind each curve, nor what the error bars in Fig. 3 are (Q-2). It does not give the coating mass (amplitude depends on it; the source [C-004] found that sensitivity of ZIF-8 SAW films grows with thickness), whether the two devices sit at the same distance from their own S21 minimum (the ZIF-8 spectrum is not shown, Fig. 2b), or any bare-device or N2-blank response. The controlled drop-casting with a glass slide above each device (Sec. II.B) is aimed at film uniformity; it does not fix or report the amount of MOF or the number of devices. The signals are small: 0.06 to 0.17% of |S21|, 0.005 to 0.015 dB, with no noise or drift figure, and Eq. 1 takes an absolute value, which turns noise into a positive offset. As a sensitivity calculation, a concentration-independent offset of 0.04% moves the ZIF-8 acetone exponent from 0.058 to 0.151, close to the published core-shell value of 0.143 (table in `03_scrutiny/group_B.md`). The ordering reversal survives a common offset, but the exponent values and the attribution to "the shell" do not stand without replicates and controls. Resolution: at least three independently coated devices per coating with matched loading and stated repeats, a bare-device exposure and an N2-to-N2 blank, and the fits redone.

#### I-2: The core-shell architecture is not demonstrated (A-01)

The title and abstract call the second coating "core–shell ZIF-8@ZIF-67". Fig. 1c shows XRD patterns of the two materials with peaks at the same positions, as expected of isostructural frameworks, so it cannot show a shell; SEM panels 1a and 1b are at different magnifications (2 µm and 500 nm) and show different morphologies; no elemental map, cross-section or Zn:Co ratio is given. The synthesis uses Co in about nine-fold molar excess over the seed Zn (10 mmol against 1.10 mmol), up to 8.8 times the seed mass at full conversion (an upper bound; yield is not reported), so a material that is mostly ZIF-67 around a small ZIF-8 core (a shell far thicker than the core), separately nucleated ZIF-67 or a mixture cannot be excluded. The purple colour shows Co in the product, and a seed-mediated route to core-shell ZIF-8@ZIF-67 is known [C-011], which makes it plausible but not shown here. Resolution: EDS mapping or TEM cross-section, Zn:Co ratio and yield.

#### I-3: Discrimination is claimed but not tested (F-01)

On each coating the two analytes have different exponents, and on ZIF-8 their magnitudes overlap at 0.5 to 1 ppm, so a concentration series separates them where one reading does not. That is the supportable content. No unknown sample is classified, there is no mixture, no interferent and no humidity series (the carrier is dry N2 with "ambient humidity"), only two analytes and one device per coating are used, and the exponent requires responses at several known concentrations, so it cannot be read from one measurement of an unknown vapour at an unknown concentration. The cited kinetic-selectivity work [C-001] tests mixtures with water vapour at ppm in a single sensor. The Introduction says the work will "explore whether" the architecture gives additional signatures, but the Abstract, Conclusion and title assert the signature for discrimination. Resolution: a held-out classification test with mixtures, humidity and replicate devices.

## 4. Minor and cosmetic points

- "Demonstrate" in Sec. III.B (E-03): the sentence "demonstrate that changing the MOF architecture reshapes the electrical signatures of molecular adsorption" follows the paper's own statement that the single-frequency data "do not uniquely separate static capacitance from motional contributions". Read as "the S21 responses of the two devices differ", it is borne out for these two devices; read as an architecture-caused, adsorption-specific electrical effect, it goes beyond the readout. A series-capacitor estimate shows an electrical origin is plausible: at the -3.1 dB readout level of the coated device, about 5.2 pF and a 0.1% change in |S21| from a 0.2% (about 10 fF) change in capacitance (off the dip, at -2.0 dB, 6.9 pF and 0.27%), but no equivalent-circuit fit, dip shift or spectrum under exposure is shown, and acoustic loading, film conductivity, offsets and kinetics are not excluded. The abstract ("offer a physical interpretation without directly establishing") and conclusion ("consistent with") already carry the supportable wording, so this is Minor; the attribution to architecture is I-1. Resolution: spectra under exposure with an equivalent-circuit analysis.
- The 0.25 g ZIF-8 seed (Sec. II.A) is 11% above the 0.224 g maximum that the 0.2933 g of zinc nitrate in the one batch described can give; more than one or a larger batch is implied and not stated (A-01, methods topic 1).
- Abstract 2.5-fold at 20 ppm is the fitted ratio; the measured ratio is 2.2 to 2.3 and the conclusion states 2.24 (C-01).
- Exponents are quoted to three figures without uncertainty; the regression SE alone is 0.005 to 0.012 and the third figure is not significant (B-02). Table I and the abstract differ by rounding (0.25/0.254, 0.090/0.089, 0.15/0.145).
- Table II has no concentration, and its core-shell methanol value (0.122%) is about 9% above Fig. 3 at 20 ppm (about 0.112%) (D-02).
- The ZIF-8 methanol marker at 2 ppm is missing from Fig. 3 while a fit line passes there; error bars are shown for some points only and are undefined (Q-2, Q-3).
- k²_eff and Q values are given without the conductance data, the extraction method or the meaning of the ± (A-02). The Q comparison before and after coating is not like for like (A-03).
- Nominal vapour concentrations are uncalibrated (A-04): 0.5 ppm acetone at 100 sccm needs about 0.15 nL/min of liquid.
- The sign of the amplitude change is not reported (Eq. 1 takes an absolute value).
- The Freundlich analogy (E-01) has no isotherm behind it; at relative pressures of 1e-6 to 1e-4 equilibrium uptake would be expected to be near linear, so strongly sublinear responses may reflect kinetics or the transduction (hypothesis).
- "Real-time environmental monitoring" (F-02) is unsupported: no time trace is shown.
- Citations: [4] is a ZIF-8 SAW study at vol-% concentrations (G-01); [8] concerns photoexcited carriers (G-06); [9] could not be checked beyond its abstract (G-07); [7] was read at the abstract only (G-09). No synthesis reference is cited for the core-shell route (Tang et al., C-011).
- No data or code availability statement. Raw traces and the fit inputs are not available.
- The PDF's embedded title field differs from the printed title (document properties only).

## 5. Concerns raised at intake

None (standard review; the intake question could not be asked in an automated run).

## 6. References

Twelve references: all records exist and match. Opened in full: [2] Matavž (supports; its subject is kinetic selectivity, which is also an alternative explanation for fixed-time responses), [4] Devkota (supports a ZIF-8 SAW device for CO2 and CH4, at vol-%), [10] Hobday (supports the pore sizes, linker rotation and six adsorption sites, for small gases at GPa). Read at the abstract level only: [1], [3] (supports ppm detection), [5], [6] (supports), [7] (supports in part), [8] (supports in part; optical regime), [11], [12] (both support). [9] could not be judged from its abstract. Details in `04_references/`.

## 7. Methods

Eight topics in `05_methods.md`: synthesis and coating (shell not shown, loading not given); the SAW readout (simple and sound as an excitation, but unable to separate acoustic from electrical loading; no reference device); vapour generation (uncalibrated nominal concentrations); data processing (response defined against a preceding baseline, good; absolute value and no noise figure, gap); fitting and statistics (fits reproduce, no uncertainties); controls (none); consistency (mostly consistent, listed exceptions); availability (none stated).

## 8. What would settle the open questions

Smallest set resolving the Major findings (marked *):
1. * Three or more independently coated devices per coating with matched, measured loading, repeat exposures at each concentration, defined error bars and fits with uncertainties (I-1).
2. * A bare-device exposure and an N2-to-N2 blank at the readout frequency, with a stated noise and drift figure; refit with an offset term (I-1).
3. * EDS mapping or TEM cross-sections of the core-shell particles, Zn:Co ratio and yield (I-2).
4. S-parameter spectra under exposure with an equivalent-circuit fit; a reference device (minor point on "demonstrate", section 4).
5. * A held-out classification of vapour and concentration, with mixtures and a humidity series (I-3).
6. Independent verification of the vapour concentrations at 0.5, 5 and 20 ppm.
7. Time traces with response and recovery times; a detection limit.
8. A physically mixed ZIF-8 plus ZIF-67 control coating.
9. Equilibrium uptake of each film at the same pressures, to test the Freundlich picture.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: devices coated with core–shell ZIF-8@ZIF-67 | established in part (a Co-containing ZIF grown on ZIF-8 seeds; shell not shown) |
| B-01: sublinear power laws | established |
| B-03: shell reverses the exponent ordering | established in part (ordering differs between the two devices; attribution and exponent values not) |
| C-03: architecture modifies amplitude and scaling | established in part (the two devices differ; cause not shown) |
| F-01: exponent as a discrimination signature | established in part (exponents differ between analytes; no discrimination test) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | devices coated with core–shell ZIF-8@ZIF-67 | 2 | Partially Supported | Major | Medium |
| A-02 | k²_eff 6.52 ± 0.46%, Q 42.1 ± 2.1 | 1 | Unsupported | Minor | Medium |
| A-03 | RF features retained after coating | 1 | Partially Supported | Minor | Medium |
| A-04 | VOC concentrations 0.5 to 20 ppm | 1 | Partially Supported | Minor | Medium |
| A-05 | S21 read at 301 MHz near the dip | 1 | Supported | none | Medium |
| B-01 | sublinear power-law response | 1 | Supported | none | Medium |
| B-02 | fitted exponent values | 2 | Supported | none | Medium |
| B-03 | shell reverses the exponent ordering | 2 | Partially Supported | Major | Medium |
| B-04 | methanol crossover near 4.3 ppm | 1 | Supported | none | Medium |
| C-01 | acetone 1.8-fold and 2.5-fold | 2 | Partially Supported | Minor | Medium |
| C-02 | 4.8-fold local sensitivity at 1 ppm | 2 | Supported | none | Medium |
| C-03 | architecture modifies amplitude and scaling | 2 | Partially Supported | Major | Medium |
| C-04 | 4.8-fold and 2.24-fold in the conclusion | 1 | Supported | none | Medium |
| D-01 | larger amplitude, comparable phase | 1 | Supported | none | Medium |
| D-02 | methanol behaviour in Table II | 1 | Partially Supported | Minor | Medium |
| E-01 | Freundlich basis for sublinearity | 2 | Unsupported | Minor | Medium |
| E-02 | adsorption plus electrical-loading interpretation | 2 | Partially Supported | Minor | Medium |
| E-03 | "demonstrate" architecture reshapes electrical signatures | 2 | Partially Supported | Minor | Medium |
| E-04 | exponent as a fundamental characteristic | 2 | Partially Supported | Minor | Medium |
| F-01 | exponent as a discrimination signature | 2 | Partially Supported | Major | Medium |
| F-02 | real-time environmental monitoring | 2 | Unsupported | Minor | High |
| F-03 | similar magnitudes conceal different scaling | 1 | Supported | none | Medium |
| G-01 | ppm SAW detection [3], [4] | 1 | Partially Supported | Minor | Medium |
| G-02 | capacity does not give discrimination [2] | 1 | Supported | none | Medium |
| G-03 | ZIF-8 pore and window sizes [10] | 1 | Supported | none | High |
| G-04 | linker rotation [10], [11] | 1 | Supported | none | High |
| G-05 | multiple adsorption sites [10] | 1 | Supported | none | High |
| G-06 | ZIF-8@ZIF-67 interface [8] | 1 | Partially Supported | Minor | Medium |
| G-07 | capacitance and equivalent charge [9] | 1 | Cannot Evaluate | Minor | Low |
| G-08 | electrical loading and SAW [6] | 1 | Supported | none | Medium |
| G-09 | MOF adsorption changes capacitance [7] | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Matavž et al., Nat. Commun. 16, 8347 (2025) [2], doi:10.1038/s41467-025-64199-z | full_text | confirmed |
| C-002 | Paschke et al., ACS Sens. 2, 740 (2017) [3], doi:10.1021/acssensors.7b00014 | abstract | confirmed |
| C-003 | Peng et al., ACS Sens. 8, 2471 (2023) [1], doi:10.1021/acssensors.3c00362 | abstract | confirmed |
| C-004 | Devkota et al., Nanoscale 10, 8075 (2018) [4], doi:10.1039/C7NR09536H | full_text | confirmed |
| C-005 | Zhou et al., ACS Sens. 10, 804 (2025) [5], doi:10.1021/acssensors.4c02344 | abstract | confirmed |
| C-006 | Chappanda et al., Sensors 18, 3898 (2018) [7], doi:10.3390/s18113898 | abstract | confirmed |
| C-007 | Kong et al., ACS Appl. Electron. Mater. 6, 3901 (2024) [8], doi:10.1021/acsaelm.4c00390 | abstract | confirmed |
| C-008 | Prashanthi et al., Nano Lett. 15, 5658 (2015) [9], doi:10.1021/acs.nanolett.5b02557 | abstract | unverified |
| C-009 | Fan et al., IEEE TUFFC 58, 451 (2011) [6], doi:10.1109/TUFFC.2011.1822 | abstract | confirmed |
| C-010 | Hobday et al., Nat. Commun. 9, 1429 (2018) [10], doi:10.1038/s41467-018-03878-6 | full_text | confirmed |
| C-011 | Tang et al., J. Am. Chem. Soc. 137, 1572 (2015) (not cited by the paper), doi:10.1021/ja511539a | abstract | confirmed |
| C-012 | Fairen-Jimenez et al., J. Am. Chem. Soc. 133, 8900 (2011) [11], doi:10.1021/ja202154j | abstract | confirmed |
| C-013 | Gee et al., J. Phys. Chem. C 117, 3169 (2013) [12], doi:10.1021/jp312489w | abstract | confirmed |

## Appendix C: Limits of this review

- Fig. 3 is an embedded raster of 568 x 513 pixels; values were read to about ±0.002 and I had no access to the underlying data. My exponent uncertainties are regression standard errors of these readings and exclude read-off error, repeatability and device-to-device variation.
- The offset sensitivity (I-1) uses offsets I chose; the paper does not report any noise or drift figure.
- The series-capacitor estimate (section 4, "demonstrate") assumes a simple model of the single-IDT transmission and ignores the motional branch; it is an order-of-magnitude check, not a fit.
- The vapour pressures used for relative-pressure estimates (about 17 kPa for methanol and 31 kPa for acetone) are recalled and were not looked up in this run.
- References [1], [3], [5], [6], [7], [8], [9], [11], [12] were read at the abstract level only (the publisher hosts were not reachable or are behind subscriptions); [9] could not be judged from its abstract and is unverified. [2], [4] and [10] were read in full. Tang et al. (C-011) is not cited by the paper and is used for context.
- No supplementary material, data or code exists for the paper; the review cannot reanalyse the raw S21 traces.
