# Review of "Oval-shaped resonance distortion as a signature of quasiparticle heating effect in a niobium superconducting resonator"

| | |
|---|---|
| Paper | arXiv:2607.17791, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper writes a Rothwarf-Taylor model of readout-power quasiparticle heating, predicts an oval resonance locus, and reports measurements of one Nb coplanar-waveguide resonator from 20 mK to 1.1 K. The model algebra is correct and the measured loci do become oval at high power. The quantitative case that quasiparticle heating explains them is not made. The curves "fitted" to the quality-factor data are the model's internal Q ratio, while the points are the measured peak transmission (total Q), which falls faster with power than the model allows for any parameters. No model curve is shown for any measured locus, and the highest-power line shapes have two maxima, which the model cannot produce. The first of these is the most serious.

**In plain language.** A tiny superconducting circuit rings at a microwave frequency, and driving it harder makes it lose more energy and bends its response into an egg shape. That is seen. The paper says extra broken electron pairs, made by the drive, are the main cause. Its comparisons with theory do not show this.

## 2. What the paper establishes

- The model and its quartic equations follow from the stated assumptions, give one physical root, and scale as u ∝ P^(1/3) at high power (A-01, A-02, A-03, A-05). The same quartic appears in the cited 2020 work.
- The model predicts an oval locus (A-06).
- The resonator's frequency is near design, Q rises then falls with bath temperature by a few percent, and the peak rises then falls with power (B-01, B-02, B-05).
- The low-temperature and low-power rises have the sign expected for two-level systems (B-03, B-08).
- The measured loci turn clearly oval at high power (B-09), and above -10 dBm the Q points at all temperatures coincide (C-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The Q fit compares different quantities (C-02, C-04, D-03)

Evaluating 1/(u + Qc/Qother) with Table 1 and Qother/Qc = 1.1 reproduces the dashed curves of Fig.8b (plateaus 0.976, 0.963, 0.945, 0.917): they are Qi/Qc (calculation). The axis reads Qr/Qc, and the points at -10 to 3 dBm equal the linear peak heights of Fig.7a, which the paper's p.5 identifies with Qr/Qc. With Qother/Qc = 1.1, Qr/Qc cannot exceed 0.52, but points reach 0.99. Refitting does not rescue it: from Eqs.7-8, Qr can fall no faster than the cube root of power, yet the points fall by a factor 3.8 between -10 and 5 dBm, where at most 3.2 is possible (calculation). Separately, the per-temperature fit values are said to represent thermal quasiparticles, whose density changes about seven million fold from 0.5 to 1.1 K for Tc = 8 K [C-001, Eq.62], against 1.6 fold in Table 1. The predictive-power statement has no out-of-sample test. A statement of Qc and of how each point was computed, and a like-with-like comparison, would settle it.

#### I-2: Quasiparticle heating is not identified as the primary mechanism (D-05)

The attribution rests on I-1 and I-3. Heating of the chip or cold stages, vortices, weak links and kinetic-inductance nonlinearity also depend on power [C-011]; none is tested, and a loss that rises with absorbed power also distorts the circle [C-001]. The paper notes that other mechanisms may contribute above 0 dBm. A test specific to quasiparticle heating (pulsed readout, film-volume scaling, frequency shift consistent with the inferred density) would be needed.

### 3.2 Major

#### I-3: No demonstrated fit to the distorted resonance (C-01, B-07)

What stands is qualitative: model (Fig.3) and data (Fig.8a) loci turn oval with power. Fig.8a's dashed circles are linear references; no model curve is compared with a measured locus. At 0 and 3 dBm, Fig.7a shows two maxima with a dip; from Eqs.1 and 8, |S21|^2 = (u^2-uth^2)/(gamma u), which has a single maximum for any parameters. The same equations keep the locus height/width below 1.375, and the 0 dBm locus reads 1.50 (calculation). With the fitted Pc and Qother, the model's height/width is 1.10, 1.16, 1.22, 1.25 at -10, -5, 0, 3 dBm against 1.09, 1.29, 1.50, 1.32 measured (read to about ±0.03 or better at 0 dBm), and at -10 dBm its locus is about half as wide as the data. The paper's caveat covers powers above 0 dBm only.

![Measured transmission against readout power](figures/fig7a_two_maxima.png)

*What to look at: the two lowest traces (0 and 3 dBm) each have two humps. From Fig.7a of Sun et al., arXiv:2607.17791v1; cropped and resized.*

It would be resolved by overlaying Eq.8, with one stated parameter set, on the measured complex S21 at every power, with residuals.

#### I-4: What the oval shows and what is new (D-06, D-01)

The oval marks dissipation that grows with absorbed power; it does not by itself select quasiparticle heating. Thomas et al. 2020 [C-001] already derived the same quartic and analysed circle distortion by dissipative nonlinearities, with measured NbN examples; the paper cites it mainly for the analytical treatment. The measured oval in Nb stands.

#### I-5: Corroboration from 20 mK to 1.1 K is qualitative (D-02)

Fits cover 0.5-1.1 K only and are affected by I-1; at 20 mK the comparison is by eye. The qualitative trends stand.

#### I-6: Thermal quasiparticles cannot explain the fall of Q above 0.5 K (B-04)

For Tc near 8 K the thermal loss at 0.7 K is of order exp(-20) = 2e-9 or smaller, against an added loss of 2.0e-6 in Fig.6b (order-of-magnitude calculation). The fall is measured; its cause is open: a low-gap layer, residual two-level behaviour, the aluminium bonds or the package are candidates (speculation). A sweep to several kelvin with a Mattis-Bardeen fit would decide.

#### I-7: The fall of the peak at high power is not yet a quasiparticle signature (B-06)

Loss rising with drive does not say which loss. Thermometry or duty-cycle tests are missing.

## 4. Minor and cosmetic points

- A-04: Qi ∝ Pr^(-1/3), not Pr^(1/3).
- A-07: the phonons come from inelastic, not elastic, scattering.
- C-03: the 0.5 K points still rise by about 2% between -70 and -40 dBm, so two-level loss is shown to be gone only from 0.7 K. A joint fit [C-006] would settle it.
- C-06: a temperature-dependent onset power is not resolved with 10 dB steps.
- D-04: the reader should be told what the 2020 work already covers.
- Fig.8a's dashed curves are not named in the caption; Fig.8b has points at 5 dBm that Figs.7 and 8a do not list.
- No uncertainties, data statement or on-chip power are given.

## 6. References

The cited sources support the general points (readout heating, excess quasiparticles). [20] supports more than the paper says: it already analyses distorted resonance circles. [15] concerns inelastic scattering. [16], [26], [28], [29] support a temperature dependence of Q in other materials or regimes, not a thermal-quasiparticle origin in Nb below 1.1 K. Mattis and Bardeen (1958) was not opened.

## 7. Methods

Sound: correct model algebra, shared global parameters, sweeps in both temperature and power over a wide range. Gaps: no transmission calibration or asymmetry treatment (Fig.5a is strongly asymmetric, Eq.1 is not); Q extraction and Qc not described; power not referred to the chip; one device; no uncertainties; no data availability.

## 8. What would settle the open questions

The first three form the smallest set for the Critical findings and the locus fit.

1. State Qc, the normalisation and the Q extraction; refit the same quantity on both sides.
2. Overlay the model on the complex data at every power, with residuals.
3. A mechanism test: pulsed or swept-rate readout with thermometry, or devices of different film volume.
4. Temperature sweep to 2-4 K with frequency shift and Mattis-Bardeen fit.
5. Finer power steps, repeats and error bars.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: model linking Q to readout power | established |
| C-01: model fits the oval distortion widely | established in part |
| C-02: model fits the Q data | contradicted |
| D-05: quasiparticle heating is the primary source | not established |
| D-06: oval as a signature of heating-dominated regime | established in part |
| D-01: oval identified and confirmed | established in part |
| D-02: data 20 mK-1.1 K corroborate predictions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | A QPH model linking Q to power | 1 | Supported | none | High |
| A-02 | Unique physical root | 1 | Supported | none | High |
| A-03 | Cube-root scaling of u | 1 | Supported | none | High |
| A-04 | Sign of the Qi exponent | 1 | Contradicted | Minor | High |
| A-05 | Crossover moves with temperature | 1 | Supported | none | High |
| A-06 | Model predicts an oval locus | 1 | Supported | none | High |
| A-07 | "Elastic" scattering | 1 | Contradicted | Minor | High |
| B-01 | Resonance frequency | 1 | Supported | none | High |
| B-02 | Temperature turnover | 1 | Supported | none | Medium |
| B-03 | Low-temperature rise and TLS | 1 | Supported | none | Medium |
| B-04 | Thermal quasiparticles above 0.5 K | 2 | Contradicted | Major | Medium |
| B-05 | Peak height against power | 1 | Supported | none | High |
| B-06 | Fall at high power assigned to QPH | 2 | Unsupported | Major | Medium |
| B-07 | Two-maximum line shapes | 2 | Partially Supported | Major | High |
| B-08 | TLS saturation in the circle diameter | 1 | Supported | none | Medium |
| B-09 | Measured loci become oval | 2 | Supported | none | High |
| C-01 | Fit to the oval loci | 2 | Partially Supported | Major | High |
| C-02 | Fit to the extracted Q | 2 | Contradicted | Critical | High |
| C-03 | TLS saturation at 0.5 K | 2 | Partially Supported | Minor | Medium |
| C-04 | Meaning of the Table 1 values | 2 | Contradicted | Major | High |
| C-05 | Common high-power trend | 1 | Supported | none | High |
| C-06 | Shift of the onset power | 2 | Unsupported | Minor | Medium |
| D-01 | Identification and confirmation of the oval | 2 | Partially Supported | Major | High |
| D-02 | Corroboration from 20 mK to 1.1 K | 2 | Partially Supported | Major | Medium |
| D-03 | Predictive power | 2 | Unsupported | Major | High |
| D-04 | State of prior literature | 1 | Partially Supported | Minor | Medium |
| D-05 | QPH as primary mechanism | 2 | Unsupported | Critical | Medium |
| D-06 | Oval as a QPH signature | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. N. Thomas (2020) | full_text | corrected |
| C-002 | T. Guruswamy (2015) | full_text | confirmed |
| C-003 | Z. Sun (2026) | full_text | confirmed |
| C-004 | P. J. de Visser (2010) | abstract | confirmed |
| C-005 | D. J. Goldie and S. Withington (2013) | full_text | confirmed |
| C-006 | A. Alexander (2025) | full_text | confirmed |
| C-007 | X. Li (2025) | full_text | confirmed |
| C-008 | P. B. Fischer and G. Catelani (2024) | full_text | confirmed |
| C-009 | M. S. Khalil (2012) | full_text | confirmed |
| C-010 | S. Probst (2015) | full_text | confirmed |
| C-011 | L. J. Swenson et al. (2013) | full_text | confirmed |
| C-012 | D. C. Mattis and J. Bardeen (1958) | metadata | unverified |

## Appendix C: Limits of this review

- Mattis and Bardeen (1958) was not opened. de Visser et al. (2010) was read as an abstract only (repository host refused by network policy).
- All other sources were read as arXiv versions, and only the relevant passages; published versions were not compared.
- Values from figures were read by eye from 400-600 dpi renders; the raw S21 data are not available.
- The model was re-solved numerically by the reviewer; the authors' code is not available.
- The two-maxima and fitted-quantity findings rest on the figures as printed.
