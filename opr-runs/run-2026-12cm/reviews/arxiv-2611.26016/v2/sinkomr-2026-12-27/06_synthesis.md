# Review of "Topology-Enabled Self-Verification of Quantum Hall Resistance Standards"

| | |
|---|---|
| Paper | arXiv:2611.26016v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes the SPQR criterion: compare rotationally equivalent outer-terminal readings of a quantum Hall array and compute Φ = 1 − det(SᵀS)^(-1/2) (ε/μ)^n as a confidence that no element has broken down, then applies it to design examples and one six-element graphene chip. The chip data are consistent with quantization and the circuit arithmetic reproduces. The probabilistic reading does not hold. The factor (ε/μ)^n is the prior chance that all n arms carry independent faults that all fall within the noise. For one localized fault, the case the paper is about, the same prior gives about ε/μ, and none of the examples then reaches 5σ unless faults are assumed rare beforehand (prior probability below about 1e-5 to 5e-4), which the paper neither states nor measures. Faults common to all arms or in a shared shunt leave the readings equal, so only a comparison with nominal could reveal them. No faulted case is measured.

**In plain language.** The paper says a few measurements from the outside of a chip can show, almost with certainty, that nothing inside is broken. The measurements do show that this chip has no large single fault. The near-certainty number answers a different question, one in which every branch is broken at once.

## 2. What the paper establishes

- The device shows quantized plateaus (D-01), and six CCC sets put its 2R_H/3 output within about 0.03 µΩ/Ω of nominal (D-06). Error bars fall with higher current (D-05) and one CCC point agrees with the DCC (D-04). Doping and superconducting interconnects behave as described (A-01, A-02).
- All six elements were tested for longitudinal resistance, with values below about 1 mΩ (within D-07).
- The design resistances, element counts and terminal amplification factors recompute (C-01, C-02, C-05), as does the change of variables for square matrices (B-01). The paper states that systematic offsets are outside the criterion (B-06). A single bad element can corrupt an array and element-by-element testing does not scale (E-01, E-02).
- Read deterministically, agreement of the pair readings rules out unequal faults much larger than the noise. For this chip that means no single element with more than a few mΩ of excess resistance (first-order estimate, D-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Φ is not the probability that a hidden localized fault is absent (B-03, B-04, C-03, C-06, D-03, D-10, E-03, E-05)

Eq. 3 integrates a fault prior over the measurement window, giving P(readings within ε | all n arms faulty). The prior gives zero weight to a healthy arm and there is no step to P(fault | readings). With one faulty arm the other defects are zero and the chance of hiding is P(|δ| ≤ ε) ≈ ε/μ. With the paper's own numbers:

| Case | ε/μ (pass probability, one fault present) | Eq. 7 value | 5σ (5.7e-7) with one fault? |
|---|---|---|---|
| device | 2.6e-3 | 8.6e-9 | no |
| 100 Ω | 6.7e-3 | 1.5e-7 | no |
| 1 MΩ star-mesh | 1.1e-3 | 6.9e-10 | no |
| 1 GΩ, n=4 (n=5) | 0.057 | 5.2e-6 (3e-7) | no |
| 1 TΩ, n=5 (n=4) | 0.021 | 2.0e-9 (9e-8) | no |

The strongest reply is that faults are rare: with a prior fault probability π the chance of a hidden fault is about π·ε/μ. That reaches 5σ only for π below 2.2e-4 (device), 8.6e-5 (100 Ω), 5.2e-4 (1 MΩ), 1.0e-5 (1 GΩ) or 2.8e-5 (1 TΩ), and the confidence would then rest on that assumption, not on the measurements.

Derivation and speculation are distinct here: the table is a calculation under the paper's Laplace prior; a different prior changes the values. Raising n does not suppress a single fault (B-04), so the preference for higher n and the efficiency measure inherit the problem (C-06). Equal faults in all arms, or a fault in a shared shunt, give equal pair readings; only the comparison with nominal that p. 10 requires, and a spread-based ε does not make, could see them (E-05). Resolution: a posterior with a fault-occurrence model, or injected-fault trials; and list the fault classes the test cannot see.

#### I-2: No experiment tests the confidence level (D-08)

One chip, expected to be healthy, gives no accept/reject rate. The 5σ statement is Eq. 8 evaluated under assumptions (Sec. V, Fig. 4). The ρxx data show health, not the ability to detect ill health. Resolution: drive one element into dissipation or add a known series resistance to one arm, repeat, and compare rejection rates with Φ.

### 3.2 Major

#### I-3: The inputs μ and independence are assumed (A-04, A-06)

μ_i = 1 Ω is called conservative. It is plausible as a low scale for abrupt breakdown (SM Sec. 4), not as a metrological threshold: the CCEM graphene guide asks for Rxx near 10 µΩ to hold nΩ/Ω uncertainty [C-002], and the cited breakdown study read here uses an onset criterion near 0.01 Ω [C-006]. P(A) scales as μ^-n. Arm faults are taken as independent although arms share a drive current, temperature, field, growth and, in three designs, a shunt.

#### I-4: The 1 GΩ and 1 TΩ projections assume an unshown noise floor (C-04, C-07)

100 nΩ/Ω is assumed, and its cited support could not be checked (C-07: Cannot Evaluate). The part of [25] that was read reports agreement between bridges below 1 µΩ/Ω, not a noise floor [C-008]; a NIST study quotes 1.3–1.6 µΩ/Ω at 10–100 MΩ [C-007]. At 1 µΩ/Ω, Eq. 8 gives P ≈ 0.03 (1 GΩ, n=5) and 9e-4 (1 TΩ, n=4).

#### I-5: Dropping per-element checks is not shown to be justified (D-09)

Common or weak faults pass the cyclic test, and Sec. V itself says common-mode contributions elude detection. For this chip the full value is verified directly by the CCC comparison with nominal (Fig. 4(d)), not by Φ. Resolution: keep that comparison, or sampled internal measurements, in the procedure.

## 4. Minor and cosmetic points

- A-03: dissipation does not fix the sign of the element resistance change; s can be either sign [C-002], [C-003].
- B-05: ε is defined as a spread (p. 9, SM Sec. 3) but used as a tolerance against nominal (p. 10). Two runs in Fig. 4(c) lie outside ±0.05 µΩ/Ω, the pair means inside; state how ΔR_k is formed. The device conclusion does not turn on it.
- D-07: the ρxx data support the chip's health; they were taken after remounting and do not test detection.
- A-05: Laplace is reasonable given only a scale; that it is conservative is not shown.
- B-02: V ≤ (2ε)^n fails for N > n. In SM Sec. 6 the area is 5.20 ε², so P = 0.75 (ε/μ)², not 0.58 (ε/μ)².
- B-07: the analogy to particle physics does not set a threshold.
- C-08: [32] shows 236 elements, not 300; Fig. 2(a) omits that the 100 Ω design needs 774.
- C-09: the single-element mapping borrows the array's ε and uses no data.
- E-04: qubit and semiconductor uses are proposals.
- SM Sec. 1 describes the DCC on the 8.60 kΩ output; Fig. 4(c) shows 12.9 kΩ pairs. Fig. 2(b) has a tick label above 100 %. Ref. [30] is "[URL]". SM Sec. 3 says "experimental setup at 1 GΩ" though none was measured.

## 6. References

[32] supports a 236-element array, not 300. [29] gives no 1 Ω breakdown scale in the preprint read. [27] could not be opened. [25] was read only as an abstract and does not show the quoted noise floor in what was read; [26] was not read. Poirier et al. on array validation by circuit analysis [C-004] is relevant and not cited.

## 7. Methods

Bridge work: Type A errors, calibrated standards and a cross-check are sound; Type B budget and run rule are missing. ρxx: all elements tested, at other currents. Criterion: algebra sound for square S, interpretation not. Controls: none with a fault. Data: no availability statement.

## 8. What would settle the open questions

1. Injected single-element fault of known size, with the accept/reject outcome (smallest set for I-2).
2. A single-fault and common-fault analysis of detection probability, with the posterior stated (with item 1, resolves I-1).
3. μ tied to the accuracy target and measured s; tolerance ε fixed from the budget.
4. DSB noise data at 1 GΩ and 1 TΩ.
5. ρxx at the bridge currents in the same cooldown.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: criterion bounds the likelihood of hidden localized defects | not established |
| E-05: validation strictly through outer terminals | established in part |
| D-08: experiment confirmed 5σ | not established |
| D-03: device Φ ≈ 0.999999991, beyond 5σ | established in part |
| E-02: testing every element of an array is unfeasible | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Doping of the device | 1 | Supported | — | Medium |
| A-02 | No proximity-induced deviation | 1 | Supported | — | Medium |
| A-03 | Breakdown can only add resistance | 2 | Contradicted | Minor | High |
| A-04 | μ_i ≈ 1 Ω is a conservative breakdown scale | 2 | Partially Supported | Major | Medium |
| A-05 | Laplace prior is the rigorous, conservative choice | 2 | Partially Supported | Minor | Medium |
| A-06 | Arm failures are independent | 2 | Unsupported | Major | High |
| B-01 | Change of variables to terminal space | 1 | Supported | — | High |
| B-02 | Polytope volume bounded by (2ε)^n | 2 | Contradicted | Minor | High |
| B-03 | Φ bounds the likelihood of hidden localized defects | 3 | Unsupported | Critical | High |
| B-04 | Larger n means more confidence against localized breakdown | 2 | Unsupported | Major | High |
| B-05 | ε is the standard deviation and also the acceptance window | 2 | Partially Supported | Minor | High |
| B-06 | Systematic offsets are outside the criterion | 2 | Supported | — | High |
| B-07 | 5σ is a reasonable acceptance threshold | 2 | Unsupported | Minor | Medium |
| C-01 | Design values | 1 | Supported | — | High |
| C-02 | Star-mesh amplification of μ_n | 1 | Supported | — | High |
| C-03 | 100 Ω and 1 MΩ exceed 5σ at n=3 | 2 | Partially Supported | Major | High |
| C-04 | 1 GΩ and 1 TΩ reach 5σ below 300 elements | 2 | Unsupported | Major | High |
| C-05 | 1 MΩ element counts | 1 | Supported | — | High |
| C-06 | Star-mesh is favoured for self-diagnosis | 2 | Partially Supported | Major | Medium |
| C-07 | DSB noise slightly under 100 nΩ/Ω | 2 | Cannot Evaluate | Major | Low |
| C-08 | 300-element benchmark | 1 | Partially Supported | Minor | High |
| C-09 | Single-element four-reading test passes 5σ | 2 | Partially Supported | Minor | High |
| D-01 | Plateau formation in all configurations | 1 | Supported | — | High |
| D-02 | Low-field asymmetry is irrelevant at 9 T | 1 | Supported | — | Medium |
| D-03 | Device reaches Φ ≈ 0.999999991 | 3 | Partially Supported | Major | High |
| D-04 | CCC cross-check agrees with DCC | 1 | Supported | — | Medium |
| D-05 | Doubling current reduces Type A uncertainty | 1 | Supported | — | Medium |
| D-06 | Six CCC sets on the full array | 1 | Supported | — | High |
| D-07 | ρxx data independently validate the SPQR result | 2 | Partially Supported | Minor | High |
| D-08 | Experiment confirmed a 5σ confidence level | 3 | Unsupported | Critical | High |
| D-09 | Per-element ρxx is not needed | 3 | Unsupported | Major | High |
| D-10 | Secondary outputs inherit the assurance | 2 | Unsupported | Minor | Medium |
| E-01 | A single bad element can corrupt an array silently | 1 | Supported | — | High |
| E-02 | Testing every element is unfeasible for large arrays | 1 | Supported | — | High |
| E-03 | A long-sought solution to array verification | 3 | Partially Supported | Major | Medium |
| E-04 | Potential uses in quantum computing and chip testing | 2 | Unsupported | Minor | Medium |
| E-05 | Validation strictly through outer terminals | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He et al., Nat. Commun. 13, 6933 (2022) | full_text | confirmed |
| C-002 | CCEM graphene companion guide, Metrologia 63, 039001 (2026) | full_text | confirmed |
| C-003 | Delahaye and Jeckelmann, guidelines draft (BIPM, 2002) | full_text | confirmed |
| C-004 | Poirier et al., arXiv:cond-mat/0203231 | full_text | confirmed |
| C-005 | Jeckelmann and Jeanneret, Rep. Prog. Phys. 64, 1603 (2001) | metadata | unverified |
| C-006 | Alexander-Webber et al., Phys. Rev. Lett. 111, 096601 (2013) | full_text | confirmed |
| C-007 | Jarrett et al., arXiv:2304.11243 | full_text | confirmed |
| C-008 | Oe et al., Metrologia 59, 065007 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- [27] not reached (OpenAlex and arXiv searched, nothing open). [25] abstract only; NIST repository blocked by network policy. [26] not read. Preprint or repository versions were read for [29], [32] and the guide.
- [2], [16], [28], [31], [33] were not read for content.
- The BIPM guidelines source is a 2002 draft, not the published 2003 text.
- The measurement data are not available; values from figures were read by eye.
- The single-fault figures assume the paper's own prior and first-order linear response.
