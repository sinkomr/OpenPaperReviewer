# Phase 3: Group D, Origin of the response

### D-01: Interlayer term is a small correction

**Claim (verbatim).** "the Pt-W-rich interlayer provides only a small positive correction, insufficient to explain the large negative effective spin Hall angle by itself" (Abstract)

**Internal evidence.** Calculation (reviewer): σ ratio 5-8 times θ 0.005-0.015 gives 0.025-0.12, or 0.25-6 % of |θ| = 2-10; '~1 %' is within it. The inputs 0.005-0.015 and 5-8×10⁵ S/m have no derivation or source. The interlayer holds roughly a quarter Co at the W peak (Fig. 8), so it is not a binary Pt-W alloy. Fig. 2c labels β-W, whose angle is negative, in the RT trace, and the text does not discuss it. Eq. (3) follows Kagami et al. Eq. (5) [C-003].

**Literature.** Uchida et al. [C-008] find the Pt-W spin Peltier signal keeps the Pt sign up to about 80 at.% W, which supports the sign for an alloy. It does not give the absolute angle of an 8 Å film.

**Alternatives.** A β-W-like or W-Co region could contribute with negative sign.

**Standard practice.** Sensitivity of the estimate to its inputs is not shown (P-2).

**Strongest reading.** If the interlayer behaves as a Pt-W alloy, it does not produce the negative sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.6; C-008; C-003
- **Would settle it:** State the source of θ = 0.005-0.015 and σ, and evaluate Eq. (3) including Co content and a β-W fraction, or measure a YPtBi-free stack.
- **Summary:** A positive Pt-W alloy cannot give a negative angle, but its size is an unsourced input and Co and possible β-W are left out.

### D-02: Sign of the Pt-W alloy

**Check.** Uchida et al. [C-008] support the sign for 35-65 at.% W. Ref. 22 [C-009] studies AuxPt1-x, not Pt-W; this is a citation-form point listed in the synthesis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008
- **Summary:** Ref. 21 shows this; Ref. 22 concerns Au-Pt and adds nothing on Pt-W.

### D-03: Response tracks W at the upper surface

**Claim (verbatim).** "the effective SOT response tracks the integrated W concentration at that YPtBi surface" (Abstract)

**Internal evidence.** Fig. 10 read values: (-9.8, 17), (-8.6, 17), (-6.0, 14), (-5.7, 15), (-5.2, 15), (-3.3, 14). Calculation (reviewer): r ≈ -0.90 for all six, but -0.38 for the four without the two strongest; the whole W range is 3 percentage points, with integer values and no uncertainty or integration limits. Fig. 8 has seven samples; the 450 °C sample marked '-0' is not in Fig. 10 (Fig. 9 has seven points), and neither the label's meaning nor the omission is explained. Read from Fig. 8, its W level at 11.5-12.5 nm, on the YPtBi side, is as high as or higher than that of the -3.3 sample plotted at 14 %; if its angle is near zero, including it would weaken the trend (the integration limits are unknown, so this cannot be computed). The SHA labels of Figs. 6 and 8 mostly differ from Fig. 5d (for example 300 °C -5.2 against -3.9 and -4.1; 400 °C -8.6 against -3.2 and -7.0). The two points that carry the trend include the RT sample with anomalously broad profiles (C-05), whose integral would be raised by broadening alone.

**Literature.** None applicable.

**Alternatives.** Roughness or projection varying between samples; deposition temperature as a common cause; selection of samples.

**Standard practice.** P-2, P-7.

**Strongest reading.** Among the six plotted samples, the two with the largest reported angle also have the largest W integral. The authors can reply that all six give a clear slope (r ≈ -0.90) and that the text admits scatter and no definitive proof (Sec. 3.6); the Conclusion nevertheless states the tracking as a finding, and it rests on angles that are not established (B-02), an unexplained sample set and no uncertainties.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 10; paper: Fig. 8; paper: Fig. 5d
- **Would settle it:** All samples in one table with W integral (with stated limits and uncertainty) and torque values with uncertainty, including the sample marked SHA -0; then new samples that vary W at fixed temperature.
- **Summary:** Six points spanning 14-17 % W, driven by two, with no uncertainty, one sample left out and no link to Fig. 5.

### D-04: Monotonic trend

**Claim (verbatim).** "the trend is monotonic: samples with higher integrated interfacial W concentration tend to exhibit a more negative effective response" (Sec. 3.6, p. 18)

**Internal evidence.** Fig. 10 in order of |SHA|: 14, 15, 15, 14, 17, 17 %. The sequence is not monotonic, although an overall negative slope exists. Whether the trend supports the mechanism is judged in D-03.

**Literature.** None.

**Alternatives.** 'Monotonic' may be meant loosely: the same sentence says the data show some scatter and that samples 'tend to' follow. The point is one of wording, hence Minor.

**Standard practice.** P-6.

**Strongest reading.** A negative overall slope.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 10
- **Would settle it:** Report a correlation coefficient instead of monotonicity.
- **Summary:** The -6.0 point has less W than the -5.7 and -5.2 points.

### D-05: W incorporation is the dominant control variable

**Claim (verbatim).** "The dominant control variable is therefore inferred to be the incorporation of W into the upper YPtBi interface" (Abstract)

**Internal evidence.** The argument is: Pt-W cannot explain the angle (D-01), so the cause lies elsewhere, and W at the surface correlates (D-03). Elimination does not select W over other variables. By the paper's own plots the W-layer density follows the response at least as tightly as the W integral does (Fig. 7b), and that density rises with the Pt fraction (Fig. 9). Deposition temperature, roughness, Ms, Hk and current shunting all change between samples.

**Literature.** None applicable.

**Alternatives.** Measurement artefacts (B-02); roughness; Pt depletion; Co in the spacer; interfacial spin transparency.

**Standard practice.** No controlled variation (P-3).

**Strongest reading.** W at the interface is one candidate variable.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-02, D-03
- **Basis:** paper: Fig. 10; paper: Fig. 7b; paper: Sec. 3.6
- **Would settle it:** A W-thickness or W-free (and W-doped YPtBi) series at fixed deposition temperature, with torques separated as in B-02.
- **Summary:** It rests on elimination and on a weak correlation; no experiment varies W independently.

### D-06: Electronic-structure mechanism

**Claim (verbatim).** "which plausibly modifies the local electronic structure of YPtBi and amplifies the stack-level response" (Abstract)

**Internal evidence.** Sec. IV: 'remains to be tested directly'. No electronic-structure data or calculation is given, and amplification has no baseline without W.

**Literature.** Liu et al. [C-005] observed surface states on crystalline YPtBi, not disordered or W-doped films.

**Alternatives.** Any of those in D-05.

**Standard practice.** Not applicable to a stated hypothesis.

**Strongest reading.** A conjecture for future test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Sec. IV
- **Would settle it:** Band-structure calculation for disordered W-doped YPtBi and a spectroscopic measurement of the interface.
- **Summary:** A hypothesis the paper itself calls untested.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
