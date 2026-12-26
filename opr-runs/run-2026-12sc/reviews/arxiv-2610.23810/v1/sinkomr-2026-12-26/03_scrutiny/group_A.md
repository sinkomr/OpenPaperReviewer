# Phase 3: Group A, Architecture and theory

### A-01: Port separation is demonstrated

**Claim (verbatim).** "We experimentally demonstrate a balanced architecture that ... by spatially separating the amplified signal from the output pump and generated idler" (Abstract)

**Internal evidence.** Fig. 7 shows signal gain at the sum port with leakage mostly between -10 and below -25 dB inside 1.8-3.2 GHz; Fig. 5 shows the pump 21 dB lower at the sum port; the degenerate-point spike at 2.375 GHz (Fig. 4) behaves as the model requires, which is a useful internal control.

**Literature.** The configuration is the DC-3WM, 180-degree-hybrid layout proposed with simulations in ref [16] [C-004].

**Alternatives.** Leakage suppression could come from loss in one path rather than interference; the degenerate spike and the matching bare-hybrid and with-TWPA curves below 2 GHz (Fig. 3) argue against that.

**Standard practice.** The way idler-frequency power was measured at each port is not described (P-11); this lowers confidence and does not defeat the claim.

**Strongest reading.** One two-TWPA assembly routes signal away from pump and idler by the stated amounts.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Fig. 5; C-004
- **Summary:** Signal, pump and idler are measurably routed to different ports, at roughly -14 dB image and -21 dB pump leakage.

### A-02: Doubling of image-rejected bandwidth

**Claim (verbatim).** "doubles the instantaneous image-rejected bandwidth available to a 3WM TWPA" (Abstract)

**Internal evidence.** No measurement compares usable bandwidth with and without balancing. With a 4.75 GHz pump, f and 4.75 - f are images about 2.375 GHz. A single TWPA restricted to 1.8-3.2 GHz can use at most an image-free set of (2.95 - 1.8)/2 + (3.2 - 2.95) = 0.575 + 0.25 = 0.825 GHz. The balanced band is 1.4 GHz, a ratio of 1.70. A factor of exactly 2 applies to a band symmetric about 2.375 GHz in the ideal limit.

**Alternatives.** "Rejected" depends on a threshold the paper does not set: Fig. 4 swings from below -25 dB to about -4 dB (40% power leakage), and at 2.375 GHz there is no rejection (App. 6.4).

**Literature.** Ideal separation is as proposed in ref [16] [C-004].

**Standard practice.** A bandwidth factor is stated with the rejection level that defines it (P-7).

**Strongest reading.** In the ideal architecture the factor is 2; the device shown gives about 1.7x the image-free width inside its band, with leakage typically near -14 dB.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Sec. 3.2
- **Would settle it:** State a rejection threshold and give the measured bandwidth meeting it, with and without balancing.
- **Summary:** Within 1.8-3.2 GHz the computed gain is about 1.7x, at about -14 dB typical leakage, not a measured doubling.

### A-03: Ideal phase relations

**Check.** Eqs. 6-17 were followed through: Δδi = Δδp − Δδs = π, and the second hybrid sends signal to Σ and pump and idler to Δ. Agrees with ref [16] [C-004]. The "+ c.c." in the envelope equations (4)-(5) is a notational slip that does not affect this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 6-17
- **Summary:** Follows from the idler phase relation and the 180-degree hybrid matrix.

### A-04: Balanced gain equals single-TWPA gain

**Check.** Eqs. 8, 18 and 19 give (gAs, 0) at the output, so G = |g|². The statement is correctly limited by "ideally".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 18-20
- **Summary:** Coherent recombination recovers the split power for identical arms and ideal hybrids.

### A-05: Leakage from imbalance

**Check.** |1 − (1+η)e^{iε}|² ≈ η² + ε² and |1 + (1+η)e^{iε}|² ≈ 4, so the ratio is (η² + ε²)/4. Hybrid errors are treated only through the two arm amplitudes, which is adequate for an estimate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 21-25
- **Summary:** The small-error result (eta^2 + epsilon^2)/4 follows from Eq. 24.

### A-06: Degenerate point

**Check.** 4.75/2 = 2.375 GHz. Digitised spike: +0.8 dB in Fig. 4; about -0.3 dB and +2.0 dB for the two traces of Fig. 7. "Exactly" is within about 2 dB, at one frequency point and unaveraged; the agreement in kind stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: Fig. 7
- **Summary:** A spike near 0 dB appears at 2.375 GHz as derived.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-06
- Registry changes made in this phase: none
