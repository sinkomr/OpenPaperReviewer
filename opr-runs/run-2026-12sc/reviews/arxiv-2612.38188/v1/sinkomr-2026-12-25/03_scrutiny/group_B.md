# Phase 3: Group B, Channel characterisation

### B-01: Multimode spectrum

**Check.** Modes at about 3.71, 3.92 and 4.13 GHz give spacings near 212 MHz. A 52.5 cm line with a phase velocity near 0.7c gives about 200 MHz before on-chip lengths are considered, so the size is as expected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-d
- **Summary:** Three avoided crossings spaced by about 212 MHz are visible.

### B-02: Tunable coupling

**Check.** Fig. 2e shows the extracted |g| following the calibration curve. The caption and SM state that the data fix only |g| and that the sign comes from the model. No uncertainty is quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; SM S1.4-S1.5
- **Summary:** Magnitudes come from chevrons; the sign is assigned by the gmon model, as the paper says.

### B-03: Single-mode approximation

**Check.** 20.8/213 = 0.098; the transfer couplings (3.9-12.1 MHz) and detunings (up to 48 MHz) stay well inside one mode spacing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.3
- **Summary:** Transfer couplings of 4-12 MHz are a few per cent of the 213 MHz spacing.

### B-04: Bus lifetime and decoherence

**Check.** The decays are well sampled; SM gives 140.2 ± 1.7 ns and 234.5 ± 9.0 ns. 2 x 140 = 280 ns, so T2* implies a bus Tphi of about 1.5 us, and relaxation does dominate the mode's own decoherence. Q = 2π x 4.129 GHz x 140 ns = 3.63e3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2i,j; SM S1.1
- **Summary:** Both fits are shown with uncertainties and a fit-window check.

### B-05: Shorter than Zhong et al.

**Check.** 140 ns against 473 ns at a higher frequency [C-004] is a factor of 3.4 in time and about 5 in Q. The cause is offered only as a possibility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** Ref [9] reports 473 ns at 5.8 GHz.

### B-06: One-pass loss similar to Ref. 7

**Claim (verbatim).** "corresponding to a one-pass energy loss of 1 − e−πn/Q ≈ 1.6%, which is similar to the value reported in Ref. [7]." (p.3)

**Internal evidence.** 1 - exp(-π x 19 / 3630) = 1.6%: correct.

**Literature.** The preprint of Ref. [7] gives 2.5 ± 1% for PCB with connectors, 4.0 ± 0.1% for each 0.4 m coaxial cable, 13 ± 2% for the circulator and 23.0 ± 0.5% between nodes [C-007]. None is 1.6%; the cable figure is 2.5 times larger. The journal version could not be opened.

**Alternatives.** The authors may mean a different quantity; the paper does not say which.

**Standard practice.** Quote the compared number (P-8).

**Strongest reading.** The one-pass loss is 1.6%, of the same order as some component losses in Ref. [7].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3; C-007
- **Would settle it:** State the Ref. [7] number and which path it refers to.
- **Summary:** The 1.6% arithmetic is right; the preprint of Ref [7] gives 2.5%, 4.0% and 13% for its parts and 23% between nodes.

### B-07: Bus relaxes tens of times faster

**Check.** The ratios of qubit T1 to bus T1 are 54 and 93.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1
- **Summary:** 7499/140 = 54 and 13091/140 = 93.

### B-08: Bus relaxation dominates transfer loss

**Claim (verbatim).** "The measurements show that relaxation of the selected bus mode, which occurs tens of times faster than qubit relaxation, dominates the transfer loss." (Introduction, p.2)

**Internal evidence.** Against qubit T1 alone the statement holds. But the Fig. 3 fit needs qubit Tphi = 183.5 ns at resonance (SM S3). Reviewer's integration of Eq. (2) with the SM S3 parameters: maximum PR = 0.72 with all losses (before the 0.03 offset), 0.83 with bus loss removed, 0.86 with dephasing removed, 0.72 with qubit T1 removed. Dephasing therefore costs 0.14 and bus relaxation 0.12. With Tphi taken instead from Qb's idle T2* (about 380 ns) the bus is the larger term (0.12 against 0.07).

**Literature.** None needed.

**Defence.** Dephasing removes no excitation: in SM S3 (Eq. S6) the dissipated population is fed only by qubit and bus relaxation, and bus relaxation is most of it (about 0.14 dissipated at the resonant maximum, reviewer's integration). Read as loss of excitation, the sentence holds, and the summary's statement that bus occupation is a central limitation (p.5-6) stands. Read as transfer shortfall, it needs the dephasing caveat.

**Alternatives.** The fitted Tphi may absorb pulse or readout error; the paper does not separate these.

**Standard practice.** A loss budget including dephasing (P-10).

**Strongest reading.** Bus relaxation is far larger than qubit relaxation and is one of two comparable main losses; qubit dephasing (or whatever the fitted rate absorbs) is the other.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2); SM S2.1; SM S3 (Tphi(0) = 183.5 ns)
- **Would settle it:** A loss budget at each operating point with independently measured qubit T1 and T2*.
- **Summary:** Bus relaxation dominates the excitation dissipated, but the paper's own fit needs qubit dephasing that costs at least as much transfer efficiency.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
