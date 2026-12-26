# 05 Methods deep-dive

## Topic 1: ToF-SIMS signal and matrix effects

**What the paper does.** Dual-beam profiling (500 eV Cs⁺, 25 keV Bi₃⁺), intensities divided by total secondary ions; TaOH⁻ is read as hydroxyl content (pp. 3–7).

**What standard practice requires.** Ion yields depend on the surrounding matrix and on implanted Cs, with artefacts at interfaces [C-009]; concentrations need matrix-matched standards or a matrix-independent cross-check.

**Assessment.** Gap. Comparing surfaces with near-identical oxide matrices (native, CMP) is reasonably sound as a signal comparison. Reading depth shape or oxide-against-nitride contrast as hydroxyl amount is not. OH⁻ was analysed but is not shown.

**Claims affected.** C-02, C-06, E-02, E-07

**What would close it.** OH⁻, O⁻, Ta⁻ and Cs-cluster profiles; standards or ERDA; D-labelled exposure.

## Topic 2: Depth scale and agreement between techniques

**What the paper does.** Fig. 2 and Fig. 4 give "depth" in nm; the calibration is not stated. TEM (Fig. 3) and ARXPS (Fig. 1) are used to name the SIMS regions.

**What standard practice requires.** Sputter rates calibrated per material and checked against TEM [unverified judgement, P-22].

**Assessment.** Gap. On the plotted axis the native TaOH⁻ maximum (4.2 ± 0.1 nm) lies about 1 nm beyond the TEM oxide (3.2 ± 0.3 nm). Either the axis is offset or the maximum is at or below the oxide–metal interface. ARXPS gives no depth in nm. As a rough estimate only, a uniform-overlayer model sin θ·ln(1 + y/R) applied to Fig. 1b, with y the oxide-to-metal ratio, an assumed R ≈ 2 and assumed λ ≈ 2.2 nm, gives 1.3–1.8 nm if the bars are read as area ratios; R, λ and the meaning of the bars are not given in the paper, so no verdict rests on this.

**Claims affected.** C-02, C-03, B-06

**What would close it.** State the calibration and put TEM, XPS model and SIMS on one axis.

## Topic 3: Controls, samples and replication

**What the paper does.** Four surfaces listed; one profile and one image per surface shown; wafer-edge agreement asserted (p. 5).

**What standard practice requires.** A zero-air-exposure control for an air-exposure claim; replicates with scatter.

**Assessment.** Gap. Sample (iii), the immediately capped control, has no data. The capped native sample of Fig. 4 is not listed. CMP air time is given only on p. 7 and in Fig. 5, not in the methods. No counts or error bars. Capping both Fig. 4 samples alike is sound.

**Claims affected.** A-02, C-05, E-03, E-07

**What would close it.** Show sample (iii), edge dies and repeats; tabulate samples.

## Topic 4: XPS fitting and quantification

**What the paper does.** Shirley background, constrained doublets (1.91 eV, 4:3), line shapes and width limits stated (p. 3).

**What standard practice requires.** Components, residuals and positions shown; a layer model for depth statements.

**Assessment.** Sound as a description of constraints and for the qualitative ordering; gap in that no fit is shown, the sample is not named, "relative intensity" is not defined as height or area, and the O 1s, N 1s and C 1s data are not shown.

**Claims affected.** B-01, B-02, B-03, B-06, E-06

**What would close it.** Show the fits and the other core levels.

## Topic 5: TEM

**What the paper does.** HR-TEM of FIB lamellae with protective carbon (p. 4).

**What standard practice requires.** Several measurement locations with a stated interface criterion [C-011].

**Assessment.** Sound for an approximate 3 nm oxide; gap for uniformity and roughness statements (one field each, faint upper boundary in Fig. 3a, no before-nitridization image).

**Claims affected.** D-01, D-02, D-03, D-04

**What would close it.** Multi-location statistics or AFM.

## Topic 6: Link to microwave loss

**What the paper does.** No resonator, qubit or TLS measurement; the Conclusions name it as future work.

**What standard practice requires.** A device measurement before a loss mechanism is called probable.

**Assessment.** Gap. All statements about TLS and coherence rest on literature and on the assumption that the measured species is the lossy one.

**Claims affected.** F-04, F-05, F-06

**What would close it.** Loss tangent against measured hydrogen areal density.

## Topic 7: Availability

**What the paper does.** Data on request (p. 8); no supplement.

**What standard practice requires.** Deposited raw profiles and spectra.

**Assessment.** Gap: a headline rests on profiles only available on request.

**Claims affected.** C-02, C-06, E-02

**What would close it.** Deposit raw SIMS counts, total ion counts and XPS spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | analysis repeatable | not enough detail to tell | Topics 1, 2, 4 |
| P-3 | same samples everywhere | departs | A-02; Topic 3 |
| P-4 | numbers recomputable | complies | C-04, E-01 |
| P-5 | figures match text | departs | B-05 |
| P-6 | separate data | complies | A-02 |
| P-7 | absence controls | departs | E-03 |
| P-8 | blinding or rules | not enough detail to tell | E-07 |
| P-9 | alternatives measured | departs | C-02, E-02 |
| P-10 | processing stated | not enough detail to tell | Topic 1 |
| P-11 | raw data shown | departs | Topic 7 |
| P-12 | robust to processing | not enough detail to tell | C-02, E-07 |
| P-13 | independent lines | departs | C-02, F-05 |
| P-14 | conclusions match results | departs | F-04, F-06 |
| P-15 | values beyond limits | complies | none found |
| P-16 | sample numbers | departs | Topic 3 |
| P-17 | effect uncertainty | departs | C-04, E-07 |
| P-18 | scatter plausible | complies | Fig. 2 point scatter is visible |
| P-19 | uncertainties | departs | D-01, E-07 |
| P-20 | calibration | departs | Topic 2 |
| P-21 | SIMS matrix effects | departs | Topic 1 |
| P-22 | SIMS depth calibration | departs | Topic 2 |
| P-23 | hydrogen background | departs | C-02, E-02 |
| P-24 | XPS fits shown | departs | B-03 |
| P-25 | Ta oxide model compared | departs | B-03, B-06 |
| P-26 | TEM measurement rule | departs | D-01, D-03 |

## Effect on verdicts

No verdict changed.
