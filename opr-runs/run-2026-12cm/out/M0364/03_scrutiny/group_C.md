# Group C: Criterion evaluated on measured data

### C-01: SMU data give Φ → 0

**Claim (verbatim).** "coarse source-measure unit characterization saturates at the uninformative limit (Φ → 0.0 %)" (Sec. V)

**Internal evidence.** Windows of 4600 Ω and 5457 Ω against µ = 1 Ω make the box in defect space cover essentially all the prior mass, so P(A) → 1. The arithmetic (100 RH × 3564 µΩ/Ω = 4600 Ω; 51 RH × 8290 µΩ/Ω = 5457 Ω) is right.

**Literature.** None needed.

**Alternatives.** None apply.

**Standard practice.** P-2 met.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, Eq. 5
- **Summary:** kΩ windows cannot constrain 1 Ω faults.

### C-02: Series-only P(A) = 0.5408

**Claim (verbatim).** "the exact integration of Eq. 5 yields P(A)sub = 0.5408, (Φsub = 45.92 %)" (Sec. IV.B)

**Internal evidence.** With ε78 = 1.27 Ω the closed form 1 − (1 + ε78/2µ)e^(−ε78/µ) gives 0.5408; with unrounded windows Monte Carlo gives 0.539. The three-measurement set uses the second arm-plus-shunt path, for which no data are shown ("applying ε40 = 15.75 Ω twice"). Because ε40 ≫ µ, dropping it changes nothing (0.539).

**Literature.** None.

**Alternatives.** None apply.

**Standard practice.** P-2.

**Strongest reading.** The number holds; it rests on the 78-element window alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a-b, SM p. 31, p. 41
- **Would settle it:** Data for the second 40-element path.
- **Summary:** Value reproduced, but one of the three inputs was not shown to be measured.

### C-03: Measured Y-Δ result Φ = 0.927

**Claim (verbatim).** "The exact integration is shown in the Supplemental Material and yields ΦY-Δ = 0.927." (Sec. IV.B)

**Internal evidence.** Monte Carlo of the prior over |S′δ| ≤ ε gives P = 0.073 (two-sided) and 0.055 (nonnegative), matching 0.0730 and 0.0551, so Φ = 0.927 is correct. The Supplement states the result of the integration without showing its steps for S′.

**Literature.** None needed for the value. µ is judged under A-05 and A-06.

**Alternatives.** None apply.

**Standard practice.** P-2 met.

**Strongest reading.** For a two-sided Laplace prior of scale 1 Ω, 92.7 % of prior mass lies outside the windows. What Φ means is judged under A-02, the dependence on µ under A-06, and the ignored offsets under B-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4, SM p. 31
- **Summary:** The integral reproduces; its meaning as a confidence is judged under A-02.

### C-04: Determinant scaling to P = 7.11e-4

**Claim (verbatim).** "scaling the exact integral by the determinant ratio ... suppresses 𝑃(𝐴)Y-Δ by nearly three orders of magnitude to 7.11 × 10−4 (ΦY-Δ = 99.929 %)" (SM p. 31)

**Internal evidence.** 0.5408 × 2/1521 = 7.11e-4, but the two measurement sets have different windows and integration regions, so P(A) does not scale by the determinant ratio. The same paragraph gives 0.0730 from direct integration, a hundred times larger, which I reproduce. The determinant-scaled value also keeps the series-only integral over ε40 and ignores εΔ.

**Literature.** None.

**Alternatives.** None apply.

**Standard practice.** P-2 not met.

**Strongest reading.** Only the direct integration value holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM p. 31
- **Would settle it:** Removing the scaled value and keeping the direct integral.
- **Summary:** The shortcut is invalid and disagrees with the paper's own integral by a factor of 100.

### C-05: Ideal-floor projection passes 5σ

**Claim (verbatim).** "at ideal bridge noise floors ... Eq. 4 predicts P(A)Y-Δ = 7.05 × 10−8 (ΦY-Δ = 0.99999993, surpassing the proposed metrological 5σ threshold)." (Sec. IV.B)

**Internal evidence.** 2.064 × 0.1007 × 5.16e-4 / 1521 = 7.05e-8. As a conditional calculation it is right. Its conditions: windows 30,000 times (40-element), 13 times (78) and 100 times (Y-Δ) below those measured, and µ = 1 Ω. The series-only set at the same floors gives 1.34e-8, lower.

**Literature.** Floors: see B-02.

**Alternatives.** None apply.

**Standard practice.** P-10.

**Strongest reading.** As written, as a conditional projection.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 4, SM p. 31
- **Summary:** Correct arithmetic for the assumed floors; the floors and µ are judged elsewhere.

### C-06: Y-Δ amplifies shunt sensitivity

**Check.** ∂RΔ/∂R3 = −(39)² = −1521 and ∂RΔ/∂R1 = 40. The shunt fault is 74 µΩ/Ω of 20.6 MΩ against 10.7 µΩ/Ω scatter, so the amplification is real and useful for the shunt.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Circuit sensitivity verified.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-05
- Registry changes made in this phase: none
