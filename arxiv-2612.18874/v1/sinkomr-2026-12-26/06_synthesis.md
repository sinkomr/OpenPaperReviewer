# Review of "Fully autonomous tuning of a modular spin qubit tile"

| | |
|---|---|
| Paper | arXiv:2612.18874v1 |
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

The paper reports an automated pipeline that takes one tile of a germanium crossbar chip from charge-sensor tuning to a singlet-triplet qubit and two driven single-spin qubits within an hour. That core demonstration holds, for one tile and one run. One thing needs narrowing. The Rabi oscillations shown before and after swarm optimisation (Fig. 4d) are not like for like: the optimised traces were taken after the magnetic field was also changed, and at about half the drive frequencies of the resonances shown beside them. The optimiser does raise its own score at a fixed field, but the gain seen in the figure cannot be credited to it alone.

**In plain language.** A computer program set up tiny quantum bits on a chip without a person steering it, and the data show that it worked once. A further tuning step did improve its own measure, but the before-and-after pictures also involve a change of magnetic field, so they overstate how clearly the step is shown to help. How often the program would succeed on other chips is not known.

## 2. What the paper establishes

- The pipeline exists and ran through its stages on one tile (A-01, A-02, G-04), with the autonomous tune-up of both qubit types within an hour (G-01). Sensor optimisation is shown in detail (B-01, B-02), and the double-dot score built from network outputs reached a usable regime (B-03, B-06).
- The target charge transition was found and spin blockade shown with reference and mirrored-pulse controls (C-01, C-02), then visibility was raised by fine-tuning (C-04). A singlet-triplet qubit was tuned (C-05).
- Ramp times were calibrated against a simulation, two resonances were detected clearly and Rabi oscillations were obtained at both before any manual optimisation (D-01, D-02, D-04).
- Within one optimiser round the score rose as stated (E-01); the score is insensitive to sensor offset and gain (E-05).
- The networks were trained on simulation and benchmarked on experimental images, with 92% regime accuracy (F-01, F-02).
- The abstract's "tools toward" high-throughput characterisation is worded in proportion to a single-tile demonstration (G-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The optimiser comparison includes a field change (E-02, E-03)

Fig. 4b places the two resonances at 175 and 191 MHz. The optimised Rabi traces, shown as "following optimisation" in Fig. 4d, were driven at 92.04 and 106.44 MHz (Fig. S7 caption). The Fig. S6 caption states that between rounds four and five the field was changed from (5.18, 20.00, 0.00) to (−19.80, 19.31, −0.82) mT, and that "No other parameters, including dc voltages, were otherwise adjusted." At the new field the random starting swarm already had a best score of 0.642, close to the 0.658 reached by four optimised rounds at the old field. No Rabi trace taken at the new field before optimisation is shown. A related study of hole-spin qubits on a tile of the same kind of chip finds that coherence times change several-fold with field orientation [C-004]. The main text gives "a time scale of ∼20 minutes", while the five rounds hold 14,312 evaluations against 5,632 in the last one.

The authors can answer that the fifth round, at one field, took the best score from 0.642 to 0.917 and the median from 0.117 to 0.697 (E-01), and that the field change is disclosed in the supplement. Both are right. What stands: the optimiser raises its readout-contrast score at fixed field. What is not shown: that it alone produced the longer-lived oscillations of Fig. 4d (right), a gain in coherence, or that reaching them takes about 20 minutes.

*Would resolve it:* Rabi traces before and after one optimisation at one field, with fitted decay time, visibility and wall time; or a caption that states field and frequency for each panel.

## 4. Minor and cosmetic points

- A-03: fallbacks are tabulated but never exercised; cannot be evaluated without code or a logged case.
- A-04: the sensor search bounds in Table S1 differ from those of Fig. 2a; the screening-gate voltage is not listed.
- B-04: the single-dot maximum score is 0.60, not 0.55, once the tunnel-coupling term of the Fig. 2d example is counted (Eq. 2 and S2-S3).
- B-05: "single-hole occupancy is near-guaranteed" has no measured error rate.
- B-07: the remark on non-stationary kernels is not tested.
- C-03: the g-factor-difference reading of the S-T0 oscillations has no field dependence; 11.8 MHz (Fig. 3f) lies below the 16 MHz Larmor splitting (Fig. 4b), which needs different operating points or fields to be explained.
- D-03: no comparison with threshold detection is made.
- E-04: "lightweight" relative to CMA-ES has no cost comparison.
- G-01: "within 1 hour" holds for the autonomous steps (about 50 min to resonance detection). Fig. 1d runs to 70 min; its last 20 min appear to be the manually launched optimiser (p. 9-10), which the caption should say.
- G-03: one run needed no supervision once started; "back-to-back and around the clock" is a prospect, since multi-tile validation is still to come (p. 10-11). Earlier autonomous tuning was reported with 10 successes in 13 runs [C-001] (a different device, read as a preprint).
- F-03: 40 absent-line cases versus 55 single-dot images. F-04: detection threshold chosen on the test images.
- F-05, F-06: extension to other geometries and FPGA implementation are untested.
- G-07: the cited sweet-spot preprint does not mention the swarm module in its text.
- Wording and references (no claim affected): S6 cites Fig. S8 and S13 where S9 and S14 are meant; S4 and the loss section cite Fig. S10 for the projection head (S11); Fig. S7 cites "Fig. 4c (right)" for 4d; Table S1 lists ramps to 80 µs while Fig. 4a stops near 8 µs. Ref. [40]'s DOI did not resolve on 2026-12-26; Ref. [6] is listed in the registry under a collective first author.
- Open question, not judged: the physical P2 values of the optimised pulse (Fig. S7c, about −170 to −155 mV) are far from vP2 ≈ −247 mV of the tune-up (Fig. 3); the virtual-to-physical mapping is not given.

## 6. References

Deep-dives [41], [40], [49], [68] support the paper's use of them (all read as preprints). [67] supports the mechanism in a related device only. [69] (the cited preprint, read in full) does not report using the swarm module.

## 7. Methods

Sound: mirrored-pulse and reference controls for blockade, benchmarks on experimental images, detailed architecture and hyperparameter tables. Gaps: one run without success rate; unlabelled last segment of the runtime plot; optimiser comparison across fields; frequencies not reconciled between Fig. 3 and 4; image origin and threshold independence; code and data not yet released.

## 8. What would settle the open questions

1. (Resolves I-1) One optimisation run at a fixed, stated field with before and after Rabi fits and wall time.
2. Cold-start runs on several tiles with a success rate.
3. A timestamped run log.
4. S-T0 and Larmor frequencies at one field and operating point.
5. Release of code, run configuration and data.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: an autonomous tuning pipeline for crossbar chips is introduced | established |
| C-05: it tunes up a singlet-triplet qubit | established |
| D-04: it tunes up a pair of Loss-DiVincenzo qubits | established |
| G-01: both within 1 hour | established |
| G-02: tools toward high-throughput characterisation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Autonomous pipeline introduced | 2 | Supported | none | Medium |
| A-02 | Extended finite-state machine | 1 | Supported | none | Medium |
| A-03 | Failure triggers fallback | 2 | Cannot Evaluate | Minor | High |
| A-04 | Cold start with Table S1 bounds | 2 | Partially Supported | Minor | Medium |
| B-01 | Single-score sensor optimisation | 1 | Supported | none | High |
| B-02 | Score penalises spurious peaks | 1 | Supported | none | Medium |
| B-03 | Network features measure proximity | 2 | Supported | none | High |
| B-04 | Single-dot score maximum | 1 | Contradicted | Minor | High |
| B-05 | Single-hole occupancy near-guaranteed | 2 | Unsupported | Minor | Medium |
| B-06 | Charge counting bypassed | 1 | Supported | none | Medium |
| B-07 | No need for non-stationary kernels | 2 | Unsupported | Minor | Medium |
| C-01 | Target transition identified | 2 | Supported | none | Medium |
| C-02 | Blockade, not latching | 2 | Supported | none | High |
| C-03 | ST oscillations from g-factor difference | 2 | Unsupported | Minor | Medium |
| C-04 | Nelder-Mead improves visibility | 1 | Supported | none | High |
| C-05 | Singlet-triplet qubit tuned autonomously | 2 | Supported | none | High |
| D-01 | Ramp times prepare the antiparallel state | 2 | Supported | none | Medium |
| D-02 | Both Larmor frequencies detected | 1 | Supported | none | High |
| D-03 | More robust than conventional detection | 2 | Unsupported | Minor | High |
| D-04 | Pair of LD qubits tuned autonomously | 2 | Supported | none | Medium |
| E-01 | Swarm score rises within a round | 1 | Supported | none | High |
| E-02 | Marked improvement in about 20 minutes | 2 | Partially Supported | Major | High |
| E-03 | Fig. 4d left/right as before/after | 2 | Partially Supported | Major | High |
| E-04 | Lightweight alternative to CMA-ES | 2 | Unsupported | Minor | Medium |
| E-05 | Score invariant to offset and gain | 1 | Supported | none | High |
| F-01 | Models trained only on simulation | 1 | Supported | none | Medium |
| F-02 | Regime classifier accuracy 92% | 2 | Supported | none | Medium |
| F-03 | Absent line families handled | 2 | Partially Supported | Minor | Medium |
| F-04 | Triple-point precision and recall | 2 | Partially Supported | Minor | High |
| F-05 | Methods extend to other geometries | 2 | Unsupported | Minor | High |
| F-06 | FPGA implementation feasible | 2 | Unsupported | Minor | Medium |
| G-01 | Both qubit types within one hour | 2 | Supported | none | Medium |
| G-02 | Tools toward high-throughput characterisation | 2 | Supported | none | Medium |
| G-03 | Round-the-clock operation without supervision | 2 | Partially Supported | Minor | Medium |
| G-04 | One loop replaces manual coordination | 1 | Supported | none | Medium |
| G-05 | QARPET gives statistical access | 1 | Supported | none | High |
| G-06 | Latin-hypercube PSB search | 1 | Supported | none | Medium |
| G-07 | Module used in sweet-spot study | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Schuff et al., arXiv:2402.03931 (preprint of Ref. [41]) | full_text | confirmed |
| C-002 | Carlsson et al., arXiv:2506.10834 (preprint of Ref. [40]) | full_text | confirmed |
| C-003 | Tosato et al., arXiv:2504.05460 (preprint of Ref. [49]) | full_text | confirmed |
| C-004 | Poggiali et al., arXiv:2612.04055 (Ref. [69]) | full_text | confirmed |
| C-005 | Kelly et al., arXiv:2504.06898 (preprint of Ref. [68]) | full_text | confirmed |
| C-006 | Jirovec et al., arXiv:2111.05130 (preprint of Ref. [67]) | full_text | confirmed |
| C-007 | Stano and Loss, arXiv:2107.06485 (checklist benchmark) | full_text | confirmed |
| C-008 | Marchand et al. (Ref. [18]), triage only | metadata | unverified |
| C-009 | Hickie et al. (Ref. [34]), triage only | metadata | unverified |
| C-010 | Katiraee-Far et al. (Ref. [37]), mentioned under E-04 | metadata | unverified |
| C-011 | Noack et al. (Ref. [64]), mentioned under B-07 | metadata | unverified |

## Appendix C: Limits of this review

- Data and code are not yet released; autonomy and timing cannot be checked beyond the paper's figures.
- Refs. [41], [40], [49], [68], [67] were read as preprints; published versions were not opened. Ref. [37] had no open copy. Refs. [18], [34], [37] and [64] were not opened; no finding rests on them. Other references were checked by record only, or not at all ([71]).
- Values read from figures carry the stated reading uncertainties.
- Ref. [69] was searched by its extracted text; text within its figures was not searched.
