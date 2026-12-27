# Group C: Scaling

### C-01: What the collapse tests

**Claim (verbatim).** "Excellent scaling collapse is observed in the critical window (p − pc )h −1/(t+s) ∈ [−1, 1] as predicted [78], with t = s = 1.3." (p. 3; Fig. 3)

**Internal evidence.** Every curve passes through (0,1) by the definition of pc. All share h ≈ 4.7e-4 (only "slightly" rate dependent, p. 2), so h^(-t/(t+s)) and h^(-1/(t+s)) are common factors that rescale both axes identically: any exponents give the same overlap. The window |x| ≤ 1 is |p - pc| ≤ h^(1/2.6) = 0.052, where each curve is nearly a straight line in log sigma. Outside it the inset curves separate.

**Literature.** The 2D value t ≈ 1.31 agrees with 1.3 [C-002]; it is put in, not measured. The GEM fit used t = 2.25.

**Alternatives.** Any family with similar local slope at the pinned point overlaps, including the non-percolative sigma = h^(1-p) shifted by pc.

**Standard practice.** Vary h over decades and fit exponents (P-10).

**Strongest reading.** After shifting by pc, the curves have nearly equal logarithmic slopes within about ±0.05 in p.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3, p. 2 (h), p. 3 (pc definition)
- **Would settle it:** Collapse data with h varied over at least two decades (strain, doping or separate films), with pc fitted independently of sqrt(h).
- **Summary:** The curves overlap in the window, but with one h and pc pinned by sigma = sqrt(h) the overlap cannot test t or s.

### C-02: Collapse as evidence of criticality

**Claim (verbatim).** "The Efros-Shklovskii-Straley scaling collapse of the data indicates a critical percolative transition, despite the hysteresis." (Abstract)

**Internal evidence.** Fig. 3 only (C-01).

**Literature.** Critical-cluster analysis of VO2 images has been read as random-field Ising criticality, not uncorrelated percolation [C-004].

**Alternatives.** Smooth non-critical interpolation; see C-01.

**Standard practice.** Exponents measured from data, h varied (P-10).

**Strongest reading.** The data are compatible with a continuous crossover described by 2D scaling.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 3
- **Would settle it:** As C-01.
- **Summary:** The collapse as built does not discriminate critical percolation from other smooth crossovers.

### C-03: Ruling out first-order percolation

**Claim (verbatim).** "The observed scaling collapse seems to rule out first-order percolation; the hysteresis-like curves [e.g., Fig. 2] probably only indicate different pathways for the forward and the backward transitions." (p. 5, Conclusions)

**Internal evidence.** The measured sigma(p) curves are smooth for one large sample (Fig. 2a). That disfavours a macroscopic jump, but the text rests the exclusion on the collapse.

**Literature.** Burgy et al. propose correlated percolation that can be abrupt [C-007].

**Alternatives.** Spatial averaging of locally abrupt switching over a 10 mm sample gives smooth curves; resistance jumps are seen in nanoscale VO2 junctions [C-005].

**Standard practice.** Test in small devices or by imaging.

**Strongest reading.** Established narrower statement: no macroscopic conductivity jump is seen in this film (Fig. 2a). The paper itself hedges ("seems", p. 5) and lists first-order percolation among open possibilities (p. 4).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 3
- **Would settle it:** Transport on micron-scale devices or imaging of the spanning cluster.
- **Summary:** The collapse cannot exclude a discontinuity; the smooth sigma(p) supports only the absence of a macroscopic jump.

### C-04: Scaling at threshold

**Check.** u = t/(t+s) = 1/2 for s = t, consistent with the exact result at equal fractions [C-001] and t ≈ 1.31 [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** With s = t in 2D, u = 1/2, matching the exact self-dual value sqrt(sigma_M sigma_I).

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
