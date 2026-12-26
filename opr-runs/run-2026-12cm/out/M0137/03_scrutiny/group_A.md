# Phase 3: Group A: Setup, samples and imported facts

### A-01: pump-probe jitter below 10 fs

**Check.** The 10 fs figure is the FEL-to-laser jitter (p. 13). The same page adds RF phase noise of about 10 fs amplified about 3 times, up to 30 fs from the high voltage, and drifts of up to a few hundred fs. FEL-to-electron jitter is therefore about sqrt(10^2+30^2) ≈ 32 fs rms from the RF term alone, up to about 44 fs with the voltage term at its bound, plus drift. No conclusion depends on it at picosecond delays.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Materials and methods, Temporal Resolution, p. 13
- **Would settle it:** State the measured FEL-electron jitter and drift.
- **Summary:** The paper's Methods give larger FEL-electron jitter and drift than the 10 fs stated here.

### A-02: electron bunch 500±200 fs

**Check.** The duration is a particle-tracking estimate (GPT) 'corroborated by' the measured dynamics; no streak or cross-correlation measurement was made, as the paper says (p. 13). Adequate for picosecond dynamics.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13
- **Would settle it:** A streak-camera or ponderomotive cross-correlation measurement.
- **Summary:** A simulated estimate, disclosed as such, not a measurement.

### A-03: 17 nm inelastic mean free path

**Claim (verbatim).** "At an electron energy of 100 keV, the inelastic mean free path in gold is approximately 17 nm [20]" (Methodology, p. 3)

**Internal evidence.** Only a citation is offered.

**Literature.** Seah and Dench compile data only for 0-10 000 eV [C-004]. Their elemental formula, 0.41(aE)^0.5 monolayers with a = 0.257 nm and E = 1e5 eV, gives 65.7 monolayers = 16.9 nm, so the 17 nm is a non-relativistic extrapolation a decade above the fitted range.

**Alternatives.** The true value at 100 keV was not established in this review: a modern relativistic calculation was not accessible.

**Standard practice.** A value at 100 keV should come from a relativistic calculation or measurement (P-9).

**Strongest reading.** The mean free path at 100 keV is comparable to or larger than the film thickness; the number 17 nm is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; paper: p. 3
- **Would settle it:** Cite a relativistic calculation or measurement at 100 keV.
- **Summary:** The source compiles data only to 10 keV; 17 nm is an extrapolation of it.

### A-04: homogeneous excitation through film

**Check.** The paper's own TTM calculations find the electron temperature homogeneous through 20 nm on sub-ps scales (p. 18, SI p. 8). The ballistic-transport reference [12] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The paper's two-temperature calculations support near-uniform heating of a 15-20 nm film.

### A-05: coexistence known up to 0.18 MJ/kg

**Check.** Mo et al. report incomplete melting with persistent coexistence at 0.18 MJ/kg, with solid peaks to 3000 ps [C-003]; coexistence also appears at 0.36 MJ/kg in their heterogeneous regime.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited source reports coexistence at 0.18 MJ/kg lasting nanoseconds.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
