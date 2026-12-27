# Review of "Investigating Thermal Boundary Conductance in Monolayer Transition Metal Dichalcogenides: A Systematic Comparison of Advanced Nanoscale Thermometry Techniques"

| | |
|---|---|
| Paper | arXiv:2611.26129v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary sections (S1 to S20) that the paper cites were not available, so claims resting only on them could not be evaluated.

## 1. Summary

The paper measures heat conductance between four monolayer transition metal dichalcogenides and sapphire with Raman thermometry, scanning thermal microscopy (SThM) and frequency-domain thermoreflectance (FDTR). It shows convincingly that the three analyses give different numbers and different material orderings on what is described as the same flakes. It does not show what the interface conductance is, or why the methods differ. The most important reason is that FDTR measures an Au-coated stack with an extra interface. If the lower interface were unchanged, series addition would put its conductance at or above the FDTR value, about ten times the Raman and SThM values for WS2. An added series interface cannot by itself raise the measured conductance, and the paper's further suggestion, that gold modifies the monolayer contact, is not tested against the other methods.

**In plain language.** The authors timed the escape of heat from one-atom-thick-layer materials in three ways. The three ways disagree, sometimes by a factor of ten. The paper offers several possible reasons but tests none of them decisively, so its numbers should not yet be used as reference values.

## 2. What the paper establishes

- The three analyses give different magnitudes and material trends, by far more than the error bars (E-02).
- Monolayer flakes of at least some materials are large enough for all three methods, and the same flakes are stated to be used (A-01, A-04).
- Raman calibration slopes are measured for all four materials, and the selenides show a smaller temperature rise per absorbed power than the sulphides (B-01, B-02).
- SThM resolves a signal difference between monolayer and substrate (C-02).
- An Au/sapphire reference region on the same substrate gives 27.2 MW/m2/K (D-01), and the raw FDTR phase orders the materials as the fits do (D-04).
- The literature spread is more than an order of magnitude (E-07).
- The SThM value is close to one earlier SThM study, on a different substrate (C-07).

## 3. Main problems

No finding is rated Critical.

### 3.2 Major

#### I-1: The three techniques are not shown to measure the same quantity (A-05, E-01)

FDTR yields an effective conductance of Au/TMD, monolayer and TMD/sapphire in series (Eq. 6), on a flake that has had 100 nm of Au evaporated on it. Raman and SThM probe bare flakes, one in vacuum and one in air. The paper says the FDTR values should be read with the extra Au/TMD boundary in mind. But a series resistance can only lower the effective value. So Au changes the lower interface (the paper suggests charge transfer or diffusion), or at least one method is biased, or the methods probe different resistances (for example an internal phonon resistance under direct heating [C-005]). Au evaporation is reported to damage monolayer MoS2 [C-006]. Raman after Au removal, or FDTR with a transferred transducer, would decide.

#### I-2: Raman-derived values rest on unstated inputs (B-04)

The main text gives no laser spot radius, absorptance values or their uncertainties. Fig. 5 spans 1.1 to 15.2 MW/m2/K, with bars up to 52%. The absorbed power and spot size are said to be measured (p. 9), but their values are needed to reproduce the conversion. State the inputs and propagate them.

#### I-3: SThM values depend on an untested calibration and fitted contact parameters (C-01, C-03)

A three-constant curve (Eq. 3) is fitted to three calibration points (Fig. 3b), and several monolayer points lie below the lowest of them. In the MoS2 example the probe contact conductance (6.5) is of the same order as the conductance being extracted (4.6). More calibration standards and propagation of contact radius and contact conductance are needed.

#### I-4: The conclusion of small SThM variation is too strong (C-04)

SThM values span 1.3 to 5.5, a factor of 4.2, against 1.5 for FDTR. The narrower statement, that SThM varies less than Raman, holds. SThM is also not intermediate for the selenides.

#### I-5: FDTR material values and uncertainties are not established (D-02, D-05)

The sensitivity analysis leaves out Au thickness and heat capacity, which a reviewer estimate finds as influential as the conductance. The error bars are described only as coming from repeated measurements. Fig. 5 reads 15.0, 12.9, 11.9 and 10.25, while the text gives 14.5, 12.7, 11.5 and 9.8 (and 14.4 and 10.8 on p. 13). In the reviewer's simplified model (assumed material constants and spot size), the phase curves of Fig. 4b do not give a frequency-independent conductance per sample. This last point is a flag for an expert to check, not a demonstrated error: the same model does not reproduce the absolute phase of the bare reference. Overlaid fits, residuals and fixed inputs would settle it. Values of order 10 MW/m2/K for the Au-coated stacks are supported.

#### I-6: Causes of the differences are proposed, not identified (E-03, E-04)

Radiative loss, expansion mismatch, strain, phonon non-equilibrium, tip wear and Au interaction are offered as causes. The checks reported (mode comparison, focus position, FWHM thermometry, TEM) rest on an unavailable supplement and do not account for the size of the differences between methods. The practical list of pitfalls is useful; the values are not yet a benchmark.

## 4. Minor and cosmetic points

- p. 14: less effective heating gives a lower, not higher, power slope (B-07); radiative loss is not quantified (B-08).
- p. 15: SThM is below Raman for the selenides, not the sulphides (C-05).
- p. 17: selenide Raman values are not in the low range, per p. 14 (E-06).
- The monolayer resistance term is 25 to 3300 times smaller than the interface terms, not at least 100, and its unit is inverted (D-03).
- The paper omits that its cited source reports Au damage to MoS2 (D-08).
- Raman and FDTR selenide agreement is within large errors and compares different quantities (B-06); sulphide caution applies to selenides too (B-13).
- The expansion-mismatch explanation does not single out the sulphides (B-09): against sapphire at 7.3 to 8.1 ppm/K (20 to 800 C means) [C-002], their differences (0.6 to 2.0 ppm/K) are not clearly larger than that of WSe2 (1.4 to 2.2, with +/-3.2 on its own value [C-001]).
- MD exceeds the measured values except Raman WSe2, which is comparable (F-03).
- The overlap explanation of the simulated trend rests on the unavailable S20 (F-02).
- The mass explanation for SThM and the carrier explanation for FDTR are untested (C-06, D-06), as is the defect explanation for the MD excess (F-04).
- Not evaluable from the material available: A-02, A-03, A-06, B-03, B-05, B-10, B-11, B-12, D-07, E-09, F-01, F-02.
- References: the bracket [65-67] on p. 16 does not match the sentence; "Wu et al.57" should cite [72]; ref. [77] is in Acta Materialia; Eq. 3 prints C0 as a second "A"; there is no Eq. 2.

## 6. References

Schauble et al. supports the no-strain statement but also reports Au damage (ref_73). Ahn et al. supports the WSe2 match with a large uncertainty (ref_60). Frausto-Avila et al. supports the comparison, on SiO2 (ref_7). Yalon et al. and Hunter et al. support their general use (ref_25, ref_20). Brown et al. supports the metal dependence (ref_16). The specific numbers taken from Xue et al., Velicky et al. and Wu et al. could not be checked (ref_61, ref_74, ref_72). The Au/sapphire values attributed to Stoner and Maris (45) and Jeong et al. (65) were not verified.

## 7. Methods

Sound practice: shared flakes by design, a temperature calibration for every material, two SThM acquisition modes and a bare reference region for FDTR. Gaps: missing spot sizes and absorptance, an SThM calibration with no redundancy, an incomplete FDTR sensitivity analysis, no control for the effect of the transducer, undefined error bars for some methods, and no supplement or data.

## 8. What would settle the open questions

The first two would resolve the main findings.

1. Raman (and SThM) on the same positions before Au deposition and after its removal, or FDTR with a transferred transducer.
2. Full input tables and propagated uncertainties for all three methods, with spot sizes and absorptance.
3. FDTR fits and residuals for every sample, with measured Au thickness.
4. SThM calibration with more standards in 0.5 to 3 W/m/K.
5. Release of S1 to S20 and the raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: shared samples allow direct comparison | established in part |
| B-04: Raman values 1 to 15 | established in part |
| C-03: SThM values 1.3 to 5.5 | established in part |
| C-04: small SThM material variation | established in part |
| D-05: FDTR values 9.8 to 14.5 | established in part |
| E-01: dependence on technique and pathway | established in part |
| E-02: trends differ between techniques | established |
| E-03: origins of differences elucidated | established in part |
| E-04: benchmark and guidance | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Large monolayers obtained | 1 | Supported |  | Medium |
| A-02 | Surface roughness | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Monolayer thickness confirmed | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Same flakes used for all three techniques | 1 | Supported |  | Medium |
| A-05 | Direct comparison of the three approaches | 2 | Partially Supported | Major | Medium |
| A-06 | Time-related contamination excluded | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Temperature calibration slopes | 1 | Supported |  | High |
| B-02 | Power slopes and heating | 2 | Supported |  | High |
| B-03 | Model insensitive to in-plane conductivity | 2 | Cannot Evaluate | Minor | Medium |
| B-04 | Raman TBC values | 2 | Partially Supported | Major | Medium |
| B-05 | Trend reproduced on a second sample set | 2 | Cannot Evaluate | Minor | Medium |
| B-06 | Raman and FDTR agree for selenides | 2 | Partially Supported | Minor | Medium |
| B-07 | Sign of the radiative-recombination effect | 1 | Contradicted | Minor | High |
| B-08 | Radiative recombination explains high selenide TBC | 2 | Unsupported | Minor | Medium |
| B-09 | Thermal-expansion mismatch explains low sulphide TBC | 2 | Unsupported | Minor | Medium |
| B-10 | A1g/E2g slopes show non-thermal shift in MoS2 | 2 | Cannot Evaluate | Minor | Medium |
| B-11 | Focus position has small effect | 1 | Cannot Evaluate | Minor | Medium |
| B-12 | FWHM thermometry gives lower TBC | 1 | Cannot Evaluate | Minor | Medium |
| B-13 | Sulphide Raman results carry large uncertainties | 2 | Partially Supported | Minor | Medium |
| C-01 | SThM calibration curve | 2 | Partially Supported | Major | High |
| C-02 | Scan contrast resolves monolayer | 1 | Supported |  | High |
| C-03 | SThM TBC values | 2 | Partially Supported | Major | Medium |
| C-04 | Small SThM material variation | 2 | Partially Supported | Major | High |
| C-05 | SThM lower than sulphide Raman | 1 | Contradicted | Minor | High |
| C-06 | Mo higher than W attributed to mass | 2 | Unsupported | Minor | Medium |
| C-07 | SThM comparable to earlier SThM study | 1 | Supported |  | High |
| D-01 | Au/sapphire reference value | 1 | Supported |  | Medium |
| D-02 | Single-parameter model and its sensitivity | 2 | Partially Supported | Major | Medium |
| D-03 | Monolayer cross-plane resistance negligible | 1 | Partially Supported | Minor | High |
| D-04 | Raw phase shows same material trend | 1 | Supported |  | Medium |
| D-05 | FDTR effective TBC values | 2 | Partially Supported | Major | Medium |
| D-06 | Carriers from Au raise apparent TBC | 2 | Unsupported | Minor | Medium |
| D-07 | No visible Au diffusion | 1 | Cannot Evaluate | Minor | Medium |
| D-08 | Metal deposition leaves no strain (ref. 73) | 1 | Partially Supported | Minor | High |
| E-01 | Measured TBC depends on technique and pathway | 2 | Partially Supported | Major | Medium |
| E-02 | Material trends differ between techniques | 2 | Supported |  | High |
| E-03 | Origin of differences elucidated | 2 | Partially Supported | Major | Medium |
| E-04 | Benchmark and practical guidance | 2 | Partially Supported | Major | Medium |
| E-05 | No prior systematic study | 2 | Supported |  | Low |
| E-06 | Values low relative to literature | 1 | Contradicted | Minor | High |
| E-07 | Literature spread exceeds an order of magnitude | 1 | Supported |  | High |
| E-08 | Fabrication defects lower TBC | 1 | Supported |  | Medium |
| E-09 | MoS2 on SiO2 comparison | 2 | Cannot Evaluate | Minor | Medium |
| F-01 | MD TBC values | 2 | Cannot Evaluate | Minor | Medium |
| F-02 | Overlap and spacing govern material variation | 2 | Cannot Evaluate | Minor | Medium |
| F-03 | MD overestimates all experiments | 1 | Partially Supported | Minor | High |
| F-04 | Overestimate due to perfect interface | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ahn et al. (2017) | full_text | confirmed |
| C-002 | Yim and Paff (1974) | abstract | confirmed |
| C-003 | Frausto-Avila et al. (2022) | full_text | confirmed |
| C-004 | Hunter et al. (2020) | abstract | confirmed |
| C-005 | Yalon et al. (2017) | full_text | confirmed |
| C-006 | Schauble et al. (2020) | full_text | confirmed |
| C-007 | Velicky et al. (2018) | abstract | confirmed |
| C-008 | Wu et al. (2020) | abstract | confirmed |
| C-009 | Brown et al. (2019) | full_text | confirmed |
| C-010 | Li et al. (2019) | abstract | confirmed |
| C-011 | Jeong et al. (2016) | abstract | unverified |
| C-012 | Stoner and Maris (1993) | abstract | unverified |
| C-013 | Yuan et al. (2017) | abstract | confirmed |
| C-014 | Xue et al. (2024) | abstract | confirmed |
| C-015 | Schmidt (2009) | abstract | confirmed |

## Appendix C: Limits of this review

- S1 to S20 were not available; no data are deposited.
- Several sources were read only as abstracts; some publisher and repository hosts were blocked by the network policy.
- The Stoner and Maris and Jeong et al. values that the paper quotes were not verified.
- The FDTR consistency test and the Raman scaling are reviewer estimates with assumed parameters.
- Plot readings carry about 2% uncertainty on Fig. 5 and about 0.7 degrees on Fig. 4b.
- The novelty statement was checked with one search.
