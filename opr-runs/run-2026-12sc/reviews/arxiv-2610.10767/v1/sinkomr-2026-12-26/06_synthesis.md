# Review of "Microwave Loss in Low-Temperature ICPCVD Silicon Nitride: Dependence on Precursor Ratio and RF Substrate Bias"

| | |
|---|---|
| Paper | arXiv:2610.10767, v1 |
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

The paper measures two-level-system (TLS) loss in 300 nm ICPCVD SiNx films grown at 150 °C, using niobium microstrip resonators. The two main results stand: loss falls as the N2/SiH4 flow ratio is lowered (3.3e-3 to 4.7e-4), and a 5 W RF substrate bias lowers it further at two ratios (by 2.5 and 4.5 times, down to 1.04e-4). No Critical or Major finding remains. The main corrections are to one sentence that ranks the films among all dielectrics more broadly than Fig. 4 supports, and one that states the index trend backwards relative to Table I.

**In plain language.** Superconducting circuits lose signal in their insulating layers. The authors changed how one insulator, silicon nitride, is made at low temperature and measured clearly lower loss with less nitrogen gas and with a small extra voltage on the wafer. The films are good for silicon nitride made this cold, but other materials made at lower temperatures have shown about ten times less loss.

## 2. What the paper establishes

- A resonator method whose example fit is self-consistent: Eq. 1 with filling factor 1 reproduces the plotted curve and fitted value (B-01).
- Lower N2/SiH4 gives lower TLS loss over the three ratios studied, log-linear to about 2% (C-01, C-02).
- No step of the size reported at 300 °C fits between the measured ratios, assuming monotonic behaviour (C-04).
- RF bias lowers loss in two matched pairs and more than doubles compressive stress (D-01, A-02).
- A value of 1.04e-4 for the best film, with resonator-to-resonator uncertainty (D-02).
- Both process settings are useful handles on microwave loss at this temperature (E-05).

The matched bias pairs and the constant resonator stack are good controls, and fitting frequency against temperature is insensitive to power-independent loss elsewhere in the circuit.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- B-02: The frequency shift isolates TLS loss; total loss is not reported.
- B-03: Exclusion starts near 1.25 K in Fig. 2 and no cut rule is stated.
- B-04: The comparison data are not shown.
- B-05: Independent within a chip only; recipe replication is not stated.
- C-03: Table I shows index rising as the ratio decreases.
- C-05: The extrapolation agrees, but a-Si:H uses a different recipe and a wide gap is unsampled.
- D-03: Index alone does not fix composition or hydrogen content.
- D-04: The cited article was not accessible.
- D-05: A candidate mechanism with no bond measurement, as the paper acknowledges.
- E-01: The value is real, but the preprint of [3] does not report it.
- E-02: Ref. [4] puts onset at 90 °C or above, so 150 °C is not shown to be safe.
- E-03: Section IV ranks the films among the lowest-loss dielectrics "deposited at this temperature", but Fig. 4 shows a-Ge at room temperature near 1e-5 [C-008], about ten times below the best SiNx (1.04e-4). The a-Si:H point near 1e-5 at 100 °C was taken at high power [C-007] and does not bound low-power loss. The Conclusion already limits the ranking to SiNx; Section IV should too.
- Note on E-04 (Supported): the ranking holds for the values reached with bias, not the unbiased films. Ref. [12] (read as a preprint) reports ICPCVD SiNx at 75 °C summarised as 1e-4 [C-002], comparable with the best film; it is missing from Fig. 4.

For pulsed-power or fabrication readers the two practical items are E-02 (ref. [4] does not show 150 °C is hillock-safe; its abstract puts onset at 90 °C or higher) and C-03 (read the index sentence as "decreases").

## 6. References

Ref. [13] supports its uses. Ref. [3] (preprint) supports the composition dependence and Fig. 4 points but does not contain the 1e-5 elevated-temperature value. Ref. [4] (abstract) supports only part of its use. Ref. [12] (preprint) states no index-to-composition relation and reports loss values that bear on the ranking. Ref. [17] gives an upper bound at high power, which does not bound low-power loss; ref. [19] supports its points. Refs. [5] and [11] could not be read; statements resting on them are unverified.

## 7. Methods

- TLS fit: sound in the example; other fits and the cut-off rule are not shown.
- Filling factor: assumed 1; strip width not given.
- Uncertainty: resonator scatter only; chips and depositions per recipe not stated.
- Controls: good matched pairs; no composition or bond measurements; a-Si:H recipe differs.
- Comparison figure: mixes measurement regimes and omits ref. [12].
- Data and code: not provided.

## 8. What would settle the open questions

No Critical or Major finding needs resolving. Most decisive first:

1. Limit the Section IV ranking to SiNx, add ref. [12] to Fig. 4 and mark each point's measurement regime (E-03, E-04).
2. FT-IR and RBS/ERD on the matched bias pairs (D-03, D-05).
3. A repeated deposition and a count of chips and depositions per recipe (B-05).
4. All TLS fits, with tan δ against upper cut temperature, and Tc of the e-beam Nb (B-03).
5. Qi against power (B-02) and a millimetre-wave loss measurement (E-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: loss measured by TLS fit | established |
| C-01: loss falls with lower ratio | established |
| C-02: log-linear dependence | established |
| C-04: no sharp drop | established |
| D-01: bias reduces loss | established |
| D-02: best value 1.04e-4 | established |
| E-04: among the lowest SiNx | established |
| E-05: practical process parameters | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | filling fraction | 1 | Supported | none | Medium |
| A-02 | stress with bias | 1 | Supported | none | High |
| A-03 | index as stoichiometry proxy | 1 | Supported | none | Medium |
| B-01 | loss from TLS fit | 1 | Supported | none | High |
| B-02 | TLS dominance | 1 | Partially Supported | Minor | Medium |
| B-03 | temperature window | 1 | Partially Supported | Minor | Medium |
| B-04 | sweep-rate effect | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | resonators as independent measurements | 1 | Partially Supported | Minor | High |
| C-01 | loss falls with lower ratio | 2 | Supported | none | High |
| C-02 | log-linear dependence | 2 | Supported | none | Medium |
| C-03 | direction of the index trend | 1 | Contradicted | Minor | High |
| C-04 | no sharp drop | 2 | Supported | none | Medium |
| C-05 | extension to a-Si:H | 2 | Partially Supported | Minor | Medium |
| D-01 | bias reduces loss | 2 | Supported | none | High |
| D-02 | best value | 2 | Supported | none | Medium |
| D-03 | composition not the main cause | 2 | Partially Supported | Minor | Medium |
| D-04 | what [5] showed | 1 | Cannot Evaluate | Minor | Low |
| D-05 | N–H explanation | 2 | Partially Supported | Minor | Medium |
| E-01 | value quoted from [3] | 1 | Partially Supported | Minor | Medium |
| E-02 | hillock limit | 1 | Partially Supported | Minor | Medium |
| E-03 | position among dielectrics | 2 | Partially Supported | Minor | Medium |
| E-04 | among the lowest SiNx | 2 | Supported | none | Medium |
| E-05 | practical process parameters | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Paik and Osborn 2010 | full_text | confirmed |
| C-002 | Sun et al. 2024 | full_text | confirmed |
| C-003 | Lisovenko et al. 2023 | full_text | confirmed |
| C-004 | Ericson et al. 1991 | abstract | confirmed |
| C-005 | Dergez et al. 2015 | metadata | unverified |
| C-006 | Verlaan et al. 2009 | metadata | unverified |
| C-007 | Buijtendorp et al. 2022 | full_text | confirmed |
| C-008 | Kopas et al. 2021 | full_text | confirmed |
| C-009 | Pan et al. 2023 | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. [5] and [11] were not read (closed or blocked hosts).
- Refs. [3], [12], [13], [16], [17], [19] were read as arXiv preprints; published versions were not opened.
- Ref. [16] was searched for the relevant passages rather than read through.
- Ref. [15] and the background references were not read.
- No raw data are available; values from Figs. 2 and 4 were read from the plots.
- The paper has no supplementary material.
- The quasiparticle estimate in B-03 assumes bulk-niobium Δ.
