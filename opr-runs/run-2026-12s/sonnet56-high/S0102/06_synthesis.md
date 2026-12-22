# Review of "Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by muSR and Machine-Learned Muon-Site Calculations"

| | |
|---|---|
| Paper | arXiv:2610.12726v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports µSR on polycrystalline Ba3HoRu2O9 and Ba3GdRu2O9 with calculated muon sites, and concludes that the Ho compound is a multi-scale inhomogeneous magnet, the Gd compound a comparatively homogeneous antiferromagnet, and that the rare earth tunes between the two. The relaxation data themselves are of interest: the two compounds relax differently, both lose most of their initial asymmetry on ordering, the Ho rates peak near 10 K, and relaxation persists under longitudinal field down to 2 K. The quantitative and interpretive layer built on them mostly does not hold. The most important reason is that the Redfield curves drawn in Fig. 7 correspond, through the paper's own Eq. 4, to fluctuating fields of about 55 to 75 G, while Table I and the comparison with the muon-site calculation use 781 to 1488 G, and the abstract's "strong local magnetic fields" rests on that table. Separately, the argument for a homogeneous Gd state rests on a Gaussian width of about 1.6 G that cannot be the field of ordered Gd moments, and on an amplitude ratio that the paper's own site assignment does not predict.

**In plain language.** The authors implanted muons, which act as tiny compasses, into two related magnetic materials. The raw signals do show that both become magnetic on cooling and that they behave differently. But a key table of numbers does not match the curves it is supposed to come from, and several steps from the signals to "one material is patchy and the other uniform" do not follow. Coexisting magnetic patterns in the holmium compound were already seen with neutrons; this work does not add an independent proof.

## 2. What the paper establishes

- The α calibration and the fit functions describe the spectra shown (A-01, B-01, C-01). No precession is resolved (B-06).
- Ho: two relaxation rates are needed; both peak near 10 to 11 K (B-05), and the fitted amplitude ratio varies with temperature as plotted (B-09, a statement about fit output only).
- Ho: initial asymmetry is largely lost near 10 K and part of it returns in a longitudinal field, while a slow decay survives 3000 G at 5 K, so fluctuating fields exist in the ordered state (D-03). Recovery remains incomplete at 2 K in 2000 G (E-01).
- Gd: the Gaussian amplitude is the larger one at low temperature (C-02), and the exponential rate peaks near 15 K (C-06), consistent with one transition near 14.5 K seen in earlier bulk work (G-10).
- Ho has two successive orderings, with coexisting magnetic phases below about 10 K. This is from earlier neutron diffraction, which the paper cites accurately in its introduction (G-01, G-17).
- The magnetocaloric comparison is reported as in the cited work (G-16). Fitting only λ2 to Redfield theory is disclosed (D-07).

## 3. Main problems

### 3.1 Critical

#### I-1: Table I does not follow from the plotted Redfield fits (D-08, D-09, D-10, D-11, G-06)

Calculation: with γµ = 0.085137 rad µs⁻¹ G⁻¹ and Eq. 4, λ(0) = 2 (γµ Hloc)² τc, so Hloc = sqrt(λ(0) / (2 τc)) / γµ. The curves of Fig. 7, digitised and fitted (rms residual below 0.001 µs⁻¹), give at 5, 10, 30, 50 and 60 K: Hloc = 57, 73, 75, 66, 55 G and τc = 0.013, 0.011, 0.0048, 0.0049, 0.0063 µs. Table I gives 1488, 1412, 1102, 842, 781 G and 0.0215, 0.0125, 0.0061, 0.0055, 0.0053 µs. The tabulated 5 K pair implies λ(0) ≈ 690 µs⁻¹ against 0.61 plotted. The mismatch in Hloc is a factor of 13 to 26, so no single unit convention removes it. Consequently "strong local fields", the monotonic fall of τc, and the inference of correlations from large fields do not follow. Each temperature is also fitted with a single Hloc and τc, so no distribution of timescales is extracted. Resolution: release the λ(H) points with errors and the fit, and correct the table. Details in 05_methods Topic 5.

#### I-2: The case for a homogeneous Gd state does not hold (G-08, G-09, C-03, C-07, F-04)

A Gaussian rate of 0.133 µs⁻¹ is 0.133 / 0.0851 = 1.6 G. The paper's own calculation puts fields of 3248 and 5095 G (44 and 69 MHz) at the Gd muon sites, which a pulsed source cannot resolve. The signal left below 14.5 K (about 5 % of an initial 17 %, mostly the Gaussian term) is therefore most simply the one-third tail of a statically ordered powder, not a measure of the ordered field [C-009]. The 1:2 amplitude ratio is offered as a match to geometry, but the paper places both Gd sites on 24l (which would give 1:1), and A1 and A2 are two line shapes, not two sites. The slow decay of a powder's one-third tail comes from fluctuations, not from the static ordered field [C-011], and σ is the same at 5 K as at 30 K, above the transition. No longitudinal-field data on Gd are reported. What would resolve it: zero-field data at a continuous source and longitudinal-field decoupling on Gd.

#### I-3: The muon-site calculation does not confirm the field distribution or the domains (G-07, F-01, F-06, F-07)

The calculation takes the two neutron structures as input, so it cannot show that two exist. It returns four field values, no distribution and no simulated spectrum. Its stated agreement, 776 to 1678 G against 1412 to 1488 G, uses the Table I values of I-1; and a static dipolar field is not the fluctuating field Redfield theory extracts. K2 order exists only below about 10 K, according to the paper and its source [C-001], so it cannot explain behaviour up to 46 K. The method is described in a preprint whose comparison data for these two compounds are this paper (version 2; version 1, current when the paper was posted, does not treat them) [C-002], so neither validates the other. Site energies and structure files are not given. What would resolve it: a DFT+µ cross-check, structure files and energies, and a forward simulation of the spectra compared with a single-phase alternative.

#### I-4: Tuning by the rare earth and its mechanism are not established (G-11, G-02, G-12, G-13)

The contrast needs a homogeneous end member, which I-2 removes. Longitudinal-field data exist for Ho only, and the two zero-field sets were taken on different spectrometers with backgrounds of about 0.9 and 11 %, so "fundamentally different" is supported for the relaxation shape and rates, not for the underlying state. No exchange interaction, anisotropy or crystal-field quantity is measured or calculated, so neither anisotropy nor 4d-4f competition can be singled out. The cited magnetocaloric work finds Ho and Gd behaving alike [C-005]. What would resolve it: matched zero-field and longitudinal-field measurements across several Ln members, with a determination of exchange.

### 3.2 Major

#### I-5: A broad local-field distribution is not measured (B-07, C-08, G-03)

Fields of the calculated size (10.5 to 22.7 MHz for Ho) are beyond the pulsed-source limit whether sharp or broad [C-009]. The paper says so once (p. 3), then concludes on p. 11 from the missing oscillations that the distribution is broad. Exponential relaxation at a pulsed source is also what ordinary long-range order can give: in HoMnO3, pulsed-source spectra are exponential while continuous-source spectra oscillate [C-011]. Observed and standing: two-rate relaxation, incomplete decoupling and persistent dynamics.

#### I-6: The two-component decomposition cannot carry the arguments placed on it (E-05, B-02, B-03, B-10, B-11, E-03)

Zero-field and 25 G fits at 30, 50 and 60 K give curves differing by at most 0.26 % asymmetry with A1/A2 of 0.35 and 0.15, 1.00 and 0.13, 1.70 and 0.17. The expected 2:1 ratio takes Wyckoff multiplicity for occupation probability; in α-NaMnO2 the two muon sites are occupied 60:40, found from the data [C-008]. Two components persist to 100 K, which is what two stopping sites in a paramagnet would give. Rates under 2000 G are about 9 and 5 times the field-scan values near 5 and 10 K and exceed the zero-field rates, so the datasets do not agree with each other. What would resolve it: a global fit with one background and constrained amplitudes, with the parameter covariance shown.

#### I-7: Inhomogeneity and two energy scales are not shown independently by this µSR (G-04, G-05, D-04)

Coexisting magnetic phases below 10 K rest on neutron diffraction [C-001]. Residual relaxation under field shows dynamics, not separate static and fluctuating regions. The 10 K scale is clear; the 46 K feature is one temperature point in the zero-field fits, absent from the 2000 G scan. What would resolve it: volume fractions from a weak transverse field or continuous-source precession, and repeated points around 46 K.

#### I-8: The novelty statement is broader than the evidence (G-15)

Coexisting magnetic phases in Ba3HoRu2O9 itself were reported in 2020 [C-001]. The sentence may mean other d-f systems; even so, a universal negative is not shown by citing single-compound studies, and one of the cited examples, YMnO3, is not a d-f system [C-010].

## 4. Minor and cosmetic points

- Backgrounds of 0.907, 1.5 and about 2.4 % for the same Ho sample are unexplained (A-02).
- The asymmetry drop near 10 K is about 75 to 80 %, not 2/3 (B-04); relaxation at 46 K continues to 100 K (B-08); the Gd amplitude step between 12 and 15 K has no intermediate point (C-04).
- Text against figures: "fast relaxing component dominates at low temperatures" in Gd is reversed (C-05); A2 does not decrease with field at 5 and 10 K (D-01); field dependence at 50 to 60 K is not weaker than at 30 K (D-05); the redistribution in Fig. 8b is at 8 to 20 K, not 5 to 8 K (E-02).
- The fall of λ2 with field is fitted as a dynamic response and also read as static decoupling, with no model holding both; that static fields form still stands on the recovered asymmetry (D-02).
- Finite relaxation at high field does not show correlation (D-06, E-04); 2000 G is not comparable with the field the curves imply (D-12).
- The Ho and Ru moments called saturation values are 8.1 K neutron values, with Ho about 18 % below the 1.5 K values (F-02); 7.94 µB is the effective, not saturated, Gd moment (F-03).
- The 24l/12j multiplicity is a possible, untested origin of two components (F-05). Fig. 9 stars do not sit at visible minima (F-08). Persistent dynamics does not by itself show frustration (G-14).
- Figure numbers in the text are off by one in several places (Fig. 6 cited for Fig. 7, Fig. 7 for Fig. 8).

## 6. References

[18] supports the two transitions and coexistence below TN2 but not K2 behaviour up to 46 K, and tables larger 1.5 K moments than those used, although its text calls the Ho moment nearly saturated at 8.1 K. [35] describes the method but cannot validate it for these compounds; only its version 2 treats them. [20] supports the transition temperatures, [21] the Gd transition, [22] the magnetocaloric comparison. [37] shows redistribution between physically defined volume fractions, not that correlation between two exponential amplitudes is harmless. [38] was read in abstract only and does not settle the point. [41] supports its general statement, with much stronger evidence than is available here. [42] and [43] are single-compound studies and do not support a universal negative.

## 7. Methods

Sound: standard α calibration; longitudinal-field scans and a field temperature scan were measured on Ho, which is the right tool for separating static from dynamic fields; disclosure that only λ2 is fitted. Gaps: unconstrained two-component fits that are not identifiable across near-equivalent datasets; unexplained background differences and disagreement between field scans and temperature scan; no static-field analysis; Table I not reproducing Fig. 7; calculation inputs and validation missing; no sample characterisation, data or code.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) the λ(H) data, fit code and a corrected Table I (I-1); (2) zero-field data at a continuous muon source and longitudinal-field decoupling on Gd (I-2, and I-5 for Ho); (3) site energies, structure files, a DFT+µ check and a simulated spectrum (I-3); I-4 follows from (2) plus matched measurements on other members.

Further: a global constrained refit with one background (I-6); volume fractions by weak transverse field (I-7); XRD and susceptibility of the measured batches.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: two successive orderings in Ho near 46 and 10 K | established |
| G-10: one transition in Gd at 14.5 K | established |
| G-02: fundamentally different behaviour | established in part |
| G-03: two components, broad fields, incomplete decoupling, persistent dynamics | established in part |
| G-04: Ho multi-scale inhomogeneous | established in part |
| G-05: two energy scales | established in part |
| D-08: large local fields (Table I) | contradicted |
| G-06: Redfield analysis confirms inhomogeneity | contradicted |
| G-07: calculations confirm the broad distribution and domains | not established |
| G-08: Gd narrow static field distribution | contradicted |
| G-09: Gd comparatively homogeneous | not established |
| G-11: rare earth tunes homogeneous to inhomogeneous | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Detector calibration | 1 | Supported | none | Medium |
| A-02 | Background terms | 1 | Partially Supported | Minor | Medium |
| B-01 | Two-exponential description of Ho ZF spectra | 1 | Supported | none | Medium |
| B-02 | Two components read as a broad range of environments | 2 | Partially Supported | Major | Medium |
| B-03 | Two components at all temperatures read as heterogeneity | 2 | Unsupported | Major | High |
| B-04 | Asymmetry drop at 10 K | 1 | Partially Supported | Minor | High |
| B-05 | Rate maxima at 10 K | 1 | Supported | none | Medium |
| B-06 | No precession observed | 1 | Supported | none | High |
| B-07 | Absence of oscillation read as broad fields | 2 | Unsupported | Major | High |
| B-08 | Relaxation persists to TN1 | 1 | Partially Supported | Minor | High |
| B-09 | A1/A2 departs from a fixed ratio in Ho | 1 | Supported | none | Medium |
| B-10 | Expected ratio fixed by site multiplicity | 2 | Unsupported | Major | High |
| B-11 | Ratio variation confirms phase coexistence | 2 | Unsupported | Major | High |
| C-01 | Gd fit function | 1 | Supported | none | Medium |
| C-02 | Gaussian term dominates at low T | 1 | Supported | none | High |
| C-03 | Gaussian term read as a homogeneous static state | 2 | Contradicted | Major | High |
| C-04 | Continuous transition in Gd | 2 | Unsupported | Minor | Medium |
| C-05 | Fast component said to dominate at low T in Gd | 1 | Contradicted | Minor | High |
| C-06 | Rate peak at 14.5 K | 1 | Supported | none | High |
| C-07 | Gd ratio matches 1:2 | 2 | Contradicted | Major | High |
| C-08 | Exponential shape read as broad distribution in Ho | 2 | Unsupported | Major | High |
| D-01 | Field redistributes weight at 5 and 10 K | 1 | Contradicted | Minor | High |
| D-02 | Decoupling shows static fields | 2 | Partially Supported | Minor | Medium |
| D-03 | Residual relaxation shows dynamics | 2 | Supported | none | Medium |
| D-04 | Separate static and fluctuating regions | 2 | Unsupported | Major | High |
| D-05 | Weaker field dependence at 50 and 60 K | 1 | Partially Supported | Minor | Medium |
| D-06 | Clusters above TN1 | 2 | Unsupported | Minor | Medium |
| D-07 | Only λ2 is fitted | 1 | Supported | none | Medium |
| D-08 | Table I local fields | 2 | Contradicted | Critical | High |
| D-09 | Correlation times and fluctuation rates | 2 | Contradicted | Major | High |
| D-10 | Fields show correlations far above TN | 2 | Unsupported | Major | High |
| D-11 | Strong fields plus dynamics exclude homogeneity | 2 | Unsupported | Major | High |
| D-12 | 2000 G comparable to the internal field | 2 | Contradicted | Minor | High |
| E-01 | Incomplete recovery at 2 K | 1 | Supported | none | High |
| E-02 | Redistribution at 5–8 K | 1 | Contradicted | Minor | High |
| E-03 | Rate maxima in 2000 G | 2 | Partially Supported | Major | High |
| E-04 | Persistent correlated fluctuations under 2000 G | 2 | Partially Supported | Minor | Medium |
| E-05 | Amplitude covariance does not matter | 2 | Contradicted | Major | High |
| F-01 | Calculated Ho sites and fields | 2 | Cannot Evaluate | Major | Low |
| F-02 | Ho moments called saturation moments | 1 | Partially Supported | Minor | Medium |
| F-03 | Gd moments called saturation moments | 1 | Contradicted | Minor | High |
| F-04 | Gd fields agree with the Gaussian relaxation | 2 | Contradicted | Major | High |
| F-05 | Multiplicities explain the two components | 2 | Partially Supported | Minor | Medium |
| F-06 | Calculated fields agree with Redfield fields | 2 | Contradicted | Major | High |
| F-07 | Coexisting K1 and K2 phases cause behaviour up to 46 K | 2 | Contradicted | Major | High |
| F-08 | Basin plots show the sites as minima | 1 | Unsupported | Minor | Medium |
| G-01 | Two orderings in Ho | 1 | Supported | none | Medium |
| G-02 | Fundamentally different behaviour | 2 | Partially Supported | Major | Medium |
| G-03 | Ho features observed | 2 | Partially Supported | Major | Medium |
| G-04 | Ho is multi-scale inhomogeneous | 2 | Partially Supported | Major | Medium |
| G-05 | Two energy scales | 2 | Partially Supported | Major | Medium |
| G-06 | Redfield confirms inhomogeneity | 2 | Contradicted | Critical | High |
| G-07 | Calculation confirms origin of the broad distribution | 2 | Unsupported | Critical | High |
| G-08 | Gd narrow static field distribution | 2 | Contradicted | Critical | High |
| G-09 | Gd comparatively homogeneous | 2 | Unsupported | Critical | High |
| G-10 | Single transition in Gd | 1 | Supported | none | High |
| G-11 | Ln tunes the ground state | 2 | Unsupported | Critical | High |
| G-12 | Anisotropy stabilises distributed dynamics | 2 | Unsupported | Major | High |
| G-13 | Competing interactions rather than anisotropy alone | 2 | Unsupported | Major | Medium |
| G-14 | Domains survive: intense frustration | 2 | Unsupported | Minor | Medium |
| G-15 | Novelty among d-f systems | 3 | Unsupported | Major | Medium |
| G-16 | Magnetocaloric comparison | 1 | Supported | none | Medium |
| G-17 | Prior neutron picture | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Basu et al. 2020, arXiv:2005.10861 [18] | full text | confirmed |
| C-002 | Pandey et al. 2026, arXiv:2609.17063v2 [35] | full text | corrected (version now stated) |
| C-003 | Kushwaha et al. 2024, arXiv:2309.13465 [20] | full text | confirmed |
| C-004 | Doi and Hinatsu 2002 [21] | abstract | confirmed |
| C-005 | Kumar et al. 2026, arXiv:2512.24758 [22] | full text | confirmed |
| C-006 | Jeevan et al. 2011, arXiv:1110.4215 [37] | full text | confirmed |
| C-007 | Gill et al. 2022 [38] | abstract | confirmed |
| C-008 | Zorko et al. 2014, arXiv:1302.5099 [41] | full text | confirmed |
| C-009 | Blundell, arXiv:cond-mat/0207699 | full text | confirmed |
| C-010 | Lancaster et al. 2007, arXiv:cond-mat/0610467 [43] | full text | confirmed |
| C-011 | Lewtas et al. 2010, arXiv:0908.3782 [42] | full text | confirmed |

## Appendix C: Limits of this review

- No raw data, fit files, code or supplementary material were supplied or found. Parameter values are readings from the figures of arXiv v1, with reading errors of a few per cent; the Table I discrepancy is far larger than that.
- Muon-site geometry used assumed lattice constants (a = 5.87, c = 14.5 Å); no sites or fields were recomputed.
- [36] (a book), [39], [40] and [44] to [46] were not read. [21] and [38] were read in abstract only. Publisher pages for several DOIs could not be reached from this environment; arXiv copies and OpenAlex abstracts were used.
- The static-decoupling estimate in the methods depends on assumptions stated there and is indicative only.
