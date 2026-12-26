# Phase 3: Group C, Readout scheme under bipolar cycling

### C-01: Unipolar readout closes early

**Check.** From the plot coordinates, the unipolar-read window falls below half of its starting value at about 2x10^2 cycles (Fig. 5a) and 6x10^2 cycles (Fig. S3a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a; paper: Fig. S3a
- **Summary:** Two BW-UR runs reach half the window by about 10^3 cycles.

### C-02: Bipolar readout inflates endurance

**Claim (verbatim).** "bipolar readout protocols that probe both low- and high-threshold-voltage states after each cycling interval can substantially inflate the apparent endurance when the parameters are not carefully optimized, yielding values exceeding 108 cycles." (Abstract, p.1; Figs. 5, S3)

**Internal evidence.** The large readout dependence is shown: half-window at about 1-3x10^8 (bipolar) against 2x10^2 cycles (unipolar) in Fig. 5a, and 2x10^6 against 6x10^2 in Fig. S3a. Values above 10^8 are reached. The two schemes are separate runs, the unipolar runs stop near 10^5, and no run switches from one read scheme to the other on one device. Under bipolar read HVT also falls (1.5 to 0.8 V in Fig. 5a).

**Literature.** Ref. [18] (abstract, C-001) reports that FeFET switching weakens with pulse number under bipolar stress and is restored during slower window evaluation. That supports the mechanism, in a capacitive readout.

**Alternatives.** (1) Both numbers are real and describe different use conditions. (2) The unipolar read, without a full opposite pulse, itself records a trapped-charge state that recovers, so neither is 'the' endurance. (3) Device differences. None is excluded by a same-device test.

**Standard practice.** A same-device demonstration that a bipolar read restores a window closed under unipolar read, and a count of switched charge during cycling (P-14).

**Strongest reading.** For these pulse conditions, endurance extracted with bipolar readout is orders of magnitude longer than with unipolar readout.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; paper: Fig. S3a; C-001
- **Would settle it:** Interleave unipolar and bipolar reads on one device, with switched-charge measurement during the cycling block.
- **Summary:** Bipolar read gives far longer endurance than unipolar read; that the longer value is inflated is inferred, not measured.

### C-03: Cause: incomplete relaxation

**Claim (verbatim).** "This disparity arises from unoptimized measurement conditions that do not allow trapped charge to fully relax between cycling pulses." (Sec. 2.2, p.9)

**Internal evidence.** Fig. 8 shows a delay dependence under bipolar read, which fits. No detrapping time constant is measured, and no unipolar/bipolar pair is shown at a longer delay where the disparity should vanish.

**Literature.** Ref. [18] (C-001) reports an erase-after-program delay with the same phenomenology.

**Alternatives.** Insufficient amplitude or edge time (which the paper also raises), hole or electron trapping that does not depend on delay, or delay-dependent trap generation.

**Standard practice.** Sweep tD with both read schemes and show convergence (P-5, P-17).

**Strongest reading.** Incomplete relaxation is a likely contributor to the disparity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; paper: Fig. 8; C-001
- **Would settle it:** BW-UR and BW-BR against tD, out to a delay where they agree.
- **Summary:** Plausible and supported by delay dependence and prior work; no detrapping time or switched charge is measured.

### C-04: Schemes agree when optimized

**Claim (verbatim).** "While both approaches capture endurance under optimized parameters, unoptimized conditions introduce a dependence on the chosen readout scheme." (Sec. 1, p.3-4)

**Internal evidence.** Every unipolar/bipolar pair under bipolar cycling (Figs. 5, S3) disagrees. Fig. S4 compares two bipolar read orders only. No condition is shown, or specified numerically, at which the two schemes give the same endurance.

**Alternatives.** The schemes may differ at every accessible condition, since only one includes a restoring pulse.

**Standard practice.** A positive control where the artifact is absent (P-5).

**Strongest reading.** Only the second half, that the result depends on read scheme under the conditions tried, is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, S3, S4
- **Would settle it:** One BW-UR/BW-BR pair that agrees, with its conditions.
- **Summary:** No figure shows unipolar and bipolar readout agreeing at any condition.

### C-05: Read pulses restore full switching

**Claim (verbatim).** "The residual charge screens the gate field, such that the subsequent pulses (red) induce only partial polarization reversal. The bipolar readout pulses, however, still fully switch it." (Sec. 2.2, p.11, Fig. 6a)

**Internal evidence.** Fig. 6c draws HVT flat and then rising under bipolar read. In the 50 ns, 1 us data (Figs. 8, 10) HVT does stay high. In Fig. 5a HVT falls from 1.5 to 0.8 V, in Fig. S3a from a peak of 1.65 to 0.97 V, and in Fig. 9a (-3.5 V) from 1.13 to 0.5 V, all under bipolar read. No switched charge is measured.

**Defence.** Sec. S6 (p.31) itself says the periodic bipolar readout is "partially restoring switching". With "partially" for "fully", the read-scheme contrast (C-02) and the proposed inflation mechanism stand, so this is a correction to Sec. 2.2 and Fig. 6, not a narrowing of a conclusion.

**Alternatives.** Positive (hole) trapping in the erased state could lower HVT with full switching; the paper's own Fig. 1 assigns HVT decrease partly to partial switching.

**Standard practice.** Measure the polarization switched by the read pulse (P-14).

**Strongest reading.** The read sequence restores more of the window than a unipolar read; full restoration is not shown and does not hold for all data sets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a, 9a, S3a, 6c
- **Would settle it:** Switched-current measurement on the readout pulses at several cycle counts.
- **Summary:** In several bipolar-read runs HVT falls steadily, which the schematic does not contain.

### C-06: Unipolar closure is not degradation

**Claim (verbatim).** "this memory-window closure does not itself indicate irreversible structural degradation, rather, it reveals that the cycling pulses no longer fully switch the ferroelectric." (Sec. 2.2, p.11)

**Internal evidence.** Support is the small SS change in the unipolar curves (Fig. 5d,e) compared with bipolar curves (b,c). The unipolar data end near 4x10^5 cycles while the strong bipolar SS change appears after 10^8, so the comparison is not at matched cycles. Sec. S3 calls SS a qualitative indicator. No recovery measurement is shown.

**Literature.** Ref. [18] (C-001) reports restoration of switching after delays, which makes recoverability plausible.

**Alternatives.** Hole trapping or imprint that lowers HVT without SS change and does not recover.

**Standard practice.** Recover the closed device and re-measure (P-14).

**Strongest reading.** At the cycle counts reached, unipolar closure comes with little SS change and is probably partly recoverable.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a-e; paper: Sec. S3
- **Would settle it:** Bipolar read, or a long rest, on the same device after unipolar closure.
- **Summary:** Little SS change under unipolar read, but no recovery test and unequal cycle ranges.

### C-07: Matched cycling range for SS

**Claim (verbatim).** "d,e) Corresponding ID-VGS transfer characteristics measured using unipolar readout, showing only minor changes in SS over the same cycling range." (Fig. 5 caption, p.10)

**Internal evidence.** In Fig. 5a the last unipolar points are at about 4x10^5 cycles (orange) and 3x10^5 (magenta); bipolar points continue to about 10^9. The shared colour bar extends further than the unipolar data.

**Alternatives.** The caption may mean the same colour scale; that does not make the ranges equal.

**Strongest reading.** SS changes little in the unipolar data over its own, shorter range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** SS of both schemes compared at or below 4x10^5 cycles.
- **Summary:** Unipolar data stop near 4x10^5 cycles; bipolar data run to 10^9.

### C-08: Read order has no significant effect

**Claim (verbatim).** "Under the investigated conditions, no significant difference was observed between the two sequences" (Sec. 2.2, p.12, Fig. S4)

**Internal evidence.** In Fig. S4 the first HVT points are 1.26 V (PN) and 0.80 V (NP), and near 3x10^4 cycles LVT is about 1.0 V against 1.65 V. Both close between 10^4 and 5x10^4 cycles. The two orders were run in turn on one device, order not stated.

**Standard practice.** Fresh devices, replicated (P-7, P-12).

**Strongest reading.** Read order changes the extracted endurance by well under an order of magnitude in this one pair.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Would settle it:** Replicated PN/NP pairs on fresh devices.
- **Summary:** Endurance is similar, but the VT values differ by up to about 0.5 V.

### C-09: Both orders inflate when non-optimized

**Claim (verbatim).** "Measurements performed under nonoptimized conditions similarly show prolonged apparent endurance for both PN and NP readout." (Sec. S5, p.30)

**Internal evidence.** Fig. S4 shows one condition. No non-optimized PN/NP data appear anywhere in the paper.

**Standard practice.** Show the data.

**Strongest reading.** Not assessable beyond the assertion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. S5
- **Would settle it:** The PN/NP traces at a non-optimized condition.
- **Summary:** No data for this statement are shown.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-06
- Registry changes made in this phase: none
