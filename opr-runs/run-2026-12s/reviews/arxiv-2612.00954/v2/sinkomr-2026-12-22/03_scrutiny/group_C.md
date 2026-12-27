# Phase 3: Group C, Phase relative to SdH

### C-01: Quarter-period shift

**Claim (verbatim).** "In the low-field range, the nonlinear oscillations exhibit an approximately π/2 phase shift relative to the linear Shubnikov-de Haas oscillations." (Abstract; III C)

**Internal evidence.** Digitized R_xxx zeros at +B lie at 1.59, 1.80 and 2.11 T, against ν = 4 (1.59 T), the ρxx maximum (1.83 T) and ν = 3 (2.12 T). The transverse zeros are near 1.64, 1.83 and 2.12 T.

**Literature.** A derivative-of-resistivity signal gives this shift in gated samples [C-001].

**Alternatives.** The shift is expected for any response proportional to dρ/dn or dρ/dE.

**Standard practice.** A phase fit against 1/B would quantify it (optional). (P-7, P-13)

**Strongest reading.** As written, for about 1.5-2.2 T in particular.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b,c
- **Summary:** R_xxx crosses zero at SdH maxima and minima below about 3 T.

### C-02: Suppression at SdH extrema

**Claim (verbatim).** "Correspondingly, both Rxxx and Ryxx are suppressed in the measured traces, marked by the purple vertical dashed line in Figs. 1(b–d)." (III C)

**Internal evidence.** At 1.58 T R_xxx ≈ -0.2e8 (local amplitude about 1e8); R_yxx crosses zero near 1.64 T and is still a large fraction of its peak (about 1.2e8) at 1.58 T. At 1.83 and 2.10 T both traces cross zero closely.

**Literature.** Not needed.

**Alternatives.** Field offset between channels.

**Standard practice.** Not applicable. (P-13)

**Strongest reading.** Both traces cross zero near all three lines, the transverse one with a small offset at 1.58 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,d
- **Would settle it:** Numerical traces.
- **Summary:** At the purple line R_xxx is near zero but R_yxx is at about half or more of its local amplitude.

### C-03: Phase shift as proof of spin texture

**Claim (verbatim).** "Therefore, observing the π/2 phase shift confirms the presence of a symmetry-breaking spin texture." (III C)

**Internal evidence.** The paper itself says the signal is proportional to an energy derivative of the transport weight. The derivative of an oscillation cos(x) is shifted by π/2 whatever the origin of the derivative.

**Literature.** Gate-capacitive self-gating gives V2ω ∝ (dρ/dn)·C·I² with no spin physics [C-001]. Ref. [44] predicts nonlinear SdH phases for a model with an in-plane field [C-003].

**Alternatives.** Self-gating (not excluded); heating modulation of SdH amplitude (different temperature derivative).

**Standard practice.** A measurement separating spin-texture from density-derivative origin (P-15). (P-6, P-8, P-15)

**Strongest reading.** The second-order signal behaves like a derivative of the linear one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: III C; C-001
- **Would settle it:** Compare R2ω with numerical dρxx/dn and dρxy/dn from gate sweeps, and repeat with balanced drive.
- **Summary:** A quarter-period shift follows from any derivative-type response and needs no spin texture.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
