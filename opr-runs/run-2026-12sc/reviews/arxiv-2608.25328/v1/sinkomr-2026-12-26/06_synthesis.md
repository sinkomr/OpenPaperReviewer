# Review of "Operation of Unshielded Kinetic-Inductance Traveling-Wave Parametric Amplifiers in Multi-Tesla Fields"

| | |
|---|---|
| Paper | arXiv:2608.25328v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports pump on/off gain of two NbTiN kinetic-inductance traveling-wave amplifiers in an applied field, one chip normal to the field and one nearly parallel. The central observations stand: the normal chip loses its gain by 0.02 T, and the parallel chip shows more than 20 dB at zero field after ramps to 2.5 T and more than 10 dB in places at 1.25 T. Narrower than written are the title's "multi-Tesla" operation (gain data stop at 1.5 T), the peak at 0.25–0.5 T (0.25 T is level with to a few dB above zero field, depending on the measure; 0.5 T exceeds zero field only at particular pump settings), and the comparison with the earlier field study, which sets on/off gain against true gain. The most important limit is that net gain under in-plane field is not reported. Two side arguments, on which no conclusion rests, do not hold as written: dissipation can lower on/off gain, contrary to p. 4, and a higher kinetic inductance would move the dispersion features to lower, not higher, frequency.

**In plain language.** The paper shows that a particular ultra-low-noise-style amplifier keeps amplifying in strong magnetic fields if the field lies along the chip. It does not yet show how much useful signal boost is left, or how quiet the amplifier is, in those fields. Some explanations offered for the behaviour are not tested.

## 2. What the paper establishes

- Perpendicular field: on/off gain of the tested chip is gone at 20 mT (B-04), with a shoulder in unpumped transmission (B-01) and loss that softens with frequency beyond a single-frequency depinning model (B-02).
- Parallel mounting: more than 20 dB on/off gain over about 6–8.7 GHz after exposure to 2.5 T (D-01); more than 10 dB above 1 T (D-02); about 10 dB or more at 1 T (D-04).
- The best pump frequency shifts upward at 0.75 T and above (D-10).
- The delay of the perpendicular chip rises smoothly with field, corresponding to under 8% change in kinetic inductance on the paper's assumption (C-01).
- The broad parameter maps and the tabulated field history are useful to anyone repeating the work.
- Also supported: junction amplifiers are field sensitive (A-01), the upper critical field estimate (A-03), the linewidth explanation of the lower perpendicular tolerance, offered as "may be" (E-03), and, with low confidence, the priority statement (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Gain is on/off only; net gain under in-plane field is unknown (D-07, E-02)

Gain is defined as pump on/off (p. 4). No unpumped transmission of the parallel chip against field is shown. True gain is on/off gain minus insertion loss [C-002], and a similar device gains several dB of insertion loss between 0 and 0.6 T [C-001]. The statement that re-tuning maintains gain therefore holds for on/off gain only, and only up to about 0.75 T. The comparison with [19] sets this on/off gain against that study's true gain, taken at pump settings optimised for signal-to-noise. Resolved by true gain (and ideally SNR improvement) of the parallel chip against field.

#### I-2: Title and peak-field statements go beyond the data (D-03, D-06)

Gain data end at 1.5 T, where fixed-setting gain is mostly about 7 dB; multi-tesla fields (2.5 T) appear only as exposures and as sweeps with no gain shown (Table III). For the peak: at fixed settings 0 and 0.25 T both reach about 24 dB and 0.5 T about 19.5 dB (Fig. 4). The settings-average is highest at 0.25 T (about 20 dB against 15.5 dB at 0 and 0.5 T), and the best single setting is also at 0.25 T (about 26 against 23.4 dB at 0 T; about 1 dB apart without the 13.9 GHz panel). The best setting at 0.5 T, 21.6 dB, is below both (Fig. 5). Resolved by separately optimised, repeated gain at each field, and by the Jan. 7 data above 1.5 T.

#### I-3: Mechanism statements for the parallel chip rest on perpendicular data (C-03, C-04)

Kinetic inductance and unpumped loss were measured only for the perpendicular chip, up to 47 mT. The conclusions that the gain loss is not from condensate suppression and that re-tuning compensates are read across to the parallel chip, which carries the headline. In the perpendicular chip no re-tuning restores gain at 20 mT. The unchanged profile shape (p. 4) is offered for both chips, but no calculation shows what a change in kinetic inductance would do to it. Resolved by delay and |S21| of the parallel chip.

## 4. Minor and cosmetic points

- A-02: H_C1 ≈ 18 mT is the bulk value at λ = 200 nm; with the λ = 450 nm used in Fig. 3 it is about 4 mT, and a 1 µm strip admits vortices near 7 mT [C-001 formula].
- A-04: Ic decreases monotonically only over the top of each range; lower down it jumps by up to 140 µA against ±5 µA.
- A-05: pump-power dependence is never shown; orientation is confounded with chip.
- C-05: "pure dissipation would be invisible" in on/off gain is contradicted: loss distributed along the line attenuates the pump and lowers on/off gain, as the conclusion itself says.
- D-12: the pump-frequency shift is explained with the wrong sign. The dispersion features of a stub-loaded line scale as (LC)^(-1/2), so an 8% rise in inductance gives −4% (about −0.57 GHz at 14.2 GHz), while about +0.4 GHz is observed. No calculation is shown; loss-driven changes of the optimum or of the nonlinear phase term are untested candidates.
- E-05: the dissipation model, offered as "plausible", rests on loss measured out of plane only.
- B-03: the "1/H" curve in Fig. 2 has an offset of about 3 mT.
- B-05: "no transmission by 20 mT" conflicts with Fig. 2 (about 5–20 dB of loss).
- C-02: the GL curve uses parameters outside the quoted range, without a sensitivity study.
- D-08: the stated rise of the best field with pump frequency is within colour resolution.
- D-09: points are excluded as "no longer superconducting" with no independent indicator.
- D-11: the 400 MHz shift holds near 300 µA, not for the best setting at 0.5 T.
- E-04: thinner film is one candidate among misalignment, ground plane and gain definition.
- E-06: quantum-limited operation in field is an expectation; noise was not measured.
- D-05 (cosmetic): the conclusion writes 0.25–0.5 mT for 0.25–0.5 T.
- Eq. 3 writes O(ΔI³) for the error of a central second difference, which is O(ΔI²).
- The colour scale of Fig. 5 is hard to read, and its averaging domain (dB or linear power) is not stated.

## 6. References

[19] supports its use as the earlier field study, but not the like-for-like gain comparison [C-001]. [21] supports the device description [C-002]; a publisher correction is registered for it and was not read. [20] describes the stopband phase matching [C-003]; [26] gives the NbTiN λ and ξ used in the estimates [C-005]. Records of 35 references with identifiers were looked up; none failed to exist. The other references were not opened.

## 7. Methods

Dense frequency sampling, a broad grid of bias and pump settings, a smooth delay measurement and a tabulated magnet history are sound. The gaps are the gain definition, field history and zero-field reference, unquantified alignment, unstated averaging and exclusion, undocumented conversion and GL inputs, no replication or gain uncertainty, and no data or code statement (05_methods.md).

## 8. What would settle the open questions

1. Unpumped |S21| of the parallel chip against field relative to the bypass (net gain). 
2. Optimised gain at each field, repeated, after a flux-free reference.
3. A solver calculation of phase matching and gain with raised L_k and measured loss.
4. Noise or SNR improvement in field.
5. An angle scan to fix the alignment, and both chips in one orientation.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: gain vanishes at 0.02 T perpendicular | established |
| D-01: >20 dB after multi-tesla exposures (on/off) | established |
| D-02: >10 dB above 1 T near parallel (on/off) | established |
| D-03: peak gain at 0.25–0.5 T | established in part |
| D-06: operation in multi-tesla fields (title) | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Junction amplifiers are field sensitive | 1 | Supported | none | Medium |
| A-02 | NbTiN H_C1 ≈ 18 mT | 1 | Partially Supported | Minor | Medium |
| A-03 | NbTiN H_C2 ~22 T | 1 | Supported | none | Medium |
| A-04 | Ic falls monotonically at high field | 1 | Partially Supported | Minor | High |
| A-05 | Parameter space explored | 1 | Partially Supported | Minor | High |
| B-01 | Two transitions, two vortex populations | 2 | Supported | none | Medium |
| B-02 | Single-ω0 GR model is insufficient | 1 | Supported | none | Medium |
| B-03 | ω0 falls with field, compared with 1/H | 2 | Partially Supported | Minor | Medium |
| B-04 | Perpendicular field of 0.02 T removes gain | 1 | Supported | none | High |
| B-05 | No transmission by 20 mT | 1 | Contradicted | Minor | High |
| C-01 | ΔL_k below 8% out of plane | 2 | Supported | none | Medium |
| C-02 | Data depart from Meissner-state GL | 2 | Partially Supported | Minor | Medium |
| C-03 | Field-induced L_k change can be compensated | 2 | Partially Supported | Major | Medium |
| C-04 | Gain loss is not from condensate suppression | 2 | Partially Supported | Major | Medium |
| C-05 | Dissipation cannot show in on/off gain | 2 | Contradicted | Minor | High |
| D-01 | >20 dB gain after multi-tesla exposure | 2 | Supported | none | High |
| D-02 | >10 dB above 1 T near parallel | 2 | Supported | none | High |
| D-03 | Peak gain at 0.25–0.5 T | 2 | Partially Supported | Major | Medium |
| D-04 | ~10 dB at 1 T | 2 | Supported | none | High |
| D-05 | Peak at 0.25–0.5 mT | 1 | Contradicted | Cosmetic | High |
| D-06 | Operation in multi-tesla fields | 2 | Partially Supported | Major | High |
| D-07 | Re-tuning maintains gain | 2 | Partially Supported | Major | Medium |
| D-08 | Best field rises with pump frequency | 2 | Unsupported | Minor | Medium |
| D-09 | Excluded points were not superconducting | 1 | Unsupported | Minor | High |
| D-10 | Optimum pump moves up with field | 2 | Supported | none | Medium |
| D-11 | 0.5 T needs ~400 MHz re-tuning | 2 | Partially Supported | Minor | Medium |
| D-12 | Higher L_k moves phase matching up | 2 | Unsupported | Minor | Medium |
| E-01 | First field study of NIST devices | 1 | Supported | none | Low |
| E-02 | Higher gain and field tolerance than [19] | 2 | Partially Supported | Major | High |
| E-03 | Lower ⊥ tolerance from wider strip | 2 | Supported | none | Medium |
| E-04 | Better in-plane tolerance from thinner film | 2 | Unsupported | Minor | Medium |
| E-05 | Vortex dissipation reduces gain | 2 | Partially Supported | Minor | Medium |
| E-06 | Quantum-limited measurements in tesla fields | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Janssen et al. 2026 (arXiv:2509.15043v2) | full_text | confirmed |
| C-002 | Howe et al. 2026 (arXiv:2507.07706v1) | full_text | confirmed |
| C-003 | Malnou et al. 2021 (arXiv:2007.00638v2) | full_text | confirmed |
| C-005 | Müller et al. 2022 (arXiv:2112.08296v1) | full_text | confirmed |

## Appendix C: Limits of this review

- Values from Figs. 2–5 were read from the rendered PDF; Fig. 5 values were decoded from pixel colours and are good to about ±0.5–1 dB.
- [19], [20], [21] and [26] were read as preprints; the published versions and the registered correction to [21] were not opened.
- References [13], [22]–[25], [27]–[36], [40], [41] were not read; [13] appears only through A-01, whose basis is [19].
- The narrow-strip entry-field formula is taken from [19], not from its original source, and the bulk H_C1 expression is a textbook formula recalled, not checked against a source in this run.
- No raw data or code were available.
