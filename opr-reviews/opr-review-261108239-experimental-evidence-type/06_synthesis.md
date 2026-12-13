# Review of "Experimental Evidence for Type-I Superconductivity in OsB2"

| | |
|---|---|
| Paper | arXiv:2611.08239, version v1 (5 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial. Ten of the fifteen sources the review cites were opened (seven in full text, three as abstracts) and confirmed; five remain unverified: three paper references that could not be found ([8], [11], [13]) and two background references checked only as records ([5], [7]). No verdict rests on an unverified source alone.

## 1. Summary

The paper argues that OsB2, earlier classified as a low-κ Type-II superconductor, is a Type-I superconductor, on three observations: a positive differential-paramagnetic peak in ac susceptibility in small dc fields, a field-induced heat-capacity peak larger than the zero-field jump, and a shift between up- and down-sweeps of the field in heat capacity. All three observations are real in the data (C-02, D-03, E-01). The heat-capacity peak, seen in two crystals and reproducing an earlier report [4], is the strongest of them and is consistent in sign and rough size with latent heat at a first-order transition (D-04). But none of the three, as presented, distinguishes the Type-I intermediate state from the mixed state of a weakly pinned superconductor with κ just above 1/√2: the susceptibility peak is about a fifth of the shielding signal, below the bound a Type-II superconductor can reach (C-04), the latent heat is inferred rather than measured (D-04), and the field-sweep "hysteresis" sits on an uncorrected field offset of the magnet, so the third hallmark, supercooling, does not stand as stated (E-02, E-03; Critical). The paper therefore gives evidence consistent with Type-I superconductivity, in line with earlier theory [10], rather than establishing it (F-01). The single most important reason is that no measurement probes the intermediate state directly.

**In plain language.** Superconductors come in two types that respond differently to a magnetic field. The paper says osmium diboride belongs to the rarer Type I and shows three measurements that fit that picture. The measurements are sound as far as they go, and one of them (a heat-capacity spike in a small field) is a good sign; but each could also come from a borderline Type-II material, or in one case from the magnet itself, so the classification is likely but not yet proven.

## 2. What the paper establishes

- The crystals superconduct in bulk at ≈2.09 K with full diamagnetic shielding: the zero-field χ′ plateau equals −1/(4πρ) for the in-plane geometry (C-01, A-04).
- In small dc fields (14–44 Oe) a clear positive χ′ peak appears at the upper edge of the transition (C-02).
- In fields along c, the heat-capacity anomaly becomes a peak larger than the zero-field jump, in two crystals from different batches (D-03), reproducing the earlier report of [4]. Its size is of the order expected from the Clausius–Clapeyron latent heat for the measured critical-field slope (D-04).
- The transition fields measured by χ′ (field in plane) and by heat capacity (field along c) on the same crystal agree within ≈0.01–0.02 K at ≈30 Oe (Topic 4), as expected for an isotropic thermodynamic critical field; the paper does not point this out, but it supports the Type-I reading.
- The background statements about structure, Tc, the earlier κ ≈ 1–2 classification, the earlier heat-capacity anomalies, the Fermi velocities, the theoretical Type-I prediction of [10], and TRS breaking in RuB2 are correctly attributed (B-01 to B-05, B-07, B-09 to B-11).

## 3. Main problems

### 3.1 Critical

**The field-sweep hysteresis is not shown to belong to the sample (E-02, E-03, headline hallmark (iii); affects F-01, F-02).** In Fig. 3 both branches are centred at negative nominal field (≈ −2 and ≈ −10 Oe at 2.00 K; ≈ −2.5 and ≈ −11 Oe at 1.90 K), so the field at the sample differs from the nominal one by several oersted and is not corrected. A sweep-direction-dependent magnet error produces the same rigid shift of each branch as supercooling, and [4] reported a remanent field of about 25 Oe in heat-capacity measurements on OsB2 [C-004]; the hysteresis claimed is ≈8 Oe. Read in nominal field, the up-sweep branch even has the asymmetry opposite to supercooling; only after an assumed offset do both branches fit it. The text also attributes supercooling to the superconducting-to-normal traversal, where it would be superheating. Resolution: field measured at the sample (Hall sensor or reference superconductor) or a magnet reset with offset subtracted; or hysteresis in temperature sweeps at fixed field.

### 3.2 Major

The overall classification (F-01) holds in a narrower form, evidence consistent with Type-I, so its failure as written is Major.

**The DPE peak is consistent with, but does not discriminate, the Type-I intermediate state (C-04; affects F-01, F-02).** The positive χ′ peak (≈0.7–1.3 × 10⁻³ cm³/g) is 11–21 % of the full diamagnetic magnitude (≈6.2 × 10⁻³ cm³/g) in Fig. 1. The primary YbSb2 report notes that the DPE occurs in both types and that a Type-II peak cannot exceed the absolute diamagnetic susceptibility (a bound that holds for κ ≳ 1), and used a larger peak to argue for Type-I [C-014]. The OsB2 peak does not pass that test. Reversible mixed-state magnetization with very weak pinning, which [4] reports for OsB2 crystals [C-004], gives a positive dM/dH just below the transition and is not excluded. Resolution: peak height and field width against the demagnetization factor, in two orientations, or M(H) isotherms.

**The first-order transition is inferred, not measured (D-04, D-05; affects F-01, F-02).** The field-enhanced peak (D-03) favours a first-order transition, and its rough size fits a latent heat; but no latent heat is extracted, the relaxation analysis across the transition is not described (a standard fit assumes no latent heat), peaks rest on one to three points, and "divergent" is not shown (finite peaks; C, not C/T, is plotted). The paper also does not say that [4] reported the same anomaly in 2010 [C-004]. Resolution: single-pulse slope analysis giving L(H), compared with Vm T Hc |dHc/dT|/4π.

**The classification is not established (F-01, F-02).** None of the three signatures is a direct probe of the intermediate state, and the paper does not reconcile its conclusion with the measured penetration depth (λ(0) = 0.300 μm) and mean free path (ξ/ℓ ≈ 1) of [4], which give κ above 1, or with [4]'s κ = 0.86 from the thermodynamic Hc [C-004]. The theoretical κ = 0.12 of [10] is a clean-limit value [C-009]. A Rutgers check with [4]'s numbers places the measured critical field close to Hc, which favours a κ near or below the boundary but cannot separate κ = 0.6 from 0.9 (Topic 6). In the sister compound RuB2, a Type-I assignment from bulk magnetization [C-005] was followed by μSR that its authors read as type-II [C-008]. Resolution: transverse-field μSR or imaging of the intermediate state on these crystals.

## 4. Minor and cosmetic points

- The ξ0 and κ ranges (133–315 nm; 0.10–0.24) do not follow from Eq. (1) with the quoted vF (which gives ≈240–600 nm); 133 nm is the Ginzburg-Landau length of [4] from the critical field, 229 nm and κ = 0.12 are from [10], and the remaining end-points can only come from [11], which could not be found (B-06).
- "High-purity" is not quantified; no RRR or composition (A-01). The XRD phase-purity check is asserted without data (A-02).
- ∆C/γTc ≈ 1.2 fits Xtal1 (≈1.1) but not Xtal2 (≈1.7, with γ from [4]); the two crystals differ by ≈30 % in superconducting-state C (D-02).
- Fig. 2(b) y-axis is labelled mJ/mol K² but shows C in mJ/mol K (D-06); the abstract's "C/T" is not what is plotted.
- Fig. 1 caption gives 0–100 Oe; the figure shows 0–55 Oe (C-03).
- The crystal and field orientation used for Fig. 3 are not stated; no uncertainties are given anywhere; no data-availability statement.
- References [8] and [13] could not be found as cited; [11] has no identifier. The primary Type-I YbSb2 report (Zhao et al., PRB 85, 214526 (2012)) is not cited (B-08, B-11, F-03).
- The comparison with PdTe2 [12] is with a μSR study whose observables differ from those here (F-03).
- "Magnetic hysteresis" in the abstract describes hysteresis in heat capacity versus field (E-03).

## 6. References

- Support their use: [3] (C-003), [4] (C-004) for the numbers cited, [9] (C-008), [12] (C-011) for Type-I PdTe2, [14] (C-013, abstract only) for DPE in Sn and Ta, [1] and [2] (abstracts) for MgB2 background.
- Support in part: [10] (C-009) supports the theoretical Type-I conclusion but not the stated ξ0 and κ ranges; [12] does not report the kind of observations F-03 calls similar; [14]'s abstract does not say the DPE is specific to Type-I.
- Could not be read or found: [8] (C-007), [11] (C-010), [13] (C-012). [5] and [7] were checked as records only.
- Uncited results that bear on the claims: [4] already reported the field-enhanced heat-capacity anomaly and a ≈25 Oe remanent field; Zhao et al. 2012 (C-014) gives the DPE-height criterion.

## 7. Methods

- AC susceptibility (Topic 1): shielding magnitude and transitions sound; DPE size not analysed against demagnetization or the Type-II bound.
- Relaxation calorimetry (Topic 2): two crystals and agreement with [4] are strengths; analysis across the first-order transition not described, latent heat not measured, crystals differ in superconducting-state C.
- Field at the sample (Topic 3): no calibration or remanence correction; a field offset is visible in Fig. 3.
- Consistency between probes (Topic 4): χ′ and C(T) transitions agree on Xtal1; Xtal2 lies ≈0.04 K lower; Fig. 3 sample unidentified.
- Samples (Topic 5): no purity, RRR or XRD data, though κ depends on mean free path.
- Discrimination of Type-I (Topic 6): no direct probe of the intermediate state; no thermodynamic critical-field comparison.
- Reporting (Topic 7): no uncertainties, inconsistent units and captions, unlocatable references.

## 8. What would settle the open questions

1. **(Needed with item 2 to settle the classification.)** A direct probe of the intermediate state on these crystals: transverse-field μSR normal/Meissner volume fractions versus field in two orientations, or magneto-optical imaging (F-01, F-02, C-04).
2. **(Smallest set that resolves the Critical finding.)** Field-sweep loops with the field measured at the sample or the magnet offset subtracted, or temperature-sweep hysteresis at fixed field (E-02, E-03).
3. Single-pulse analysis of the relaxation curves through the transition, giving the latent heat as a function of field, compared with the Clausius–Clapeyron value (D-04, D-05).
4. DPE peak height and field width versus the demagnetization factor, with χ″ and ac-amplitude dependence, or M(H) isotherms (C-04).
5. RRR and residual resistivity of Xtal1 and Xtal2, and κ from measured λ and ℓ; a Rutgers or free-energy comparison of the measured critical field with the thermodynamic Hc (B-06, F-01).
6. Corrected axis label, caption, ∆C/γTc construction with γ and uncertainty, Fig. 3 sample identification, and complete references for [8], [11], [13] (D-02, D-06, C-03, B-08, F-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: OsB2 established as a rare nonelemental Type-I superconductor | established in part |
| F-02: DPE, divergent C anomaly and hysteresis confirm an intermediate state and first-order transition | established in part |
| C-02: positive χ′ peak in small dc fields | established |
| C-04: the χ′ peak is a signature of the Type-I intermediate state | established in part |
| D-03: in-field heat-capacity peak exceeds the zero-field jump | established |
| D-04: the peak confirms latent heat of a first-order transition | established in part |
| D-05: divergent first-order transition in C/T (abstract) | established in part |
| E-02: field-sweep hysteresis confirms supercooling | not established |
| E-03: pronounced magnetic hysteresis indicative of supercooling (abstract) | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High-purity crystals by published route | 1 | Partially Supported | Minor | High |
| A-02 | Phase purity by powder XRD | 1 | Unsupported | Minor | High |
| A-03 | Two crystals from different batches | 1 | Supported | none | High |
| A-04 | Field in ab-plane to minimize demagnetization | 1 | Supported | none | High |
| B-01 | Pmmn structure, puckered B layers | 1 | Supported | none | High |
| B-02 | Bulk superconductivity below ≈2.1 K | 1 | Supported | none | High |
| B-03 | Earlier low-κ Type-II, κ ≈ 1–2 | 1 | Supported | none | High |
| B-04 | Earlier anomalies (∆C/γTc, M(H), curvature) | 1 | Supported | none | Medium |
| B-05 | High Fermi velocities | 1 | Supported | none | Medium |
| B-06 | ξ0 ≈ 133–315 nm, κ = 0.10–0.24 | 2 | Partially Supported | Minor | High |
| B-07 | Theory places OsB2 deep in Type-I | 1 | Supported | none | High |
| B-08 | OsB2 and RuB2 reported as Z2 metals | 1 | Partially Supported | Minor | Medium |
| B-09 | TRS breaking in RuB2 | 1 | Supported | none | High |
| B-10 | DPE in elemental Type-I superconductors | 1 | Supported | none | Medium |
| B-11 | PdTe2 and YbSb2 binary Type-I | 1 | Supported | none | Medium |
| C-01 | Sharp diamagnetic drop at ≈2.1 K | 1 | Supported | none | High |
| C-02 | Positive χ′ peak in dc field | 1 | Supported | none | High |
| C-03 | Caption field range 0–100 Oe | 1 | Partially Supported | Cosmetic | High |
| C-04 | DPE peak is Type-I intermediate-state signature | 2 | Partially Supported | Major | Medium |
| D-01 | Zero-field step at ≈2.1 K | 1 | Supported | none | High |
| D-02 | ∆C/γTc ≈ 1.2 | 1 | Partially Supported | Minor | Medium |
| D-03 | In-field peak exceeds zero-field jump | 1 | Supported | none | High |
| D-04 | Peak confirms latent heat, first order | 2 | Partially Supported | Major | Medium |
| D-05 | Divergent first-order transition in C/T | 2 | Partially Supported | Major | Medium |
| D-06 | Fig. 2(b) axis label mJ/mol K² | 1 | Contradicted | Cosmetic | High |
| E-01 | Hysteresis between sweeps observed | 1 | Supported | none | High |
| E-02 | Hysteresis confirms supercooling | 2 | Unsupported | Critical | Medium |
| E-03 | Pronounced magnetic hysteresis, supercooling (abstract) | 2 | Unsupported | Critical | Medium |
| F-01 | OsB2 established as Type-I | 2 | Partially Supported | Major | Medium |
| F-02 | Hallmarks confirm intermediate state and first order | 2 | Partially Supported | Major | Medium |
| F-03 | Similar to PdTe2 and YbSb2 reports | 1 | Partially Supported | Minor | Medium |

Counts: 16 Supported, 11 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bouquet et al., PRL 87, 047001 (2001) [1] | abstract | confirmed |
| C-002 | Choi et al., Nature 418, 758 (2002) [2] | abstract | confirmed |
| C-003 | Singh et al., PRB 76, 214510 (2007) [3] | full_text | confirmed |
| C-004 | Singh et al., PRB 82, 144532 (2010) [4] | full_text | confirmed |
| C-005 | Singh et al., PRB 97, 054506 (2018) [6] | full_text | confirmed |
| C-006 | Datta et al., JPCM 32, 315701 (2020) [7] | metadata | unverified |
| C-007 | Mehta et al., PRB 113, 134529 (2026) [8], as cited | none | unverified |
| C-008 | Gupta et al., arXiv:2610.26264 [9] | full_text | confirmed |
| C-009 | Bekaert et al., PRB 94, 144506 (2016) [10] | full_text | confirmed |
| C-010 | Bekaert et al., Univ. Antwerp report (2015) [11] | none | unverified |
| C-011 | Leng et al., PRB 100, 224501 (2019) [12] | full_text | confirmed |
| C-012 | Gao et al., PRB 113, 075115 (2026) [13], as cited | none | unverified |
| C-013 | Hein and Falge, Phys. Rev. 123, 407 (1961) [14] | abstract | confirmed |
| C-014 | Zhao et al., PRB 85, 214526 (2012) (not cited by the paper) | full_text | confirmed |
| C-015 | Suh et al., PRB 76, 144511 (2007) [5] | metadata | unverified |

## Appendix C: Limits of this review

- References [8] and [13] could not be found as cited, and [11] has no identifier; statements resting on them were judged on other sources or marked Partially Supported. [5] and [7] were checked only as bibliographic records.
- [14] was read as an abstract only (the APS site blocked automated access); APS versions of [3], [4], [10], [12] were not reachable, and their arXiv versions (with matching journal references) were read instead.
- All values read from figures are estimates from the plotted points at 300 dpi (typically ±0.1 mJ/mol K, ±0.005 K, ±1 Oe); no numerical data were available.
- No supplementary material exists; no raw relaxation curves, χ″ or M(H) data were available.
- The reviewer's Clausius–Clapeyron and Rutgers estimates use values from [3], [4] and from the figures; they are order-of-magnitude checks, not measurements.
- The whole review ran in a single agent; Phase 7 was not done in a fresh context (see 07_verification.md).
