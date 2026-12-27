# Review of "Signatures of vortex dynamics in Bi2Sr2CaCu2O8+x revealed by multimodal quantum sensing"

| | |
|---|---|
| Paper | arXiv:2612.16119, version v1 (10 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images BSCCO flakes on a dense NV-centre layer with a wide-field microscope, combining static field maps with T1 (GHz) and Hahn-echo (MHz) noise spectroscopy from 15 to 105 K and 0.5 to 129 G. The static imaging is strong: the features are vortices carrying one flux quantum (B-04), their order rises with temperature (C-03), and they creep at 65 K but not at 15 K (C-04). The MHz noise disappears at a field-dependent temperature where, in one measured case, the static lattice also vanishes (D-07, D-08). The quantitative modelling that the abstract emphasizes holds in a narrower form: the 22-parameter joint fit reproduces the data, but its reduced χ² of 1.18 cannot be reconciled with the paper's own objective value (F-01), the two noise bands use different barrier distributions and independent amplitudes (D-04, D-05), and the separation of a field-independent near-Tc "supercurrent fluctuation" peak rests on subtracting the fitted hopping term, with alternatives (including the vortex-liquid account of the closest prior NV study of BSCCO) argued against rather than fitted (E-04, G-01). No headline claim fails outright; the single most important reason the modelling claims are narrowed is that the decomposition into three mechanisms is one consistent description, not a demonstrated unique one.

**In plain language.** The authors put a thin flake of a high-temperature superconductor on a diamond sensor and took pictures of the tiny magnetic whirlpools (vortices) inside it, and also listened to the magnetic "noise" they make as they jiggle and hop. The pictures convincingly show the vortices and how they order and move as the sample warms. The noise data are rich, and the authors explain them with three mechanisms fitted all at once; that explanation fits, but the paper does not yet show that other explanations fit worse, and one of its fit-quality numbers does not add up.

## 2. What the paper establishes

- **Vortex imaging with flux calibration.** Point features appear on field cooling, scale with field as the Abrikosov lattice (recomputed: a0 = 4.887/√B µm, matching Fig. 1d), and carry 20.68 G·µm² each, equal to h/2e = 20.678 G·µm² (B-01 to B-05). About 2000 vortices are counted in one field of view.
- **Temperature-dependent vortex order and creep.** Orientational order increases with temperature in both ZFC and FC protocols; the FC data, at nearly constant density, show the trend is not only a density effect (C-01 to C-03). Vortices move over 30 min at 65 K and not at 15 K (C-04). The correlation functions are explicitly defined with their limitations stated (Methods VI), and raw g(r), g6(r) are shown.
- **The phenomenology of the noise.** Γ2 peaks near 50 K and cuts off sharply at a field-dependent T*; Γ1 rises to a peak near Tc whose low-temperature side grows with field (D-02, D-03). Off-flake background is subtracted. T*(B) follows a melting-line form (D-06), and at ~18 G the static vortex lattice vanishes at the same temperature as the Γ2 drop (D-07), so MHz noise is associated with the vortex solid (D-08).
- **A low-field noise peak not explained by field-induced vortices alone.** Variants of the paper's own model without a field-independent free-vortex term fail at 0.5 G by a factor 3-6 (E-05, Table IV), and the noise excess at vortex sites below 92 K is small (E-01).
- **Methods done well.** The charge-state problem of shallow NVs under BSCCO is characterized on three diamonds with two dielectrics and avoided by using deeper NVs (A-02). The full noise model is written out (Methods VII-X) with every fixed value stated, and nested alternatives are compared (Table IV). The ageing study of one flake is disclosed (Methods XI).
- **The capability claim** (G-02): static imaging, two-band noise spectroscopy and a joint model on one platform are demonstrated.

## 3. Main problems

### 3.1 Critical

None. No headline claim was found not to stand.

### 3.2 Major

**(a) The goodness of the joint fit is not established (F-01, F-02).** The paper quotes reduced χ² = 1.18 for N = 353 points and 22 parameters (ν = 331, implying χ² ≈ 391), but Table IV gives the minimized objective of the same fit as J = 231.7, i.e. 0.70 per degree of freedom. Γ2 points are "weighted equally" (Methods X), so χ² is undefined for half the data. Γ0 and Umin have no uncertainty, no residuals or correlation matrix are shown, and the fixed λ0, d_f and z0 (which enter every amplitude) are not varied. Resolve by a weighted refit with per-band χ², residuals, correlations and a fixed-parameter sensitivity table.

**(b) The two noise bands are not described by one hopping process (D-04, D-05).** The barrier distribution enters Γ2 only, and the Γ1 and Γ2 amplitudes are independent free scales whose ratio, 10^(11.93−8.91) = 10^3.02, is exactly the "about 3 orders of magnitude" the text attributes to a sum rule (Table II). What is established is that one Arrhenius rate places the Γ2 maximum and the Γ1 shoulder at the right temperatures. Resolve by fixing the band amplitudes from computed NV filter functions and using one barrier distribution.

**(c) The viscous-jitter identification is phenomenological (D-09).** The Γ2 plateau is described by an overdamped term with free stiffness fraction, drag (41 ± 12 times Bardeen-Stephen), field scale and an imposed cutoff at T*; no alternative (low-barrier hopping tail, lattice phonons [C-006]) is fitted.

**(d) The near-Tc channel and its mechanism are narrower than stated (E-02, E-04, E-07, G-01).** The spatial argument shows ΔΓ1 only up to ~92 K, where Γ1 itself is not much larger; at the 93-96 K peak the region-resolved rates are not shown, and the regions were defined at 70 K (E-02). The field-independence of the peak exists only after subtracting the fitted hopping term; the total Γ1 peak grows with field, as the closest prior NV study of BSCCO also found and interpreted as vortex-liquid noise [C-005]. Table III excludes this and seven other alternatives in one-line statements, with no fits (E-04). TBKT = 91.4 ± 0.5 K is conditional on one of several candidate models (the paper says so) and gives Tc − TBKT ≈ 4 K, against ≈ 2 K in the two bulk studies read [C-002], [C-003] (E-07). Resolve by fitting the competing decomposition with equal freedom and showing region-resolved Γ1 through the peak.

**(e) The phase diagram's upper boundary rests on two points (F-07).** The solid-liquid line is measured at five fields, but Tc(B) comes from the end of microwave screening at 0 and 90.9 G only, joined by a line; this boundary is a crossover in BSCCO.

## 4. Minor and cosmetic points

- A-03: Tc = 95.39 K is quoted to 0.01 K with no uncertainty and no screening curve for that sample; the thermometer, its calibration and laser heating (~30 mW over 20 µm × 20 µm) are not described. 95.4 K for "optimally doped" BSCCO is above the bulk values in [C-002] (91.2 K).
- A-04: ageing attributed to oxygen loss assumes an unmeasured overdoped start; the dates conflict (7, 10 and 11 months; September vs October 2025; December 2025 vs October 2026).
- B-03: the 0.15% uncertainty on the flux per vortex is statistical; NV orientation and projection are not stated.
- D-01: the sixfold noise autocorrelation is shown with eye-guide dots, unquantified and not registered to vortex positions.
- E-03: the subtracted peak shifts by ≈7-9 K (not clearly ~10 K); the "slight decrease" of amplitude is not resolved.
- E-08: the Fig. 4e collapse uses fitted A(T) and τSC, so it confirms a common parameter set, not the cause of the peak.
- E-09: the "bare superfluid stiffness" amplitude is two free parameters; the hopping part uses λ(T) diverging at Tm0 = 94.06 K while the supercurrent part's stiffness vanishes at TMF = 114 K.
- F-03, F-05: the comparisons of d = 6.18 nm with STM defect spacings [53] and of B0 = 1044 G with [8] could not be checked (sources not readable).
- F-04: Γ0 is "1.6 × 10⁹ Hz" in the text and Γ0/2π in Table II; no uncertainty.
- F-06: the "broadly consistent" transport barriers are not quoted; BSCCO film barriers in the paper's own ref. [61] are 14-28 times U0 at 0.01 T [C-010], and flux-noise pinning energies ≈3.7 times [C-011].
- G-03: the outlook to other phases is not supported by any demonstrated sensitivity above Tc.
- G-04: "a new way" understates the overlap with [29], which already combined NV T1/T2 noise and vortex imaging on BSCCO.
- Cosmetic: U0 = 614 K in Ext. Data Fig. 9b vs 624 K in Table II; [29] has no identifier and unrendered LaTeX; Ext. Data Fig. 14's sample is not identified (its T* ≈ 81.5 K at 17.6 G does not match the Figs. 3-4 sample's line, which predicts ≈87 K).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Deep-dives in `04_references/`. Supports: [11] Oral et al. (abstract; abrupt loss of vortex contrast at melting), [31] Cheng et al. (full text; Table III predictions correctly attributed). Supports in part: [29] Liu et al. (full text; overlap with the present results larger than the paper says, and a different interpretation of the field-dependent peak), [50] Li et al. and [51] Weyeneth et al. (full text; BKT behaviour in bulk BSCCO, but Tc − TKT ≈ 2 K rather than 4 K). Could not access: [8] Zeldov et al. (no copy reachable), [13] Palstra et al., [49] Zhang et al., [53] Zeljkovic et al. (abstracts without the numbers relied on). Also opened for checks: [35] Ferrari, [37] Bachman, [52] Corson, [61] Kucera (abstracts or full text; all support what the review cites them for). All 60 references with identifiers match their bibliographic records; no notices found.

## 7. Methods

- Thermometry (Topic 1): gap; thermometer, calibration and laser-heating checks absent; matters for every comparison with other laboratories.
- Field calibration (Topic 2): sound for the qualitative claims (lattice constant and flux quantum agree); systematic uncertainty not given.
- Noise spectroscopy (Topic 3): background subtraction and NV charge-state precautions sound; band amplitudes not tied by computed filter functions.
- Image analysis (Topic 4): largely sound and well defined; filter and detection parameters unstated.
- Joint fitting (Topic 5): gap, as in 3.2(a).
- Samples (Topic 6): one flake per analysis, two flakes with 9 K different Tc, no replication of the noise features; ageing disclosed.
- Consistency (Topic 7): several small numerical and date inconsistencies.
- Availability (Topic 8): data and code on request only.

## 8. What would settle the open questions

1. A weighted refit with per-band χ² and ν, normalized residuals, the parameter correlation matrix and sensitivity to λ0, d_f, z0 (F-01, F-02). *Smallest set for the Major fitting findings, with item 2.*
2. A refit with one barrier distribution for both bands and Γ1/Γ2 amplitudes fixed by computed NV filter functions (D-04, D-05).
3. A fit of the competing decomposition (vortex-liquid noise growing with B plus zero-field critical fluctuations, as in [29]) to the same data with equal freedom (E-04, G-01).
4. Region-resolved Γ1 (vortex vs far) through 92-97 K at 0.5 G with vortex positions re-imaged near Tc (E-02).
5. TBKT from alternative zero-field models and a common-definition comparison of Tc − TBKT with bulk data (E-07).
6. Thermometer description and a laser-power series of the screening midpoint and Γ1 peak (A-03, Topic 1).
7. Γ1 and Γ2 vs T in a second flake, and the identity of the Ext. Data Fig. 14 sample (D-07, Topic 6).
8. Screening boundary at all six fields (F-07).
9. Deposit data and code (Topic 8).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: point features are superconducting vortices | established |
| C-03: vortex lattice ordering is thermally activated; pinning dominates at low T | established |
| C-04: vortex creep at 65 K, none at 15 K | established |
| D-04: hopping model consistent with the temperature dependence | established in part |
| D-06: Γ2 cutoff follows the reported melting line | established |
| D-08: MHz noise associated with the vortex solid/glass | established |
| D-09: viscous jitter describes the Γ2 plateau | established in part |
| E-02: near-Tc peak is a distinct, delocalized channel | established in part |
| E-04: alternatives ruled out; supercurrent fluctuations from free vortices | established in part |
| E-07: TBKT = 91.4 K, TBKT/Tc = 0.96 consistent with literature | established in part |
| F-01: joint fit with good quantitative agreement (reduced χ² = 1.18) | established in part |
| F-07: field-temperature phase diagram | established in part |
| G-01: hopping and jitter disambiguated from supercurrent fluctuations | established in part |
| G-02: power of multimodal magnetometry with multiparameter estimation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flakes on NV diamond, wide-field imaging | 1 | Supported | none | High |
| A-02 | Shallow NVs quenched under BSCCO | 1 | Supported | none | Medium |
| A-03 | Tc of the two samples | 1 | Partially Supported | Minor | Medium |
| A-04 | Ageing attributed to oxygen loss | 2 | Partially Supported | Minor | Medium |
| B-01 | Point features absent from fluorescence; fewer after ZFC | 1 | Supported | none | High |
| B-02 | Spacing matches Abrikosov lattice | 1 | Supported | none | High |
| B-03 | One flux quantum per Voronoi cell | 1 | Supported | none | Medium |
| B-04 | Features are superconducting vortices | 1 | Supported | none | High |
| B-05 | Hundreds of vortices imaged at once | 1 | Supported | none | High |
| C-01 | ZFC/FC structure factors | 1 | Supported | none | High |
| C-02 | Correlation lengths and peak heights | 1 | Supported | none | High |
| C-03 | Ordering thermally activated; pinning at low T | 2 | Supported | none | Medium |
| C-04 | Creep at 65 K, none at 15 K | 1 | Supported | none | Medium |
| D-01 | Noise maps modulated by vortices | 2 | Partially Supported | Minor | Medium |
| D-02 | Γ1, Γ2 vs T at 40 G | 1 | Supported | none | High |
| D-03 | Field dependence of cutoff and shoulder | 1 | Supported | none | High |
| D-04 | Hopping model consistent with T dependence | 2 | Partially Supported | Major | Medium |
| D-05 | Sum rule explains 10³ band ratio | 1 | Unsupported | Minor | High |
| D-06 | Γ2 cutoff follows melting line | 2 | Supported | none | Medium |
| D-07 | Static lattice vanishes at T* | 2 | Supported | none | Medium |
| D-08 | MHz noise tied to vortex solid | 2 | Supported | none | Medium |
| D-09 | Viscous jitter model for Γ2 plateau | 2 | Partially Supported | Major | Medium |
| D-10 | Excellent fit away from Tc | 2 | Supported | none | Medium |
| E-01 | Vortex-site excess matches hop + jitter | 2 | Supported | none | Medium |
| E-02 | Near-Tc peak distinct and delocalized | 2 | Partially Supported | Major | Medium |
| E-03 | Peak shift and amplitude vs field | 1 | Partially Supported | Minor | Medium |
| E-04 | Alternatives ruled out; supercurrent fluctuations | 2 | Partially Supported | Major | Medium |
| E-05 | Field-induced vortices alone fail at 0.5 G | 2 | Supported | none | High |
| E-06 | BKT vortices as possible low-field source | 2 | Supported | none | Medium |
| E-07 | TBKT = 91.4 K; TBKT/Tc = 0.96 | 2 | Partially Supported | Major | Medium |
| E-08 | Collapse shows crossing mechanism | 2 | Partially Supported | Minor | Medium |
| E-09 | Amplitude set by bare stiffness | 2 | Unsupported | Minor | Medium |
| E-10 | Analogy with THz conductivity [52] | 1 | Supported | none | High |
| F-01 | Joint fit, reduced χ² = 1.18 | 2 | Partially Supported | Major | High |
| F-02 | Parameters set by different data | 2 | Unsupported | Minor | Medium |
| F-03 | Hop distance vs STM defect spacing | 2 | Cannot Evaluate | Minor | Low |
| F-04 | Attempt rate new, matches theory | 2 | Partially Supported | Minor | Low |
| F-05 | B0 agrees with [8] | 2 | Cannot Evaluate | Minor | Low |
| F-06 | Barriers consistent with transport | 2 | Unsupported | Minor | Medium |
| F-07 | Field-temperature phase diagram | 2 | Partially Supported | Major | Medium |
| G-01 | Disambiguates hopping/jitter from SC fluctuations | 2 | Partially Supported | Major | Medium |
| G-02 | Power of multimodal magnetometry | 2 | Supported | none | Medium |
| G-03 | Immediate application to other phases | 1 | Unsupported | Minor | Medium |
| G-04 | A new way to disambiguate models | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zeldov et al., Nature 375, 373 (1995) [ref 8] | metadata | unverified |
| C-002 | Weyeneth et al., PRB 79, 214504 (2009) [ref 51] | full_text | confirmed |
| C-003 | Li et al., EPL 72, 451 (2005) [ref 50] | full_text | confirmed |
| C-004 | Zhang et al., RSC Adv. 13, 25797 (2023) [ref 49] | abstract | unverified |
| C-005 | Liu et al., arXiv:2502.04439 [ref 29] | full_text | confirmed |
| C-006 | Cheng et al., arXiv:2602.20265 [ref 31] | full_text | confirmed |
| C-007 | Palstra et al., PRB 41, 6621 (1990) [ref 13] | abstract | unverified |
| C-008 | Zeljkovic et al., Science 337, 320 (2012) [ref 53] | abstract | unverified |
| C-009 | Oral et al., PRL 80, 3610 (1998) [ref 11] | abstract | confirmed |
| C-010 | Kucera et al., PRB 46, 11004 (1992) [ref 61] | abstract | confirmed |
| C-011 | Ferrari et al., PRL 64, 72 (1990) [ref 35] | abstract | confirmed |
| C-012 | Corson et al., Nature 398, 221 (1999) [ref 52] | full_text | confirmed |
| C-013 | Bachman et al., PRL 80, 1726 (1998) [ref 37] | abstract | confirmed |
| C-014 | Anderson and Kim, RMP 36, 39 (1964) [ref 7] | abstract | unverified |

## Appendix C: Limits of this review

- [8] (melting-line benchmark) could not be opened; F-05 is Cannot Evaluate and α = 1.55 is unverified.
- [13], [49], [53] and [7] were reached only as abstracts that lack the numbers relied on; F-03 is Cannot Evaluate and F-04, F-06 rest on other sources.
- Raw data and code are not available, so no number was refitted; the χ² discrepancy is from the paper's own values.
- Figures were read from 80-400 dpi renderings; values read from plots (peak heights, temperatures) carry about ±0.05 kHz and ±1 K reading error.
- The run used one agent for all phases; Phase 7 was not done in a fresh context (no sub-agent tool was available).
- References not on the reading list were checked for record only.
