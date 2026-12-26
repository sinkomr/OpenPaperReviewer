# Review of "Real-Time Cryo-CMOS Photon-Number Readout from a Single SNSPD"

| | |
|---|---|
| Paper | arXiv:2611.34135v1 |
| Notices on the paper | none found on the arXiv page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a circuit at 4 K that compares the edge time of one SNSPD pulse with a laser clock and emits a digital pulse only for single-photon events, and uses it to herald photons from a down-conversion source. The central results hold: the circuit separates one from two or more photons (the released data agree with a timing histogram to 0.1 %), and the latency of 13.9 ns is reproduced from the released traces. The weaker part is the quantitative case for the heralding. The quoted 24 % g(2) reduction applies only at the lowest pump power (12.6 % at the power shown in Fig. 4b) and its ± 5 % comes from a faulty error calculation; one comparison value (20 %) does not match the preprint of its source, which gives 27 %; and "state-of-the-art" selection is not shown by a g(2) comparison. The unchanged single-photon probability per herald is correct, but comes with an unreported loss of herald rate.

**In plain language.** The authors made a small cold electronic circuit that can tell, within about 14 billionths of a second, whether a light detector was hit by exactly one photon. That works. How much it improves a single-photon source, and how it ranks against other methods, is stated more favourably or less precisely than the data support.

## 2. What the paper establishes

- The circuit passes single-photon events and rejects higher numbers, with a flat operating plateau (A-01, A-02, B-01, B-03, C-08). In the released delay scan the passed fraction, 0.384, equals that of the timing histogram.
- A latency of about 13.9 ns from detector to output, obtained by a three-step calibration that can be reproduced (B-09), at least comparable to an earlier cryogenic circuit (B-10), and suitable in principle for feedforward (B-12).
- Delay can be tuned by a supply voltage (B-05); power use is far below the 4 K cooling budget (B-08).
- Heralding with the filter reduces multi-photon content against an all-click control at all six pump powers, with a multi- to single-photon ratio lower by up to 34.0 % (C-01, C-02, D-02); losses, not discrimination, limit the gain (C-05).
- The single-photon probability per herald is the same with and without filtering (C-03).
- Data, scripts and raw time tags are openly deposited, which made the checks in this review possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The g(2) reduction holds at one power and has no valid error bar (C-04)

Recomputed from the released distributions [C-001], the reduction is 12.6, 16.1, 20.2, 22.2, 22.3 and 24.1 % from the highest to the lowest pump power. The paper quotes the last as the result "for the same optical power" without saying which. The released error function overwrites its running sum, so only the four-photon term survives, and takes count rates as counts. Poisson resampling gives about ± 1.1 % at that power, and less elsewhere, for integration times of about 300 s inferred from the released rates (not stated). The narrower statement: g(2) falls by 13 to 24 % depending on source brightness. Resolve by quoting the reduction against mean photon number with corrected errors.

#### I-2: The comparison with other work is not supported as written (C-06, C-07)

The paper cites 20 % for Davis et al. The preprint of that work (both versions) gives g(2) from 0.430 to 0.312, which is 27 %, and describes real-time, not post-processed, heralding [C-004]; the published abstract repeats the 0.118 difference. The published full text and a correction notice [C-014] were not opened, so this finding carries Medium confidence. With 27 % and 26.9 % [C-005], the present 24 % (the best of six settings) is below two of the three comparison values, above only 13 % [C-003]. A g(2) ratio also depends on heralding efficiency and brightness, so it cannot show "state-of-the-art photon-number selection"; confusion probabilities P(1|2) and P(2|1) would.

## 4. Minor and cosmetic points

- B-02 (Minor): peak spacing is preserved, but two- and three-photon peaks are clearly broader than in the reference.
- B-04 (Minor): the NAND gray zone as cause of the blurring is not tested.
- B-06 (Minor): the two delay-tuning methods are compared at different illumination.
- B-07 (Minor): the total of 12.8 mW is reproduced, but the split 4.8 + 4.9 mW cannot be derived from Table I and appendix D.
- B-11 (Minor): no data for timing shifts of "hundreds of picoseconds".
- A-06 (Minor): efficiency ± 5 % and "due to the large area" unsupported by a budget or geometry.
- C-09 (Minor): the POVM correction is a non-unique pseudo-inverse; absolute g(2) at high power depends on it at the 5 to 10 % level. Corrected points also sit about 5 % above the simulation at high power, which is not discussed.
- D-01 (Minor): the TDC reference shares the circuit's amplifier, trigger and latch.
- D-03 (Minor): with one output, the circuit reports "exactly one" or "not one"; it cannot tell zero from two or more.
- D-04 (Minor): extending to two against three photons is not built or simulated. In the Fig. 3c delay scan the minimum between those peaks is 0.74 of the smaller peak (TDC 0.38; two-photon width 220 against 138 ps), while the supply-voltage scan of Fig. 5b gives about 0.33. Expected confusion probabilities would settle it.
- D-06 (Minor): the 10^-17 J/bit figure could not be checked.
- C-12 (Cosmetic): caption mean photon number 0.45; released data give 0.432.
- D-05 (Cosmetic): [36]'s abstract gives 20 µW, not 33 µW.
- C-03 (Supported; a caveat): the paper reports no herald rates. At the highest power heralds fall from 204 to 149 kcps, and heralds with one detected signal photon from 81 to 59 kcps [C-001]. At equal g(2), filtering gains only about 3 % in herald rate there, against about 26 to 28 % at low power (interpolated between pump settings).
- Without a claim id: the latency's ± 0.3 ns has no stated origin (B-09); the circuit needs an external laser clock and delay generator; the analog front end uses SiGe transistors, so "Cryo-CMOS" describes the logic stage.

## 5. Concerns raised at intake

Not a focused review.

## 6. References

[20], [34] support their cited values. [28] supports the 20 ns figure as the trigger-and-logic part of 23 ns. [35] gives 27 %, not 20 %, in the version read. [22] supports the timing mechanism; [31] (abstract) and [33] support in part. [36] (abstract) gives a different power. [37] could not be checked for its number. [35] carries a correction notice [C-014] whose content was not read.

## 7. Methods

The delay scan is a clear test of the one-photon filter, with an all-click control for heralding and an open data deposit. The latency calibration is reproducible but its uncertainty is unexplained. Gaps: the TDC reference is not independent of the front end; the heralding analysis uses a questionable unfolding and a faulty error propagation; herald rates, integration times and pump repetition rate are missing; the power split is not traceable.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. A table per pump power of herald rates, raw and corrected g(2) with Poisson errors from all terms, and integration times (I-1, C-03).
2. Confusion probabilities P(m|n) for n = 1 to 3 from the circuit, against a reference that bypasses its amplifier and trigger (I-2, D-04, D-01).
3. A comparison with other work at matched mean photon number and heralding efficiency, with [35] checked against its published text and correction (I-2).
4. An uncertainty budget for latency and efficiency, and a reconciled power table.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: circuit isolates single-photon events | established |
| B-09: latency (13.9 ± 0.3) ns | established |
| B-12: enables low-latency feedforward | established |
| D-02: heralds single photons from an SPDC source | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single-photon isolation | 2 | Supported | — | High |
| A-02 | low-pass in photon number | 1 | Supported | — | High |
| A-03 | latch blocks spurious output | 1 | Supported | — | Medium |
| A-04 | inductive shunt | 1 | Supported | — | Medium |
| A-05 | inductance widens separation | 1 | Supported | — | Medium |
| A-06 | detector efficiency | 1 | Partially Supported | Minor | Medium |
| B-01 | rejection with delay | 1 | Supported | — | High |
| B-02 | peak structure preserved | 2 | Partially Supported | Minor | High |
| B-03 | one and two separated | 2 | Supported | — | High |
| B-04 | NAND gray zone | 2 | Unsupported | Minor | Medium |
| B-05 | in-cryostat delay tuning | 1 | Supported | — | High |
| B-06 | same derivative shape | 1 | Partially Supported | Minor | Medium |
| B-07 | power budget | 1 | Partially Supported | Minor | Medium |
| B-08 | within cooling power | 1 | Supported | — | High |
| B-09 | latency value | 2 | Supported | — | Medium |
| B-10 | latency comparison | 1 | Supported | — | Medium |
| B-11 | rate-dependent timing shift | 1 | Unsupported | Minor | Medium |
| B-12 | enables feedforward | 1 | Supported | — | Medium |
| C-01 | all-click mode | 1 | Supported | — | High |
| C-02 | multi-photon ratio | 2 | Supported | — | High |
| C-03 | heralding probability unchanged | 2 | Supported | — | Medium |
| C-04 | g(2) reduction | 2 | Partially Supported | Major | High |
| C-05 | loss limits improvement | 1 | Supported | — | Medium |
| C-06 | literature comparison | 2 | Contradicted | Major | Medium |
| C-07 | state-of-the-art selection | 2 | Unsupported | Major | Medium |
| C-08 | ideal herald POVM | 1 | Supported | — | High |
| C-09 | POVM correction | 1 | Partially Supported | Minor | Medium |
| C-10 | source model | 1 | Supported | — | Medium |
| C-11 | dark counts harmless | 1 | Supported | — | Medium |
| C-12 | caption mean photon number | 1 | Contradicted | Cosmetic | Medium |
| D-01 | agreement with TDC | 2 | Partially Supported | Minor | High |
| D-02 | heralding demonstration | 2 | Supported | — | High |
| D-03 | what is discriminated | 1 | Contradicted | Minor | Medium |
| D-04 | straightforward extension | 2 | Partially Supported | Minor | Medium |
| D-05 | integrated readout power | 1 | Partially Supported | Cosmetic | Medium |
| D-06 | nTron energy | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lamberty (doi:10.5281/zenodo.24471773) | full_text | confirmed |
| C-002 | Thiele et al. (doi:10.1364/optica.551287) | full_text | confirmed |
| C-003 | Sempere-Llagostera et al. (doi:10.1364/oe.450172) | full_text | confirmed |
| C-004 | Davis et al. (doi:10.1103/physrevapplied.18.064007) | full_text | confirmed |
| C-005 | Stasi et al. (doi:10.1088/2058-9565/ace54b) | full_text | confirmed |
| C-006 | McCaughan and Berggren (doi:10.1021/nl502629x) | full_text | confirmed |
| C-007 | Carboni et al. (doi:10.1109/esserc66193.2025.11213981) | abstract | confirmed |
| C-008 | Kong et al. (doi:10.1117/1.ap.6.1.016004) | abstract | confirmed |
| C-009 | Schapeler et al. (arXiv:2604.27761) | full_text | confirmed |
| C-010 | Nicolich et al. (arXiv:1811.01067) | full_text | confirmed |
| C-012 | de Cea et al. (doi:10.1038/s41598-020-65971-5) | full_text | confirmed |
| C-013 | Hummel et al. (doi:10.1364/oe.472058) | full_text | confirmed |
| C-014 | Correction to Davis et al. (doi:10.1103/physrevapplied.18.064007, 2022-12-22) | metadata | unverified |

## Appendix C: Limits of this review

- Raw time-tag streams were not replayed; the analysis starts from the deposited distributions.
- Integration time is not stated; the resampling errors use about 300 s, inferred from the released rates.
- [28], [35] and others were read as preprints; the published full text of [35] and its correction were not opened.
- [31] and [36] were read as abstracts; the 10^-17 J/bit figure of [37] was not found; [38] and [39] were not opened.
- No measurement was repeated; images and data were read, not the hardware.
