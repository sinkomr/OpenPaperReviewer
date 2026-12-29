# Group B: Circuit implementation and characterization

All numbers marked "recomputed" come from an independent nodal model of the board built from SM S1 (nominal R, C, L; 4.94 kHz; grounded boundary replicas), compared with values read from the embedded figure images by inverting their colour maps.

### B-01: γ = 1 realization

**Check.** Recomputed model |Z| differs from the paper's calculated matrix (Fig. S2(b)) by 1.9 Ω rms, so the circuit described in S1 is the one calculated. 1/(2πRC) = 4.92 kHz and R/(2πL) = 4.98 kHz bracket the 4.94 kHz drive. SM S1 adds that γ = 1 is an exceptional point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Component values and drive frequency give γ = 1 within tolerance.

### B-02: phase-locked injection selects a sector

**Check.** The sector vectors are (1, ±i), so two sources in quadrature excite one sector; Fig. 4(a,b) shows no measurable leakage (≤ 0.04 of the source amplitude in cells the sector should not reach).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Quadrature drive excites one sector, with no visible leakage.

### B-03: impedance agrees with theory

**Claim (verbatim).** "The measured impedance matrix, shown in Fig. 3(b), agrees well with theoretical calculation" (Sec. III, p. 5)

**Internal evidence.** Shown side by side in Fig. S2 with no difference plot or number. Recomputed from the two images: measured minus calculated has mean 1.7 Ω, standard deviation 15 Ω, largest 50 Ω (relative rms 2.1%), against a spread of 72 Ω among the calculated off-diagonal values. Fig. 3(b) matches Fig. S2(a).

**Literature.** Circuit losses and component spread are the known sources of departure [C-001].

**Alternatives.** The model with nominal ±1%, ±1%, ±5% tolerances moves |Z| by only about 3 Ω rms, so the 15 Ω residual comes from something else, such as inductor series resistance or measurement error (hypothesis; neither is reported). It does not affect agreement at the 2% level.

**Standard practice.** A residual matrix and a stated metric (P-12); the inductor series resistance (P-11). Both optional for the claim.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Summary:** Agreement is about 2% rms on reading the figures; the paper gives no number.

### B-04: eigenmodes show abundant corner states "as expected"

**Claim (verbatim).** "the eigenstates of the circuit Laplacian constructed from the measured impedance matrix, shown in Fig. 3(c), clearly highlight the abundance of corner localized states, as expected." (Sec. III, p. 5)

**Internal evidence.** Fig. 3(c) shows 32 modes, built from the symmetrized impedances "and the nominal boundary shunt admittances" (caption). No reconstruction procedure or uncertainty is given.

**Literature.** none cited.

**Alternatives.** Recomputed for the ideal design at γ = 1: each sector's matrix is (4/R)·1 minus a nilpotent part with Jordan chains of length 7, 5, 3 and 1, so the 32-node matrix has one eigenvalue and only 8 independent eigenvectors. Nominal components at 4.94 kHz sit slightly off this point and give 32 modes, 15 of them peaking in the two named corners. Individual shapes are very sensitive: in 500 boards drawn within the stated tolerances the median best overlap between boards is 0.73. The count is not: median 19, 95% range 14–30, against 4 for random positions.

**Standard practice.** A sensitivity analysis near an exceptional point and a description of the reconstruction would be useful (P-5, P-13).

**Strongest reading.** As written: the claim is about the abundance of corner-weighted modes, not about any one mode.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c); SM S1 (exceptional point)
- **Summary:** Corner-weighted modes are abundant and robust to tolerances; individual mode shapes are very sensitive near the exceptional point.

### B-05: 19 of 32 modes peak in two corner cells

**Check.** Recounted from Fig. 3(c): 19 of 32, with 10 modes whose two highest cells are within 0.02 of the colour scale. The number describes this reconstruction; its dependence on the board is treated in B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)
- **Summary:** Recounted as 19, with many near-ties.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
