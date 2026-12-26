# Review of "Flip-chip integrated superconducting qubits using electroplated bump bonds"

| | |
|---|---|
| Paper | arXiv:2608.07306v1 |
| Notices on the paper | none found on the arXiv abstract page, opened 2026-12-26 |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports flip-chip transmons joined by electroplated indium bumps, with a resonator process study to find the dominant loss. The device result holds: four qubits reach quality factors of 0.56 to 1.4 million (T1 of 31 to 75 µs), and bump-shorted resonators show no added loss at their noise floor. The process study also shows clearly that the 5 nm ex-situ gold film causes most of the resonator loss, since stripping it raises the median Q about 14-fold. What is weaker is the step from "the gold film" to "the gold surface" and on to the qubits. The loss-tangent values quoted for Fig. 4 do not follow from the paper's own Q and participation numbers (they should be of order 1, not 0.05 to 0.1), and only T1 is reported as evidence of coherence. Separately, the simulated qubit in Fig. 8 and Table II has a 42 µm gap, not the 300 µm gap of the device; the headline participation claims survive this by symmetry.

**In plain language.** The authors connected two chips with tiny indium posts grown by electroplating, and the quantum bits on them work reasonably well. A thin gold layer they use is what mainly wastes energy in their test circuits. Exactly how the gold wastes it, and how much this limits the quantum bits, is less settled than the paper says. Some of the computer modelling does not match the device that was built.

## 2. What the paper establishes

- A two-substrate transmon whose field energy is shared equally by symmetry and barely reaches the buried bump (A-01, A-02).
- Qubit Q of 0.56 to 1.40 million over about 20 h, with values that recompute correctly from Table I (B-01, B-02, B-03). Resonators on the same chips are lower, near 2e5 (C-06, C-13).
- About 49 % of the field energy in each substrate and very little at the bump surface (E-01), by symmetry and screening.
- A well-designed process split (C-04, C-07): the full plating and bonding flow leaves resonator Q where the Au deposition put it, and removing the Au raises it from about 2e5 to 2.8e6. Many resonators are measured and the spread is shown.
- No resistive loss from plated bumps at this floor, including resonators whose current passes through a bump (C-05). Taking Z0 = 50 Ω (assumed), this bounds the series resistance to roughly 0.1 mΩ (review's calculation).
- Contacts good enough for Q of a million (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The loss is located in the gold film, not shown to be at its surface (C-08, C-09, D-07, E-02)

Stripping the Au removes its outer surface, the metal film and the NbTiN/Au interface, which was formed after air exposure without cleaning (App. A). Any of the three could carry the loss. Conduction loss in a poorly proximitized normal film is an ordinary alternative that nothing in the paper excludes; Chang et al. note that an encapsulating metal may add loss if not fully proximitized [C-003]. For the qubits the attribution is an extrapolation by participation: it is consistent within a factor of about 3, but no qubit was varied, and the junctions also sit on the Au. The narrower statement that holds: the ex-situ Au film, with its interfaces, dominates resonator loss and is a likely major contributor in the qubits. A thickness series, in-situ Au, and geometries that separate electric from current participation would decide it.

#### I-2: The quoted loss tangent does not follow from the paper's numbers (D-05)

With only the metal-air layer lossy, tan δ = 1/(Q P). Using Fig. 4's own points:

| Device | P (Au MA) | Q range | tan δ = 1/(QP) |
|---|---|---|---|
| Transmon | 6.4e-7 | 0.56e6 to 1.40e6 | 2.8 to 1.1 |
| Resonator | 6.2e-6 | 7.8e4 to 2.45e5 | 2.1 to 0.66 |
| Flip-resonator | 1.52e-5 | 4.8e4 to 4.5e5 | 1.4 to 0.15 |

The paper quotes 0.05 to 0.1. The line labelled tan δ = 0.1 passes through (P = 4.1e-7, Q = 1.47e6), where 1/(QP) = 1.7, so the plotted lines are off by about 15. A loss tangent of order 1 is far above the 2e-3 to 3e-3 reported for other surfaces [C-003, C-005] (definitions of participation differ, but not by this much). This points away from an ordinary lossy dielectric layer (speculation: conduction loss). The resonator-to-qubit ordering survives; the numbers and the support drawn from them do not.

![Fig. 4 of the paper](figures/fig4.png)

*What to look at: the line labelled 1×10⁻¹ reaches Q ≈ 1.5e6 at P ≈ 4e-7, whose product with P is 0.6, so tan δ ≈ 1.7. From Fig. 4 of Shih et al., arXiv:2608.07306v1; cropped.*

#### I-3: Suitability for hybrid qubits is untested (A-03)

Only silicon chips are used. A symmetric split puts about half the field energy in the second substrate, so Q near 1e6 would need that material's loss tangent below about 2e-6 (review's calculation). The design does keep field off the bump; an asymmetric split or a test with a semiconductor chip would be needed for the wider claim.

#### I-4: "High coherence" rests on T1 alone (E-03)

No Ramsey or echo time is reported. Compatibility is shown for energy relaxation.

## 4. Minor and cosmetic points

- Simulated geometry (note to E-01): Fig. 8(d) has field singularities at x = 100 and 142 µm, a 42 µm gap, while Fig. 1(a) gives island radius 130 µm and gap 300 µm. Table II's transmon value (1.5e-6) equals Fig. 4's upper-axis point at 42 µm; the transmon data are plotted at 6.4e-7, the 300 µm point. No bump-surface participation is tabulated. Table II should be redone for the built device.

![Fig. 8(d) of the paper](figures/fig8d.png)

*What to look at: the bright field spots sit at x = ±100 and ±142 µm; the built device has edges near ±130 and ±430 µm. From Fig. 8(d) of Shih et al., arXiv:2608.07306v1; cropped.*

- B-04: the "above 10 ms" Purcell limit has no inputs.
- B-05: the cross-chip comparison is one qubit against three, from one run.
- A-04, A-05: square-bump yield and the 10 µm separation are stated without measurement.
- C-02: the Step 2 interquartile range lies almost wholly within that of Step 1; the Au strip is the clearer evidence.
- C-03 (Contradicted): ref. [30], the only one cited for the sentence, reports no improvement from in-situ Au [C-003]. Ref. [29] does report longer T1 with Au-capped Nb, but with ex-situ Au [C-004].
- C-10: "impurities in the metal" has no measurement behind it.
- C-11: "Au protects NbTiN" compares sets with different etch histories.
- C-12: 10 to 100 photons is above the qubits' regime, with no power sweep.
- D-02: values quoted as about 3e5 plot at 1 to 2e5.
- D-03, D-04: Fig. 4 flip-resonator points reach 4.5e5 but the same devices top out at 3.2e5 in Fig. 3f; the inverse trend rests on transmons against resonators.
- D-09: the field sweep has no bump-free control.
- D-08, D-10: a shorting bump is at a current antinode and voltage node; App. C says "current node" and App. D "voltage antinode".
- E-05: resonators being worse than qubits does not bound bump loss in the qubits; other evidence in the paper does that better.
- B-01 (note): the T1 intervals look wide for hundreds of samples, qubit 4 has a few near-zero values, and neither the bootstrap nor any cut is described.
- Reference [9]: the DOI linked in the paper (10.1038/s41578-021-00362-4) resolves to an unrelated article; the intended work is doi:10.1038/s41578-020-00262-z [C-010].
- App. D gives a simulated bump radius of 100 µm, equal to the island radius, against an 80 µm square bump in the device; Fig. 8(d) and (e) appear to draw a radius of about 80 µm. Fig. 3f labels "Au5m" and Fig. 4 "partication".

## 6. References

[6], [15], [36], [37], [35], [34], [32] and [29] broadly support their use ([6], [15] and [37] in part). [30] contradicts the sentence it is cited for: it reports no improvement in surface loss with in-situ Au. All were read as arXiv versions.

## 7. Methods

The process split and the use of many resonators with full spread shown are sound, and the bump-shorted resonators are a good test of the interconnect. Gaps: no fit models or power dependence, no T2, no DC bump measurement, no field control, a tabulated simulation that does not match the built qubit, and mismatches between Fig. 3f and Fig. 4.

## 8. What would settle the open questions

1. Correct the loss-tangent lines of Fig. 4 and redo Table II for the built geometry (I-2; needs no new measurement).
2. Au thickness series and in-situ against ex-situ Au, with power and temperature sweeps (I-1).
3. Qubits with Au removed from the field region (I-1).
4. T2 on the flip-transmons (I-4).
5. A flip-transmon with a semiconductor top chip, or a loss budget for one (I-3).
6. Bump-free field control and a DC bump chain.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: field shared equally | established |
| A-02: low participation at bump | established |
| A-03: suited to hybrid qubits | established in part |
| B-01: qubit Q about 1e6 | established |
| C-05: plating adds no resistive loss at this level | established |
| E-01: 49 % per substrate, nearly zero at bump | established |
| E-02: Au surface loss likely limits qubits | established in part |
| E-03: compatible with high-coherence circuits | established in part |
| E-04: superconducting contacts compatible with qubits | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | equal field sharing | 1 | Supported | — | High |
| A-02 | low participation at the bump | 2 | Supported | — | Medium |
| A-03 | suited to hybrid qubits | 2 | Partially Supported | Major | Medium |
| A-04 | square-bump yield | 1 | Unsupported | Minor | High |
| A-05 | 10 um separation | 1 | Unsupported | Minor | Medium |
| B-01 | qubit Q near 1e6 | 2 | Supported | — | High |
| B-02 | spread of Q | 1 | Supported | — | High |
| B-03 | fluctuations consistent with TLS | 1 | Supported | — | Medium |
| B-04 | Purcell limit | 1 | Cannot Evaluate | Minor | High |
| B-05 | reproducible across two chips | 1 | Partially Supported | Minor | High |
| C-01 | Step 1 in expected range | 1 | Supported | — | Medium |
| C-02 | Au lowers Q | 1 | Partially Supported | Minor | Medium |
| C-03 | cited report on in-situ Au | 1 | Contradicted | Minor | High |
| C-04 | Step 3 comparable to Step 2 | 1 | Supported | — | High |
| C-05 | no added resistive loss | 2 | Supported | — | Medium |
| C-06 | qubit-chip resonators comparable | 1 | Supported | — | High |
| C-07 | Au removal raises Q | 2 | Supported | — | High |
| C-08 | Au-covered MA interface dominant | 2 | Partially Supported | Major | Medium |
| C-09 | loss at or near the exposed surface | 2 | Partially Supported | Major | Medium |
| C-10 | impurities as cause | 2 | Unsupported | Minor | High |
| C-11 | Au protects the NbTiN | 2 | Partially Supported | Minor | Medium |
| C-12 | photon range relevant to qubits | 1 | Partially Supported | Minor | Medium |
| C-13 | resonators below qubits | 1 | Supported | — | High |
| D-01 | transmon participation and Q | 2 | Supported | — | Medium |
| D-02 | resonator values quoted | 1 | Partially Supported | Minor | High |
| D-03 | flip-resonators | 1 | Partially Supported | Minor | Medium |
| D-04 | inverse correlation | 2 | Partially Supported | Minor | High |
| D-05 | effective loss tangent | 2 | Contradicted | Major | High |
| D-06 | 5 um equivalent gap | 1 | Supported | — | Medium |
| D-07 | Au surface, not bumps, limits coherence | 2 | Partially Supported | Major | High |
| D-08 | bump at current node | 1 | Contradicted | Cosmetic | High |
| D-09 | field dependence from In gap | 2 | Partially Supported | Minor | Medium |
| D-10 | bump at voltage antinode | 1 | Contradicted | Cosmetic | High |
| E-01 | 49 percent and nearly zero at bump | 2 | Supported | — | Medium |
| E-02 | Au surface loss limits qubits | 2 | Partially Supported | Major | High |
| E-03 | compatibility with high coherence | 2 | Partially Supported | Major | Medium |
| E-04 | superconducting galvanic contact compatible | 2 | Supported | — | Medium |
| E-05 | bump not the limit; dielectric instead | 2 | Partially Supported | Minor | Medium |
| E-06 | data and code availability | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rosenberg et al. 2017 | full_text | confirmed |
| C-002 | Granel et al. 2026 | full_text | confirmed |
| C-003 | Chang et al. 2025 | full_text | confirmed |
| C-004 | Bal et al. 2024 | full_text | confirmed |
| C-005 | Wang et al. 2015 | full_text | confirmed |
| C-006 | Wenner et al. 2011 | full_text | confirmed |
| C-007 | Barends et al. 2010 | full_text | confirmed |
| C-008 | Kroll et al. 2019 | full_text | confirmed |
| C-009 | Klimov et al. 2018 | full_text | confirmed |
| C-010 | Scappucci et al. 2020 | full_text | confirmed |
| C-011 | Kalelkar et al. 2021 (the article ref. [9]'s DOI resolves to) | abstract | confirmed |
| C-012 | Author Correction to ref. [1], Nature 2026 | full_text | confirmed |

## Appendix C: Limits of this review

- The 4TU data set and the GitHub code were not opened (network policy and repository scope), so the Fig. 3f and Fig. 4 values are readings from the figures (about 5 %).
- C-001 to C-010 were read as arXiv versions; published versions were not opened. C-011 was read as an abstract.
- The paper's other references were checked only as records (bibliographic triage); no finding rests on them.
- Participation simulations were not rerun.
- No human has checked this review.
