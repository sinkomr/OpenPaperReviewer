# Review of "Rapid Characterization of Junction Defect Density in Superconducting Qubits"

| | |
|---|---|
| Paper | arXiv:2612.27506v1 |
| Notices on the paper | none found on the supplied PDF |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper ramps flux qubits through a wide frequency range and uses the decay time τD of the excited state as a measure of strongly coupled two-level systems (TLS), then compares junction fabrication splits on about 1500 qubits. The measurement itself is convincing: single defects change τD as the Landau-Zener rate predicts, and large differences between groups are resolved. The defect densities and process conclusions are weaker than written. The densities rest on a model that leaves out flux-qubit relaxation and substrate interfaces, and differ from the 0.22 GHz⁻¹µm⁻² that the same team reports in Ref. [10]. The BOE and EBL effects have no stated wafer replication. The capacitance factor in the metric ζ is inverted, and the stated 85% improvement with EBL does not follow from Fig. 5, which gives about 55%.

**In plain language.** The paper presents a quick way to count a kind of defect that spoils superconducting qubits. The quick test appears to respond to these defects. The actual defect counts, and which manufacturing changes reduce them, are less certain than the paper says. One formula and one percentage in the text look wrong.

## 2. What the paper establishes

- A flux ramp yields a single exponential decay per qubit, over a calculated span above 10 GHz (C-01, C-03).
- For four individual defects, the change in decay rate matches a prediction from independently measured inputs (C-05, C-06).
- Strongly coupled TLS at or near the junction account for most of the decay in typical devices, on model and indirect evidence (D-02), and the model reproduces the two-decade breadth of the baseline distribution (D-05).
- About 1500 qubits from 16 wafers were measured (E-01), enough to separate large differences: small Manhattan junctions and the EBL-BOE group have longer τD (E-06, E-07), and the technique gives a fast comparative number (F-08).
- Transmon spectroscopy gives 54 defects over 56 GHz and ρ ≈ 0.35 GHz⁻¹ (B-01, B-02, B-04).
- The fitted σ values are as plotted, near 1.0 for several groups within the model (F-01).
- Strong coupling occurs near junctions, as the cited work reports (A-02); the preparation ramp is short (C-09); TBE has a 33% higher mean ζ (E-03).

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The absolute densities are model-dependent (D-04)

The model contains only strongly coupled TLS in junction and metal-air oxides. Ref. [10] states σ = 0.22 ± 0.02 GHz⁻¹µm⁻² for the team's junctions; the paper reports 0.5 to 1 and does not mention the difference. Fig. 6 errors cover resampling only, not d = 2.5 D, thicknesses or background. Ref. [10] also reports that the flux-qubit lifetime sets a background to τD (quality factors around 200k, about 2 to 6 µs). The paper's own long-τD tail (up to about 1.8 µs) shows this is a small share for typical devices, so dominance by strong TLS stands (D-02), but it can be a sizeable share for long-τD devices, which the fit would absorb into σ. Measured flux-qubit T1 in the model, an error budget and a reconciliation with Ref. [10] would resolve this.

#### I-2: The model comparison is shown for one split (D-03)

Only the BLP fit is shown (Fig. 4b), with two parameters adjusted. The model follows the data closely over most of the range, sitting at or just above the 67% band near 40 to 60 ns, which by itself is not significant. "Strong agreement" for d = 2.5 D and the σ range needs the other splits' fits, a test statistic and the correlation between d and σ (rate ∝ σd²).

#### I-3: Capacitance scaling in ζ is inverted (D-06, D-07)

For a junction shunted by C, the zero-point voltage and hence S scale as √(f0/C) (Ref. [11], Eq. 5), not √(f0 C). The invariant is then τD f0/C, whereas ζ multiplies by C. Comparisons between devices of equal C are unaffected. C is not given for any split, so the effect on Fig. 5 is unknown.

#### I-4: The process effects on density are not yet established (F-05, F-07)

EBL-BOE has the lowest σ (0.56), but each treatment appears to be one wafer group without replication (EBL-BOE about one chip's worth of qubits), and the error bars cover qubit resampling only. EBL's 0.80 is close to the 0.85 of one Jc group. A pre-deposition BOE can also change background loss, which the fit would report as lower σ. Ref. [8], which the paper cites for another point, found no significant change in strong-defect density from HF-based cleaning in a different process. Side-by-side replicate wafers with T1 and spectroscopic counts would settle it.

#### I-5: The thick-electrode result does not reproduce the cited one (E-04)

σ for TBE (0.92) matches BLP (0.97), and Appendix B calls its ζ results mixed: TBE beats only one of four BLP wafers, although Sec. V calls its improvement over BLP statistically significant. Ref. [15] thickened both electrodes and found a two-thirds density reduction. Only the higher mean ζ of one group stands.

#### I-6: 85% does not follow from Fig. 5 (E-05)

From the points and mean diamonds of the vector figure, EBL against BLP is 1.55 in the mean and 1.53 in the median. The same reading reproduces the 33% quoted for TBE. The statistic behind 85% should be stated, or the figure corrected.

#### I-7: The ranking is stronger than the tests (E-09)

Appendix B reports EBL against TBE as null and TBE against most baseline and Jc wafers as null, yet the text gives a "clear ranked order". A partial order is supported: EBL-Man, then EBL-BOE, then EBL above every baseline and Jc group, with TBE unresolved against EBL and against most of those groups.

## 4. Minor and cosmetic points

- The band in Fig. 1 is a ±1σ Poisson band, not 95% (B-03).
- Appendix B misdefines PW and PKW (E-11), and reads PKW = 0.1 as showing no outlier wafers (E-10).
- ΔΦ in Eq. 4 should be the flux span of the ramp, not an interaction window (C-04).
- The transmon density should be set against lower published values, and the transmon recipe given (B-05, F-09).
- "Lack of change" with Jc and independence from oxidation time are bounded only to about 20 to 25% (E-02, F-02).
- The Manhattan and area-scaling readings are confounded with Jc, geometry and lithography (E-08, F-03).
- The resist and barrier explanations are untested (F-04, F-06).
- No times are given for the speed comparison (C-02); use on other qubit types is untested (C-08); the relation to earlier Landau-Zener TLS detection (Ref. [13]) should be stated (C-07).
- Of Refs. [1]-[3], only [2] supports coherence above 1 ms (A-01); [12] does not appear to give σ = 0.5 (A-03).
- 1480 of 1496 points are drawn in Fig. 5; say that the rest are off scale, if so.

## 6. References

Refs. [11] and [10] support the uses the paper makes of them, but [10] also reports a lower σ and a background loss, and [11] contradicts the unreferenced scaling in Sec. V. Ref. [15] supports the electrode statement only in part. Ref. [6]'s densities concern surfaces and leads, not the barrier. Ref. [8] has a relevant null result for cleaning. Ref. [13] was read as an abstract only; its erratum was not read.

## 7. Methods

Sound: an independent-input single-defect test, large qubit numbers, all in-range points plotted, resampling errors on σ. Gaps: background relaxation, model completeness and sensitivity, the capacitance factor, replication at wafer level, and no data or code statement.

## 8. What would settle the open questions

1. Flux-qubit T1 against flux, included in the τD model (I-1, I-4).
2. A reconciliation of σ with Ref. [10] and a systematic error budget including d, thicknesses and substrate interfaces (I-1, I-2).
3. Replicate EBL and EBL-BOE wafers processed side by side, with a wafer/chip/qubit table (I-4).
4. Corrected ζ and C per split (I-3).
5. The statistic behind 85% and a multiplicity-corrected partial order (I-6, I-7).
6. TBE replication under the conditions of Ref. [15] (I-5).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-02: ensemble dominated by junction TLS | established |
| D-03: strong agreement with simulation at 2.5 D | established in part |
| D-04: σ = 0.5 to 1, depending on recipe | established in part |
| D-05: agreement over orders of magnitude | established |
| D-07: ζ compares across Jc and capacitance | established in part |
| E-01: 1496 qubits, 16 wafers | established |
| F-05: EBL and BOE reduce σ | established in part |
| F-08: rapid evaluation of interventions | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Coherence times above 1 ms | 1 | Partially Supported | Cosmetic | High |
| A-02 | Strong coupling near the junction | 1 | Supported | none | Medium |
| A-03 | Previous areal density 0.5 | 1 | Partially Supported | Cosmetic | Medium |
| B-01 | Transmon dataset | 1 | Supported | none | High |
| B-02 | Fitted ρ = 0.35 GHz⁻¹ | 2 | Supported | none | Medium |
| B-03 | Band labelled 95% | 1 | Contradicted | Minor | High |
| B-04 | 20% standard error | 1 | Supported | none | Medium |
| B-05 | Transmon density in line with reports | 2 | Partially Supported | Minor | Medium |
| C-01 | Sensitive frequency span | 1 | Supported | none | High |
| C-02 | 10 GHz in one T1 time | 2 | Partially Supported | Minor | Medium |
| C-03 | Exponential decay | 1 | Supported | none | High |
| C-04 | Meaning of ΔΦ in Eq. 4 | 1 | Partially Supported | Minor | Medium |
| C-05 | Step in τD | 2 | Supported | none | High |
| C-06 | Single-TLS validation | 2 | Supported | none | Medium |
| C-07 | Novel technique for splits and wafer variation | 2 | Partially Supported | Minor | Medium |
| C-08 | Works with any sweepable qubit | 2 | Unsupported | Minor | Medium |
| C-09 | Preparation sweep | 1 | Supported | none | Medium |
| D-01 | 86% junction participation | 1 | Partially Supported | Minor | Medium |
| D-02 | Ensemble dominated by junction TLS | 2 | Supported | none | Medium |
| D-03 | Strong agreement with d = 2.5 D | 2 | Partially Supported | Major | Medium |
| D-04 | σ = 0.5 to 1 GHz⁻¹µm⁻² | 2 | Partially Supported | Major | Medium |
| D-05 | Reproduces orders-of-magnitude extent | 2 | Supported | none | Medium |
| D-06 | S ∝ √(f0 C) | 1 | Contradicted | Major | High |
| D-07 | τD scaled into ζ across Jc and capacitance | 2 | Partially Supported | Major | High |
| E-01 | 1496 qubits on 16 wafers | 1 | Supported | none | High |
| E-02 | No ζ change with Jc | 2 | Partially Supported | Minor | Medium |
| E-03 | TBE mean 33% higher | 2 | Supported | none | High |
| E-04 | Corroborates thicker-electrode benefit | 2 | Partially Supported | Major | High |
| E-05 | 85% improvement with EBL | 2 | Contradicted | Major | High |
| E-06 | BOE further improves performance | 2 | Supported | none | Medium |
| E-07 | Small junctions: fewer low values | 2 | Supported | none | High |
| E-08 | Scaling with junction area | 2 | Partially Supported | Minor | Medium |
| E-09 | Clear ranked order | 2 | Contradicted | Major | High |
| E-10 | No outlier wafers | 2 | Partially Supported | Minor | High |
| E-11 | Definition of PW | 1 | Contradicted | Minor | High |
| F-01 | σ stable near 1.0 | 2 | Supported | none | High |
| F-02 | σ independent of oxidation time | 2 | Partially Supported | Minor | Medium |
| F-03 | Manhattan gain from geometry alone | 2 | Partially Supported | Minor | Medium |
| F-04 | EBL resist less prone to defects | 2 | Unsupported | Minor | Medium |
| F-05 | EBL plus BOE reduces σ | 2 | Partially Supported | Major | Medium |
| F-06 | BOE improves the barrier | 2 | Unsupported | Minor | Medium |
| F-07 | EBL and EBL-BOE improved density | 2 | Partially Supported | Major | Medium |
| F-08 | Rapid evaluation of interventions | 2 | Supported | none | Medium |
| F-09 | In line with previous and transmon estimates | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gingras et al., arXiv:2507.08089 | full_text | confirmed |
| C-002 | Bland et al., arXiv:2503.14798 | full_text | confirmed |
| C-003 | Bal et al., arXiv:2304.13257 (preprint of npj Quantum Inf. 2024) | full_text | confirmed |
| C-004 | Weeden et al., arXiv:2506.00193 | full_text | confirmed |
| C-005 | Lisenfeld et al., arXiv:2511.05365 | full_text | confirmed |
| C-006 | Colao Zanuz et al., arXiv:2407.18746 (Phys. Rev. Applied 2025) | full_text | confirmed |
| C-007 | Northrop Grumman team, arXiv:2609.01334 | full_text | confirmed |
| C-008 | Martinis et al., arXiv:cond-mat/0507622 (PRL 2005) | full_text | confirmed |
| C-009 | Sun et al., arXiv:1111.3016 (PRB 2012) | full_text | confirmed |
| C-010 | Tan et al., APL 2015 | abstract | confirmed |
| C-011 | Wolff et al., arXiv:2602.11469 | full_text | confirmed |
| C-012 | Erratum to Tan et al., APL 2016 | metadata | unverified |
| C-014 | Dai et al., Nat. Commun. 2025 | abstract | confirmed |
| C-015 | Author correction to Ref. [5], Nature 2026 | metadata | unverified |

## Appendix C: Limits of this review

- Journal versions of Refs. [3], [8], [11], [12] were not opened; their preprints were.
- Ref. [13] at abstract level; its erratum and the correction to Ref. [5] were not read.
- No data or code available. Numbers from Fig. 5 were recovered from the vector graphics (1480 markers); rank tests computed from them are approximate. Other figure values were read by eye.
- The model was not re-run. The size of the flux-qubit background is an estimate from Ref. [10]'s quality factor, which may not apply to these devices.
- The paper's arXiv listing page was not checked for notices.
