# Group C: Driven response

Model values below are recomputed for ideal voltage sources at the driven cell, nominal components, and compared with amplitudes read from the Fig. 4 panel images (uncertainty about ±0.02; both normalized to the driven node).

| Panel | Drive, cell (column, row from top) | rms (model − data) | largest | top-left corner cell | bottom-right corner cell |
|---|---|---|---|---|---|
| a | (+,+), (2,2) | 0.015 | 0.037 | 0.46–0.50 | ≤0.01 |
| a | (−,−), (2,2) | 0.019 | 0.040 | ≤0.02 | 0.35–0.36 |
| b | (+,+), (3,3) | 0.026 | 0.052 | 0.33–0.36 | ≤0.03 |
| b | (−,−), (3,3) | 0.009 | 0.022 | ≤0.01 | 0.49 |
| c | node A, (2,2) | 0.012 | 0.025 | 0.23–0.25 | 0.19 |
| c | node A, (3,3) | 0.015 | 0.034 | 0.16–0.18 | 0.25–0.26 |

### C-01: sectors go opposite ways

**Claim (verbatim).** "In both cases, the (+, +) excitation is funneled toward the top-left corner, whereas the (−, −) excitation is directed toward the bottom-right corner." (Sec. III, p. 5)

**Internal evidence.** Fig. 4(a,b): response confined to the cells up and left of the source for (+,+), down and right for (−,−), at two source cells. The table above shows that a model with no fitted parameter reproduces every panel.

**Literature.** Opposite-direction response of the two halves of a reciprocal skin effect is known [C-006] [C-007].

**Alternatives.** A fault or asymmetry giving a preferred direction would not reverse with the drive phase at the same cell. The reversal with phase excludes it.

**Standard practice.** Two source cells and both phases are a useful built-in control (P-3). Repeats and a second board are absent (P-10); optional here given the agreement with the model.

**Strongest reading.** As written, read as direction: "toward". Where the amplitude is largest is judged in C-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,b)
- **Summary:** Measured maps match the circuit model to a few percent and reverse with drive phase.

### C-02: phase structure retained

**Check.** In responding cells the A nodes read about 0 and B nodes about +π/2 for (+,+) and −π/2 for (−,−). Phases are also coloured in cells whose amplitude is at most 0.04, where they carry no information; no phase uncertainty or skew correction is described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,b)
- **Summary:** Quadrature is visible wherever the amplitude is significant.

### C-03: single-node input splits into two branches

**Check.** Fig. 4(c) shows A and B nodes with equal amplitude up-left and down-right of the source and nothing in the other two quadrants, as the sum of the two sector responses predicts (table above).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Summary:** The superposed input splits into the two predicted quadrants.

### C-04: the skin effect routes the sectors to distinct corners

**Claim (verbatim).** "A local charge-like drive excites the commuting spin sectors, which the non-Hermitian skin effect routes to distinct corners." (Abstract) Sec. I, p. 2 says boundary accumulation is observed "through impedance spectroscopy and phase-controlled local driving".

**Internal evidence.** Fig. 4(c) shows two opposite quadrants. In every panel the largest amplitude is at the driven cell (1.00); the far corner cell reads 0.16–0.50, no more than cells between it and the source. In squared amplitude the driven cell holds 45–58% of the total.

**Literature.** none needed. At γ = 1 each (+,+) node voltage is the average of its two upstream neighbours, so V(n,m) = C(n+m,n)/2^{n+m} relative to the source, n cells left and m up. This is the same as on an infinite lattice: in the ideal design the boundary does not change the driven response.

**Alternatives.** The model does accumulate at corners under time evolution (A-05, Fig. S3), and the reconstructed modes are corner-weighted (B-04). Those support the skin effect, not accumulation in the driven maps. The corner cells do receive only their own sector (D-03), as the authors could reply; that shows direction.

**Standard practice.** Response against distance from the source, on a larger lattice (P-14).

**Strongest reading.** The driven circuit sends each sector into its own quadrant, as far as its corner, with an amplitude that falls from the driven cell.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4 amplitude panels
- **Would settle it:** A larger lattice showing whether the driven response ever builds up at the boundary.
- **Summary:** Sectors go into opposite quadrants, but the driven signal peaks at the source and does not accumulate at the corners.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04
- Registry changes made in this phase: none
