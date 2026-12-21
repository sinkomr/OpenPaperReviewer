# Phase 5: Methods deep-dive

## Topic 1: THz emission symmetry tests as used to assign the mechanism

**What the paper does.** Pump linear-polarization angle (0-90°) and helicity (LP, LCP, RCP) at 10 K, 7 T (Fig. 1e); field reversal ±7 T (Fig. 1f); sample flipping (pump from film side vs substrate side) at ±7 T (Fig. 1f). The flip test is shown in one configuration (apparently easy plane) at 10 K only.

**What standard practice requires.** For ANE emission from a single magnetic film, the cited method source separates mechanisms by four configurations: two pump directions × two sample sides [C-001]. Flipping alone distinguishes interfacial (ISHE, interface-gradient ANE) from bulk-like mechanisms, but not bulk-gradient ANE from ultrafast-demagnetization dipole radiation, which both keep polarity on flipping [C-001]. Establishing which gradient regime applies needs a thickness series or a thermal model with the film's optical and thermal constants [C-001, C-002].

**Assessment.** Sound for what it excludes: the polarization and helicity tests are complete over the relevant angle range, field reversal is clean, and the flip test excludes cap ISHE. Gap: the test that singles out ANE (pump-direction reversal) is absent, the 30-nm film is only about 1.4 penetration depths thick, and the flip test is not repeated in the hard-axis configuration or at 300 K.

**Claims affected.** B-09, B-11, B-12, C-05, D-07, F-03.

**What would close it.** Bidirectional-pump measurements (pump from front and back at fixed sample orientation) in both field configurations, ideally on a thickness series (for example 10-60 nm).

## Topic 2: Controls for ordinary and nonmagnetic contributions

**What the paper does.** A bare MgO substrate at 7 T (Fig. 1c). The zero-field signal excludes ordinary Nernst at B = 0 (B-10). Field-even signals are analysed separately (Fig. 2).

**What standard practice requires.** Attributing a transverse thermoelectric signal to a particular source requires estimating ordinary-carrier contributions (T-THERMAL-TRANSPORT item 7; P-34). The authors' related work shows that thin metal films, including W, emit large field-linear photo-Nernst THz at 10 K and 7 T [C-007], so a control with the same cap on a nonmagnetic or bare substrate is the direct check (P-45).

**Assessment.** Gap. The MgO control lacks the MgO/W cap and is shown at one field only. The field-linear hard-axis signal (C-05) and the high-field rise in the easy-plane loop (C-03) have no ordinary-Nernst control.

**Claims affected.** B-03, C-03, C-05.

**What would close it.** MgO(2 nm)/W(1 nm) on MgO(110) measured under identical conditions at ±7 T in both orientations; Eodd of the bare substrate.

## Topic 3: Sample preparation and characterization

**What the paper does.** Sputtered 30-nm Mn2.86Ga on MgO(110); ICP composition; symmetric XRD (Fig. 1b). No growth parameters, thickness calibration, φ scan, strain, magnetometry or transport on the film.

**What standard practice requires.** Growth conditions, thickness calibration and composition measured on the film (P-24 to P-26); epitaxy supported by more than a 2θ scan (P-31); characterization supporting a claim taken on the film that shows the effect (P-41). Comparable Mn3Ga film work reports φ scans, TEM, magnetometry and Hall data on the films studied [C-005].

**Assessment.** Gap. Orientation is adequately shown (A-02), but the film's magnetic state (net moment, M(T), any low-T transition) is taken from references on other compositions or forms. This matters because the Mn-rich composition is where a ferromagnetic-like low-temperature state is reported in bulk [C-008], and film moments can be several times bulk [C-005]; the exclusion of demagnetization radiation (B-11) and the octupole-vs-magnetization claim (D-07) depend on it.

**Claims affected.** A-01, A-02, B-11, D-07, E-07, F-01.

**What would close it.** M(H) at 10 and 300 K and M(T) of the same film; φ scan; X-ray reflectivity for thickness; growth parameters.

## Topic 4: Data processing and amplitude extraction

**What the paper does.** Field-odd and field-even parts from opposite sweep branches (Fig. 2); "peak amplitude" vs field (Fig. 2c,d) and vs azimuth (Fig. 3); peak-to-peak vs temperature (Fig. 4b, raw Ey at one polarity); sinusoidal fits (Fig. 3a) and unfitted reference curves (Fig. 3b).

**What standard practice requires.** Each step described well enough to repeat (P-9), with the processed quantity matched to the claim; fits stated and judged by residuals (P-38, P-39).

**Assessment.** Partly sound: the odd/even decomposition with both sweep branches is the appropriate analysis and raw waveforms are shown (Figs. 1, 2a,b, 4a). Gaps: the delay at which "peak amplitude" is taken is not stated, and Fig. 2d (Eeven about 1.8 a.u. at φ = 90°) does not match the 0-T Ey at φ = 90° in Fig. 3a (about -0.4 a.u.) unless different delays are used; the 0-T azimuthal data (Fig. 3a) and the temperature dependence (Fig. 4b) use raw signals that include the crystal-locked Eeven, which is comparable to Eodd in the hard-axis orientation; Fig. 3b is compared with reference curves rather than a model fit that includes the canting term from the c-axis field component.

**Claims affected.** D-01, D-04, D-05, D-08, E-02, E-07.

**What would close it.** State the extraction delay; repeat azimuthal and temperature series at ±B and plot Eodd and Eeven; fit Fig. 3b with the full model.

## Topic 5: Calibration and sample environment

**What the paper does.** Wire-grid polarizers select Ex and Ey; ZnTe(110) EO detection; φ from a piezo rotation stage; split-coil magnet up to 7 T.

**What standard practice requires.** Calibration of the relative Ex/Ey sensitivity (EO response of (110) ZnTe depends on the THz polarization relative to its axes) and of the φ zero (P-5, P-46); field and thermal history stated for each data set, especially for zero-field scans (P-36).

**Assessment.** Gap (disclosure). The unequal Ex and Ey amplitudes at 0 T and the 25-30° offset in Fig. 3a cannot be judged without these. The magnet's remanent field is not stated, but it is unlikely to matter against a 0.4 T coercive field.

**Claims affected.** D-01, D-08.

**What would close it.** Describe the Ex/Ey calibration (for example by rotating a known linearly polarized THz source), the φ zero reference and the magnetization history before each 0-T scan.

## Topic 6: Uncertainty, statistics and replication

**What the paper does.** No error bars or uncertainties on any quantity; scatter in Figs. 2-4 is visibly small. The number of films measured is not stated; all data appear to come from one 30-nm film.

**What standard practice requires.** Uncertainties on extracted quantities (P-3, P-4); number of independent samples and whether results reproduce (P-20, P-40).

**Assessment.** Gap. The headline observations are large compared with the visible scatter, so the missing error bars do not change any verdict, but quoted values (0.4 T, 34%, 24%, 16%, 190 K, x = 0.14) carry no uncertainty and reproducibility on a second film is not shown.

**Claims affected.** C-01, E-02, E-06 (none changed).

**What would close it.** Error bars from repeated scans; a second film, preferably of different thickness (which also serves Topic 1).

## Topic 7: Data availability

**What the paper does.** "available from the corresponding authors upon reasonable request"; no code statement.

**What standard practice requires.** Data in a public repository where possible (P-1).

**Assessment.** Gap (common practice in the field, but it prevents checking Q-4 and Q-5 directly).

**Claims affected.** none directly.

**What would close it.** Deposit the waveforms and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 4 |
| P-3 | Uncertainties stated | departs | Topic 6; C-01, E-02 |
| P-4 | Uncertainties propagated | departs | Topic 6 |
| P-5 | Calibration described | departs | Topic 5; D-01 |
| P-6 | Control where effect absent | complies | B-01, B-03; Topic 2 (partial: no cap control) |
| P-7 | Protection against expectation | not applicable | no allocation or blinding is customary for this measurement |
| P-8 | Alternatives tested | departs | Topic 1, 2; B-11, B-12, C-05 |
| P-9 | Processing steps described | departs | Topic 4 |
| P-10 | Unprocessed data shown | complies | Figs. 1, 2a,b, 4a |
| P-11 | Robustness to processing | not enough detail to tell | Topic 4; D-04 |
| P-12 | Tier-3 evidence strength | not applicable | no tier-3 claim |
| P-13 | Independent lines of evidence | departs | B-12, D-07 (THz emission only) |
| P-14 | Conclusions matched to results | departs | F-03, D-08 |
| P-15 | Values beyond established limits | complies | no such values |
| P-16 | Same value everywhere | complies | 0.4 T, 34%, 24%/16%, 190 K consistent across text and figures |
| P-17 | Numbers recomputable | complies | C-01, E-02 recomputed |
| P-18 | Figures show what text says | departs | D-01 offset, D-04 minima, D-05 Ex extremes |
| P-19 | Separate measurements show different data | complies | Figs. 1c, 1e, 1f, 4a differ in detail |
| P-20 | Number of samples stated | departs | Topic 6 |
| P-21 | Effect sizes with uncertainties | departs | Topic 6 |
| P-22 | Analysis choices disclosed | departs | Topic 4 (extraction delay) |
| P-23 | Scatter fits the measurement | not enough detail to tell | no noise level stated; scatter small |
| P-24 | Growth conditions | departs | A-01; Topic 3 |
| P-25 | Thickness determination | departs | A-01; Topic 3 |
| P-26 | Composition on film | not enough detail to tell | A-01 |
| P-27 | Strain state | departs | E-07; Topic 3 |
| P-28 | Signal from film not substrate/cap | complies | B-08 (ISHE excluded); Topic 2 for ordinary Nernst in cap |
| P-29 | Peaks assigned | complies | A-02 |
| P-30 | Undetected phases or orientations | departs | A-02, C-09 (tilted-grain fraction not estimated) |
| P-31 | Epitaxy beyond 2θ | departs | A-02 |
| P-32 | Composition measured on samples | not enough detail to tell | A-01 |
| P-33 | ICP procedure | departs | A-01 |
| P-34 | Ordinary contributions excluded | departs | C-03, C-05; Topic 2 |
| P-35 | Field at sample near zero | not enough detail to tell | B-02; Topic 5 |
| P-36 | Field and thermal history | departs | D-01, D-08; Topic 5 |
| P-37 | Sweep direction and rate | complies | Fig. 2c,d both branches (rate not stated) |
| P-38 | Model stated and justified | departs | D-03, D-05; Topic 4 |
| P-39 | Residuals shown | departs | D-03, D-05 |
| P-40 | Number of films, replication | departs | Topic 6 |
| P-41 | Characterization on the same film | departs | B-11, E-07, F-01; Topic 3 |
| P-42 | Anomalous vs ordinary transverse response | departs | C-05, E-05 |
| P-43 | Pump-direction reversal | departs | B-09, B-12; Topic 1 |
| P-44 | Gradient regime for this thickness | departs | B-09; Topic 1 |
| P-45 | Cap-only or nonmagnetic control | departs | C-03, C-05; Topic 2 |
| P-46 | Ex/Ey cross-calibration | not enough detail to tell | D-01; Topic 5 |
| P-47 | Film magnetization for demagnetization bound | departs | B-11, D-07; Topic 3 |

## Effect on verdicts

No verdict changed.
