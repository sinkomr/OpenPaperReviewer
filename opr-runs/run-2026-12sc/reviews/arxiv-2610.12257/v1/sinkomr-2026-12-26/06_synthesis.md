# Review of "Pressure-induced double-dome superconductivity in doped kagome metal Cs(V0.86Ta0.14)3Sb5 without charge density wave"

| | |
|---|---|
| Paper | arXiv:2610.12257v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the resistance of a Ta-doped kagome superconductor without long-range charge-density-wave (CDW) order up to 48 GPa. The measured sequence holds: Tc has a small dip at 0.33 GPa, a maximum of 5.70 K at 0.61 GPa, a minimum of 0.98 K at 12.3 GPa and a rise to about 4.4-4.5 K at 47.7 GPa. The title's second "dome" is not established, because Tc is still rising at the highest pressure; what is shown is a first dome and a re-strengthening (C-07). The statement that double domes are intrinsic to the V-based kagome family goes beyond one composition of one compound (D-01). One number in the abstract is wrong: at 0.33 GPa the figures give 5.06 K, not 4.90 K (B-02). The proposed mechanisms have no measurement on this compound behind them.

**In plain language.** Squeezing this crystal first helps superconductivity slightly, then weakens it, then brings it back. The experiment stops while it is still coming back, so one cannot yet say the second rise forms a complete hump. One temperature quoted in the summary does not match the paper's own graph.

## 2. What the paper establishes

- The crystals are superconducting at ambient pressure near 5 K with no CDW anomaly in resistivity (A-02, A-04, A-05); magnetization shows a large diamagnetic signal.
- At low pressure Tc is non-monotonic, with a maximum near 0.6 GPa, unlike the two-peak shape of CsV3Sb5 (B-01, B-03, B-04). Two resistance criteria agree.
- Tc falls to a minimum of 0.98 K at 12.3 GPa and rises again to the highest pressure (C-01, C-02). The rise holds under 90, 50 and 10 % criteria.
- Field suppression confirms superconductivity at 5.5 and 47.7 GPa (C-04).
- The overall fall-and-recovery resembles published CsV3Sb5 diagrams (C-08), and the background statements on the parent and doped compounds hold (D-07, E-01, E-02, E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The second superconducting dome is not shown (C-07)

A dome has a maximum and a decline on both sides. In Fig. 4 Tc increases at every point from 12.3 to 47.7 GPa. The shaded SC-II region is drawn still rising at 50 GPa. In CsV3Sb5 the decline was observed, with a maximum near 45 GPa [C-002] or 53.6 GPa [C-005], so a similar turnover here is plausible but unmeasured. The shape of the rise also depends on the Tc criterion: from 12.3 to 31.5 GPa it is 1.30 K at 90 % and 0.31 K at 10 %. The supported statement is "a low-pressure dome and a re-strengthening of superconductivity up to 47.7 GPa". Measurements beyond the maximum would resolve it.

#### I-2: "Intrinsic to these V-based kagome superconductors" outruns one composition (D-01)

The data show that long-range CDW order is not required for the re-increase in this Ta-doped compound. They do not show a family-wide property: one dopant level, one alkali metal, and no observed second maximum. The other CDW-free doped example the paper discusses, CsV2.85Ti0.15Sb5, is reported as a single broad dome [C-006]; the paper frames it as a low-pressure comparison and the range covered by [C-006] was not checked, so this is not a counterexample at high pressure. Data on other dopants and levels, carried past the second maximum, would be needed.

## 4. Minor and cosmetic points

- B-02 (Contradicted, Minor): abstract and Sec. III give 4.90 K at 0.33 GPa; Fig. 2(b), 2(a) and 4 give 5.06 K. 4.90 K is the ambient zero-resistance value. The dip is 0.23 K, not 0.39 K. This should be fixed first.
- B-01 (Supported, caveat): the dip is one pressure point, comparable to the transition width, from one run.
- D-02, D-03 (Unsupported): Lifshitz transition and dimensional crossover are imported from theory and parent studies; "as in the pristine CsV3Sb5" states a proposal as fact.
- D-05 (Unsupported): short-range CDW fluctuations are not probed; the cited fluctuation evidence that was opened is for hole doping, Ta is isovalent, and an isovalent K-substituted control in [C-012] showed no added fluctuations.
- D-06 (Unsupported): the VHS sits at the Fermi level at ambient pressure for essentially this composition, but its pressure dependence is not given.
- D-04: absence of long-range CDW removes the parent's specific route; "naturally precludes" assumes no order under pressure.
- A-03: Fig. 1(c) gives a resistivity ratio of 4.07-4.15, not 4.22. The comparison with the cleaner parent crystal of [35] is unverified (abstract only, no ratio there) [C-021].
- A-06: [33] measured STM on CsV3Sb5 only; ARPES on this composition is listed as [34] but never cited in the text.
- C-03: the pressure-gradient explanation of broadening is not tested.
- C-05: Hc2(0) is extrapolated from T/Tc near 0.7; an orbital WHH estimate would give about 0.22 T and 4.6 T instead of 0.32 T and 6.61 T (factor 0.693 recalled, not checked). "5.49 GPa" versus "5.5 GPa".
- C-06: Hc2 below 1.84 Tc does not show the absence of paramagnetic pair breaking. The 8.04 T limit uses Tc = 4.37 K, while 4.46 K is quoted elsewhere.
- Fig. 4 has a 6.3 GPa point with no trace in Fig. 3(a). Silicone-oil and KBr data are joined without saying how many crystals were used; Tc steps by 0.65 K between 5.1 and 5.5 GPa.
- No pressure or Tc uncertainties; no data statement.
- Typographical: "superconduting" in Sec. III.

## 6. References

All 42 entries were checked by identifier; no retraction or expression of concern was found, one correction on a background review (ref. 11). Deep-dives: [15], [20], [31], [32], [36] support their use ([36] from the abstract only); [33], [39], [40], [42] support in part, mostly because the system or doping type differs.

## 7. Methods

Sound: standard growth, ambient characterization, field test of superconductivity, two criteria at low pressure, transition widths reported. Gaps: two pressure configurations with unstated samples and no overlap (Topic 1); no pressure uncertainty (Topic 2); phase-diagram shape at high pressure depends on criterion (Topic 3); model-dependent Hc2 (Topic 5); no replication or data statement (Topic 6).

## 8. What would settle the open questions

1. Measure above 48 GPa until Tc passes a maximum (I-1). This and item 2 are the minimal set for the Major findings.
2. Repeat on other doping levels or dopants without long-range CDW, or narrow the generalization (I-2).
3. Correct the 0.33 GPa value.
4. A second low-pressure run with more points between 0 and 0.6 GPa.
5. State samples and cells, overlap them, and add Tc50 and Tc(zero) to Fig. 4.
6. XRD, Hall or DFT under pressure for the Ta-doped compound; a charge-correlation probe for the fluctuation hypothesis.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: no long-range CDW | established |
| B-01: non-monotonic low-pressure Tc | established |
| B-03: maximum 5.70 K at 0.61 GPa | established |
| C-01: minimum 0.98 K at 12.3 GPa | established |
| C-02: re-increase to 4.46 K at 47.7 GPa | established |
| C-07: two superconducting domes | established in part |
| C-08: resemblance to CsV3Sb5 | established |
| D-01: intrinsic to V-based kagome superconductors | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition of the crystals | 1 | Supported | none | Medium |
| A-02 | Diamagnetic transition | 1 | Supported | none | High |
| A-03 | Residual resistivity ratio and disorder | 1 | Partially Supported | Minor | Medium |
| A-04 | No long-range CDW | 1 | Supported | none | High |
| A-05 | Zero-resistance temperature at ambient pressure | 1 | Supported | none | High |
| A-06 | Nodeless gap from earlier heat transport and STM | 2 | Partially Supported | Minor | High |
| B-01 | Initial drop of Tc | 2 | Supported | none | Medium |
| B-02 | Value of Tc at 0.33 GPa | 1 | Contradicted | Minor | High |
| B-03 | Maximum of 5.7 K at 0.61 GPa | 2 | Supported | none | High |
| B-04 | Monotonic decrease up to 5.1 GPa | 1 | Supported | none | High |
| C-01 | Minimum of 0.98 K at 12.3 GPa | 2 | Supported | none | High |
| C-02 | Re-increase to 4.46 K at 47.7 GPa | 2 | Supported | none | High |
| C-03 | Cause of the broadening | 1 | Unsupported | Minor | Medium |
| C-04 | Field suppression confirms superconductivity | 1 | Supported | none | High |
| C-05 | Upper critical fields | 1 | Partially Supported | Minor | Medium |
| C-06 | No Pauli pair-breaking | 1 | Partially Supported | Minor | Medium |
| C-07 | Two superconducting domes | 2 | Partially Supported | Major | High |
| C-08 | Resemblance to the parent over a wide range | 2 | Supported | none | Medium |
| D-01 | Double domes intrinsic and universal, without CDW | 2 | Partially Supported | Major | High |
| D-02 | Second dome from a Lifshitz transition | 2 | Unsupported | Minor | Medium |
| D-03 | Second dome and dimensional crossover | 2 | Unsupported | Minor | Medium |
| D-04 | No long-range CDW precludes the M shape | 1 | Partially Supported | Minor | Medium |
| D-05 | Short-range CDW fluctuations cause the low-pressure behaviour | 2 | Unsupported | Minor | Medium |
| D-06 | Van Hove shift as an alternative | 2 | Unsupported | Minor | Medium |
| D-07 | No structural transition in the parent | 1 | Supported | none | Medium |
| E-01 | M-shaped diagram of the parent | 1 | Supported | none | High |
| E-02 | Ta substitution suppresses CDW and raises Tc | 1 | Supported | none | High |
| E-03 | Single dome in Ti-doped CsV3Sb5 | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. C. Zhao et al. (doi:10.1088/0256-307X/41/12/127303) | full_text | confirmed |
| C-002 | F. Yu et al. (doi:10.1103/PhysRevLett.128.077001) | full_text | confirmed |
| C-003 | K. Y. Chen et al. (doi:10.1103/PhysRevLett.126.247001) | full_text | confirmed |
| C-004 | C. C. Zhao et al. (arXiv:2102.08356) | full_text | confirmed |
| C-005 | X. Chen et al. (doi:10.1088/0256-307X/38/5/057402) | abstract | confirmed |
| C-006 | J. Hou et al. (doi:10.1103/PhysRevB.107.144502) | abstract | confirmed |
| C-007 | D. J. Schultz et al. (doi:10.1038/s41467-026-72806-w) | full_text | confirmed |
| C-008 | Z. Zhang et al. (doi:10.1103/PhysRevB.103.224513) | abstract | confirmed |
| C-009 | Y. Zhong et al. (doi:10.1038/s41586-023-05907-x) | full_text | confirmed |
| C-010 | Y. Luo et al. (doi:10.1038/s41467-023-39500-7) | full_text | confirmed |
| C-011 | J. Liu et al. (doi:10.1038/s41598-024-59518-1) | full_text | confirmed |
| C-012 | T. Kongruengkit et al. (doi:10.1103/fzx6-hd1b) | full_text | confirmed |
| C-013 | L. Kautzsch et al. (doi:10.1038/s41535-023-00570-x) | full_text | confirmed |
| C-014 | A. A. Tsirlin et al. (doi:10.21468/SciPostPhys.12.2.049) | full_text | confirmed |
| C-015 | F. H. Yu et al. (doi:10.1038/s41467-021-23928-w) | abstract | confirmed |
| C-016 | L. Zheng et al. (doi:10.1038/s41586-022-05351-3) | full_text | confirmed |
| C-017 | S. Klotz et al. (doi:10.1088/0022-3727/42/7/075413) | abstract | confirmed |
| C-018 | H. K. Mao (doi:10.1029/JB091iB05p04673) | abstract | confirmed |
| C-019 | A. M. Clogston (doi:10.1103/PhysRevLett.9.266) | abstract | confirmed |
| C-020 | M. Liu et al. (doi:10.1103/PhysRevB.106.L140501) | abstract | confirmed |
| C-021 | D. Chen et al. (doi:10.1103/PhysRevB.105.L201109) | abstract | unverified |
| C-022 | T. Neupert et al. (doi:10.1038/s41567-021-01404-y) | metadata | unverified |

## Appendix C: Limits of this review

- [36] was read only as an abstract; [13], [18], [19], [29] likewise; [35] was read only as an abstract, so the resistivity-ratio comparison in A-03 is unverified; [17]'s published form was not needed for any finding.
- Several sources were read as arXiv versions, not the published ones.
- [31] was read through a fetching sub-agent, and its main body and Table 1 again directly in Phase 7.
- [41], one of the three works cited for the fluctuation hypothesis (D-05), was not opened.
- The record check of the full reference list (Phase 1) was not repeated in Phase 7; the records of C-001 to C-022 were.
- Klotz, Mao and Clogston were read as abstracts and support only the general benchmarks; the WHH factor 0.693 is recalled and unverified.
- Raw data are not available; values were taken from the PDF vector graphics.
- No supplementary material exists for this version.
