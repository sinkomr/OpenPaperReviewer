# Phase 3: Group F, Framing, citations and significance

### F-01: Typical route to single-mode squeezing

**Claim (verbatim).** "At microwave frequencies, single-mode squeezing is typically obtained by using Josephson and Traveling-Wave Parametric Amplifiers designed for three-wave mixing operation." (Abstract)

**Internal evidence.** Asserted.

**Literature.** Resonant three-wave-mixing squeezers are common [C-004]. For TWPAs, the best-known single-mode result uses dual-pump four-wave mixing [C-001]; three-wave mixing in an alternating-flux SNAIL TWPA is recent [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Cite for the word "typically".

**Strongest reading.** Resonant parametric amplifiers often squeeze by three-wave mixing; for TWPAs no single route is typical.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-004; C-005
- **Would settle it:** Restate, with citations for each device class.
- **Summary:** Common for resonant amplifiers; TWPA examples include four-wave mixing.

### F-02: Dual pump separates the pumps

**Check.** Energy conservation puts the mode at (f1 + f2)/2; [C-001] demonstrates it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Established scheme, demonstrated in Ref. [19].

### F-03: Citations for two-mode squeezing in JPAs

**Claim (verbatim).** "including Josephson Parametric Amplifiers (JPAs) [10–12]" (Sec. I)

**Internal evidence.** The sentence says two-mode squeezing has been demonstrated in JPAs and cites [10–12].

**Literature.** [10] reports single-mode vacuum squeezing [C-006]; [11] studies nonlinear effects in parametric oscillators and reports no squeezing [C-007]; [12] characterizes single-mode vacuum squeezing [C-004]. Preprint versions were read; "two-mode" does not occur in [10] or [11].

**Alternatives.** The citations may have been meant for the single-mode sentence.

**Standard practice.** Cite a two-mode demonstration (for example the paper's own [9]).

**Strongest reading.** Two-mode squeezing in JPAs is established, but not by these references.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-006; C-007
- **Would settle it:** Replace the references.
- **Summary:** The three sources do not report two-mode squeezing.

### F-04: Balanced single-pump gains as criterion

**Claim (verbatim).** "Efficient dual-pump degenerate 4WM is favored by comparable single-pump gains" (Sec. II.B)

**Internal evidence.** Eq. (F1) shows that equal internal intensities maximize |χ| ∝ √(U1·U2) at fixed total. Single-pump gain at 5.15 GHz is a different process, coupling the mode to idlers at 2.45 and 7.85 GHz, with its own phase matching; equal single-pump gain therefore does not imply equal intensity.

**Literature.** Ref. [19], read as its preprint, chooses pumps that "maximize the dual-pump gain and minimize the single-pump gain" [C-001].

**Alternatives.** Single-pump gain may serve as a rough proxy for pump amplitude when mismatch is similar for both pumps (flux 0.0).

**Standard practice.** Suppress single-pump processes (P-17).

**Defence.** Eq. (F1) does support balancing the pump intensities, and Sec. III.A calls the gain-based points approximate, with other combinations possible. The conclusion about balance is judged under D-01 and D-04; this design rule needs only the caveat that single-pump gain is a proxy.

**Strongest reading.** Comparable pump intensities favour the dual-pump coupling; large single-pump gains, even if equal, add parasitic mixing. The paper's Appendix B and Sec. IV mention unwanted channels but keep balance as the guide.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (F1), Fig. 9; C-001
- **Would settle it:** Measure squeezing against single-pump gain level at fixed balance.
- **Summary:** Balanced intensities help coupling, but the cited work suppresses single-pump gain rather than balancing it.

### F-05: Freedom of frequency choice

**Claim (verbatim).** "this architecture offers greater freedom in choosing the pump and squeezed-mode frequencies" (Sec. V)

**Internal evidence.** One pump pair and one signal frequency.

**Literature.** [17] shows gapless, retunable single-pump amplification [C-002].

**Alternatives.** Dual-pump phase matching may still restrict frequencies (A-04).

**Standard practice.** Show squeezing at further frequencies (P-8).

**Strongest reading.** No engineered gap forbids other frequencies; squeezing elsewhere is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-002
- **Would settle it:** Repeat at a second pump pair and signal frequency.
- **Summary:** Expected from the design, but only one frequency set was tried for squeezing.

### F-06: Reduced gain ripples

**Check.** The preprint of [17] states that the absence of gaps and dispersion engineering reduces gain ripples and compares devices [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Ref. [17] reports this.

### F-07: Extinction against earlier reports

**Check.** Ref. [19] reports a phase-sensitive extinction ratio of 56 dB [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Ref. [19] reports 56 dB against about 8 dB here.

### F-08: Residual three-wave mixing

**Check.** Residual 3WM has been used for squeezing in an alternating-flux SNAIL TWPA [C-005]. Ref. [26] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-005
- **Summary:** A cautious statement, consistent with later reports on similar devices.

### F-09: Platform claim

**Claim (verbatim).** "These results establish the proposed architecture as a platform for single-mode squeezing" (Abstract)

**Internal evidence.** C-01: squeezing observed at two flux biases.

**Literature.** Squeezing depth is well below the −11 dB of [C-001] (efficiency-corrected there), which the paper does not set side by side.

**Alternatives.** As under C-01.

**Standard practice.** Compare with earlier depths (P-8); optional for this wording.

**Strongest reading.** The device produces microwave single-mode squeezing; "platform" claims no performance level.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6
- **Summary:** Squeezing at two biases shows the architecture can serve as a squeezer.

## Group F summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-04
- Registry changes made in this phase: none
