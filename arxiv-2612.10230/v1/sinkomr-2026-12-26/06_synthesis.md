# Review of "Silicon dioxide-based Josephson junctions in superconducting qubits"

| | |
|---|---|
| Paper | arXiv:2612.10230, v1 (7 Dec 2026) |
| Notices on the paper | none found on the arXiv listing (opened 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Al-based transmons on Ta/Si with evaporated SiO2 added to the Josephson junction, and compares their two-level-system (TLS) spectra and lifetime statistics with Al2O3-junction devices. The qubit results stand: millisecond lifetimes (maximum 3.4 ms), a best time-averaged Q of 2.1e7, and fewer resolved TLSs in the SiO2 qubits measured. What does not stand as written is the materials attribution. The fabrication keeps both Al oxidation steps, and XPS finds about 1.1 nm of Al oxide under the SiO2, so the Al2O3 has not been shown to be replaced. The most important reason for caution is therefore that the devices are, on the evidence shown, composite SiOx/AlOx junctions compared against controls that differ in more than the dielectric.

**In plain language.** The team added a thin layer of glass to the heart of a superconducting qubit, and the qubits work very well. They also show fewer of the atomic-scale defects that disturb qubits. But the usual aluminium oxide is probably still there too, and the comparison devices were not made under identical conditions. So it is not yet clear that the glass is the reason.

## 2. What the paper establishes

- Junctions made with evaporated SiO2 work as Josephson junctions with DC behaviour similar to Al/AlOx ones (A-14), with R0 following an inverse power of area (A-12).
- Twelve qubits reach the reported maxima and averages in Q, T2R and T2E (B-01, B-02, B-03, B-05), on par with or better than published Al2O3-junction Ta-on-Si qubits (B-06). The process fits a shadow-evaporation flow (B-09).
- In the qubits measured, TLS densities are lower for SiO2 by about 3 (flux-tunable) and 1.6 (fixed-frequency), with a larger gap for strong TLSs (C-02, C-03, C-07, C-09, C-10). The fitting pipeline is a strength: likelihood fits, model selection, a common voltage-normalised cutoff, cutoff and boundary sensitivity, bootstrap and leave-one-out.
- Low-Q excursions below 3e6 are absent in the twelve SiO2 qubits, and Q1 is stable over 57 h (D-02, D-03, D-04).
- Loss of SiO2 depends on how it is deposited (A-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Al2O3 has not been shown to be replaced (A-01, A-07)

Methods (p.11) evaporate 1.5–3 nm of SiO2 and then oxidise at 50 mbar O2 for 15 min, and again at 10 mbar for 20 min: the same two steps as the group's Al/AlOx recipe [C-001]. Al2p XPS finds 1.1 ± 0.1 nm of Al oxide on SiO2-coated Al (ED Fig. 3); AlOx barriers in one STEM study average 1.66 nm [C-009]. The extracted effective thickness (0.68–0.78 nm) equals the AlOx control and does not grow with deposited SiO2 (ED Fig. 5b), and R0A rises with thickness about ten times more slowly than direct tunnelling predicts (A-11). EDS shows Si and O and dark Al signal in the barrier region but cannot exclude an AlOx sublayer. In the authors' favour, junctions with 1.5–2 nm of SiO2 have R0A 3–5 times below the AlOx control, so any remaining AlOx is thinner or leakier than a full control barrier. The paper reports a residual Al2O3 peak but its abstract still says the Al2O3 is replaced. What stands: SiOx is incorporated in the barrier and surfaces. To resolve: EELS across a finished barrier, and junctions made without the O2 steps.

#### I-2: The factor of 30 is weaker than stated (A-02)

The paper's own extraction omits the SiO2 participation ratios and the AlOx value used, assumes permittivity 10 for SiO2, and gives no uncertainty on the ratio. [16] offers several AlOx values whose ratios to the SiO2 number are about 17, 27 and 160, not all on one definition [C-002]. None of [8], [16], [26] itself reports a factor of 30 [C-001, C-002, C-003]. Earlier measurements found CVD SiO2 about as lossy as AlOx [C-004] and PECVD SiO2 well above thermal SiO2 [C-005], so the statement can apply only to particular films. What stands: the UHV e-beam films are much less lossy than published AlOx values and than the PECVD film.

#### I-3: The comparison does not isolate the dielectric (C-01, C-04, D-01, D-05)

Both Al2O3 flux-tunable qubits sit on one chip, and junction areas are not stated. Its witness qubits (T2E/T1 near 0.2) are no worse than those on two of the SiO2 chips (0.1–0.6), which is in the authors' favour, but one control chip cannot separate dielectric from fabrication run. The stability comparison sets 12 new qubits against 51 from [8], whose preprint table has mostly HV-deposited junctions (29 of 45) and different capacitor cleaning and liftoff [C-001]. The paper's ED Fig. 12 shows 14 reduced-AlOx qubits with nearly the same low-Q floor as SiO2 (3.08e6 against 2.99e6), though with about 1.5 times more weight between 4e6 and 1e7, so the absence of the far tail does not require SiO2; reading that figure as proof that Al2O3 causes the tail relies on unpublished data [11]. What stands: the SiO2 qubits measured here have fewer resolved TLSs and fewer low-Q excursions than these comparison sets. To resolve: interleaved runs with identical processing and exposure.

![Pooled CDF of Q for Al2O3, SiO2 and reduced-Al2O3 qubits](figures/ed_fig12b.png)

*The reduced-Al2O3 curve (orange) lies close to SiO2 (purple). From Extended Data Fig. 12b of Bahrami et al., arXiv:2612.10230v1; cropped.*

## 4. Minor and cosmetic points

- A-03: the "consistent with [8]" comparison rests on an upper bound, and p.2 quotes a tenfold lower figure.
- A-04: 4.1e-3 and 1.4e-2 are total measured surface losses (SI p.13), not SiO2 loss tangents.
- A-06: 1.1e-4 per 2.5 nm cannot be rebuilt; linear rescaling of the totals gives 5.3e-4.
- A-08: no uncoated XPS reference. A-09: the interface-bonding origin of the residual oxide is untested; the O2 step or air could form it. A-10: one junction per type, thickness unstated. A-11: see I-1. A-13: rests on one 2 nm device. A-15: carbon is one candidate; OH not examined. A-16: the factor 30 is the paper's own estimate (p.2), not a result of [8, 16, 26] (p.1).
- B-10: the oxidation step is not replaced (p.3); Methods keep both O2 steps and add SiO2 evaporation. Compatibility with current fabrication stands.
- B-11: freedom from electrode oxidation is an outlook remark that no junction without the O2 step tests.
- B-04: Table 1 averages to 1.03 ms, not 0.86 ms (0.86 is near the median).
- B-12: air stability of SiO2 junctions is asserted without ageing data.
- C-05: coupling and linewidth differences are not resolved. C-08: fixed-frequency linewidths and couplings are comparable in median but not in mean (1.7 vs 0.51 MHz).
- D-06: [6] identifies leakage to the third excited state as the dominant correlated error, not T1 tails [C-008].
- E-02: "would enable" large processors should be "would help enable".

## 6. References

[13] and [17] support their use. [8] and [16] support their numbers in part but none reports the factor 30; [26] does not treat SiO2; [6] does not support the statement it is cited for. [11] is unpublished and was not read. [8] was read as its arXiv preprint.

## 7. Methods

Junction characterisation lacks a chemical profile of the barrier. The loss extraction is well sampled but omits inputs. Lifetime statistics are long and per qubit, but chip, run and SiO2 thickness per qubit are missing. TLS processing is thorough; the experimental design has one Al2O3 chip in the flux-tunable set. Data and code are on request only.

## 8. What would settle the open questions

1. Al2O3 and SiO2 junctions of equal area, interleaved over several runs, identical capacitor processing and exposure (smallest set for I-3).
2. EELS/XPS of the finished barrier, and junctions without O2 steps (I-1).
3. Participation ratios, permittivity and the AlOx value behind the factor 30 (I-2).
4. Per-qubit chip, SiO2 thickness, sample counts and the T1 averaging rule.

Items 1 to 3 would resolve all Major findings; there are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Al2O3 replaced by SiO2 | established in part |
| A-02: 30 times lower loss | established in part |
| B-01: millisecond lifetimes and coherence | established |
| B-02: average Q 1.5e7 | established |
| B-03: best average Q 2.1e7 | established |
| B-09: compatible with current fabrication | established |
| C-01: fewer strong TLSs in SiO2 junctions | established in part |
| D-01: better temporal stability from these differences | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Al2O3 replaced by SiO2 | 3 | Partially Supported | Major | High |
| A-02 | SiO2 has 30 times lower loss | 2 | Partially Supported | Major | Medium |
| A-03 | Consistent with ambient-grown SiO2 | 2 | Partially Supported | Minor | Medium |
| A-04 | Loss tangents of 14 nm films | 2 | Partially Supported | Minor | High |
| A-05 | Loss depends on deposition technique | 1 | Supported | none | High |
| A-06 | Isolated loss per 2.5 nm | 2 | Cannot Evaluate | Minor | Medium |
| A-07 | TEM confirms the replacement | 3 | Partially Supported | Major | High |
| A-08 | XPS Al oxide peak reduced | 1 | Partially Supported | Minor | Medium |
| A-09 | Residual oxide from interface bonding | 2 | Unsupported | Minor | Medium |
| A-10 | Similar critical current density | 1 | Partially Supported | Minor | High |
| A-11 | Weak exponential thickness dependence | 2 | Partially Supported | Minor | Medium |
| A-12 | R0 versus area power law | 1 | Supported | none | High |
| A-13 | Barrier height rises with thickness | 2 | Partially Supported | Minor | Medium |
| A-14 | Similar DC transport | 1 | Supported | none | High |
| A-15 | PECVD hydrocarbons add loss | 2 | Partially Supported | Minor | Medium |
| A-16 | Cited comparison gives factor 30 | 2 | Unsupported | Minor | High |
| B-01 | Millisecond lifetimes and coherence | 2 | Supported | none | High |
| B-02 | Average Q over twelve qubits | 2 | Supported | none | High |
| B-03 | Best qubit average Q | 2 | Supported | none | High |
| B-04 | Average lifetime 0.86 ms | 1 | Contradicted | Minor | Medium |
| B-05 | Average Ramsey and echo times | 1 | Supported | none | High |
| B-06 | On par with Al2O3-junction qubits | 2 | Supported | none | Medium |
| B-07 | Junction oxide is a minor part of relaxation | 1 | Supported | none | High |
| B-08 | Ramsey time independent of EJ/EC | 1 | Supported | none | Medium |
| B-09 | Compatible with current fabrication | 1 | Supported | none | Medium |
| B-10 | SiO2 step replaces oxidation | 2 | Contradicted | Minor | High |
| B-11 | Freedom from electrode oxidation | 3 | Unsupported | Minor | Medium |
| B-12 | SiO2 junctions stable in air | 2 | Unsupported | Minor | Medium |
| C-01 | Fewer strong TLSs in SiO2 junctions | 2 | Partially Supported | Major | Medium |
| C-02 | Densities 18.6 and 58.1 | 2 | Supported | none | High |
| C-03 | Every SiO2 qubit lower | 1 | Supported | none | High |
| C-04 | TLSs come from junction oxides | 2 | Partially Supported | Major | Medium |
| C-05 | Modest rise in coupling and width | 2 | Partially Supported | Minor | Medium |
| C-06 | Deposition background and variability | 1 | Supported | none | Medium |
| C-07 | Fixed-frequency density also lower | 2 | Supported | none | Medium |
| C-08 | Fixed-frequency widths comparable | 1 | Partially Supported | Minor | Medium |
| C-09 | Larger reduction for strong TLSs | 2 | Supported | none | Medium |
| C-10 | Stability metrics favour SiO2 | 2 | Supported | none | Medium |
| D-01 | SiO2 gives better temporal stability | 2 | Partially Supported | Major | Medium |
| D-02 | Tight T1 clustering of Q1 | 1 | Supported | none | High |
| D-03 | Narrower normalised spread | 2 | Supported | none | Medium |
| D-04 | Floor in low-Q tail | 2 | Supported | none | High |
| D-05 | Al2O3 causes the low-Q tail | 2 | Unsupported | Major | Medium |
| D-06 | Tails may limit logical error rates | 2 | Unsupported | Minor | High |
| E-01 | Junction-region TLSs limit state of the art | 1 | Supported | none | Medium |
| E-02 | Alternative dielectric enables scaling | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bland et al., arXiv:2503.14798 | full_text | confirmed |
| C-002 | Hedrick et al., arXiv:2603.13183 | full_text | corrected |
| C-003 | Ganjam et al., arXiv:2308.15539 | full_text | confirmed |
| C-004 | Martinis et al., arXiv:cond-mat/0507622 | full_text | confirmed |
| C-005 | O'Connell et al., arXiv:0802.2404 | full_text | confirmed |
| C-006 | Bilmes et al., arXiv:2108.06555 | full_text | confirmed |
| C-007 | Yang et al., arXiv:2610.34485 | abstract | confirmed |
| C-008 | arXiv:2611.21578 | full_text | confirmed |
| C-009 | Zeng et al., arXiv:1407.0173 | full_text | corrected |
| C-010 | Crowley et al., arXiv:2301.07848 | full_text | confirmed |
| C-011 | Ref. [11], manuscript in preparation | none | unverified |

Checklist card benchmarks are not cited by the findings and were not opened.

## Appendix C: Limits of this review

- Ref. [11] is unpublished; the reduced-Al2O3 and Ta2O5 data could not be checked.
- Preprint versions were read for [8], [16], [26]; published versions may differ. Ref. [11] is unpublished, so statements that rest on its data (D-05, the reduced-Al2O3 comparison) are unverified. The count of 51 comparison qubits could not be matched to the [8] preprint (45 + 12).
- Raw data and code are not public; the CDF and TLS fits were not reanalysed.
- Long sources were searched and read in the relevant passages, not cover to cover.
- Values read from plots carry about 30 % uncertainty on logarithmic axes.
