# 03 Scrutiny, group F: Scope and discussion

### F-01: Title: no slowing

**Claim (verbatim).** "Direct tracking finds no light-induced slowing of carbon nanotube diffusion in water" (Title)

**Internal evidence.** Flat D for shorter tubes (C-03), matching group means for longer tubes (D-02), order control (D-07).

**Literature.** Ref. 1 reports the effect from FCS and tracking [C-001].

**Alternatives.** A null can come from tracking a signal not produced by exciton-bearing tubes (B-01), an intensity lower than nominal (B-05), or insensitivity (no positive control, P-5). The paper states limits on low power, length, range and surfactant (p. 6-7).

**Standard practice.** One method, one surfactant, one instrument (P-11).

**Strongest reading.** In this deoxycholate sample, tracking did not resolve a slowing over roughly 0.1-3.5 kW/cm² at the particles; that is evidence against a large effect for the objects tracked, not a general absence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: title, p. 3-7; C-001
- **Would settle it:** An emission-verified, calibrated tracking series with a known viscosity change as positive control.
- **Summary:** No slowing is resolved, but particle identity, intensity scale and uncertainties limit what that excludes.

### F-02: Length should not matter

**Claim (verbatim).** "Because both the number of excitons and the frictional drag scale with length, the fractional change in D should be length-independent." (p. 6)

**Internal evidence.** Asserted.

**Literature.** Rod hydrodynamics gives drag proportional to L/(ln p + const) (recalled; the abstract of ref. 9 does not show it) [C-009, unverified].

**Alternatives.** Added exciton friction proportional to L against viscous drag proportional to L/ln p gives a ratio growing as ln p. Wall drag in a 3.5 µm layer lowers the fraction. End quenching works the other way, as the paper notes.

**Standard practice.** A scaling argument with its assumptions (P-7).

**Strongest reading.** The fraction varies only weakly with length, so length is unlikely to explain a factor-of-several difference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; paper: p. 6
- **Would settle it:** A fit of fractional change against length.
- **Summary:** Holds only approximately: drag per length depends on ln(L/d) and on walls.

### F-03: Lowest intensity above ref. 1 tracking

**Claim (verbatim).** "our lowest intensity (0.25 kW cm-2) exceeds the maximum at which Ref. 1 performed single-particle tracking (∼0.15 kW cm-2)." (p. 7)

**Internal evidence.** Nominal 0.25 kW/cm².

**Literature.** Ref. 1 gives 100 W/cm² at 200 mW without a definition [C-001].

**Alternatives.** With B-05 (50% transmission) the lowest value is 0.11-0.17 kW/cm².

**Standard practice.** As B-05.

**Strongest reading.** The two ranges may touch; the stated gap depends on two unlike definitions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: p. 7
- **Would settle it:** As for B-05.
- **Summary:** At the tubes the lowest intensity is about 0.11-0.17 kW/cm², comparable with ref. 1.

### F-04: FCS shows no saturation

**Claim (verbatim).** "However, the FCS data in Ref. 1 show no such saturation." (p. 7)

**Internal evidence.** None.

**Literature.** Ref. 1 FCS starts at 10 µW (Table ST9) [C-001], about 3.2 kW/cm² at w = 0.316 µm (1.4 at 0.48 µm).

**Alternatives.** A slowing that saturates below 0.25 kW/cm² would look in FCS like a constant offset plus any further slope; data starting far above cannot test it.

**Standard practice.** Data spanning the regime in question (P-10).

**Strongest reading.** Ref. 1's FCS is linear over its measured range only. A saturating term would also require a second process to give the FCS slope.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** FCS or tracking below 0.25 kW/cm².
- **Summary:** Ref. 1 has no FCS data below 10 µW, about 3 kW/cm², far above 0.25.

### F-05: Lengths from spread of D

**Claim (verbatim).** "For our shorter nanotubes, using the methods of Li and Tang [11] we estimate from their spread of diffusion coefficients the lengths 0.8-1.8 µm." (p. 6)

**Internal evidence.** Fig. 1a s.d. is about 0.85/2.45 = 35%. No inversion or noise subtraction is described.

**Literature.** Ref. 11 relates D to length for confined filaments [C-011].

**Alternatives.** My simulation (identical particles, D = 2.45, σ = 0.12, 100 ms) gives a relative s.d. of D of 34% at 25 frames, 23% at 50, 16% at 100 (27%, 21%, 16% after the slope cut). Track lengths are not given.

**Standard practice.** Deconvolve the sampling variance before reading a spread as a size distribution (P-18).

**Strongest reading.** A typical length near 1 µm follows from mean D; the range 0.8-1.8 µm does not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 1a; C-011
- **Would settle it:** The track-length distribution and a noise-subtracted width.
- **Summary:** Short-track statistics alone could produce much of the spread of D, and no noise subtraction is described.

### F-06: Surfactant choice

**Check.** Ref. 1 gives 41% for deoxycholate, 42% for (GT)10 and 27% for cholate [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Ref. 1 Table ST9 shows a 41% decrease, close to the largest.

## Group F summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
