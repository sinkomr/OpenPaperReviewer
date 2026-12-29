# Group C: Charge state, blockade and singlet-triplet qubit

### C-01: Target transition identified

**Check.** Fig. 3a shows the labelled triple points with an empty region wider than one line spacing, and blockade is later seen at the chosen transition; absolute hole number was not checked independently.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the triple-point map and later blockade.

### C-02: Blockade, not latching

**Claim (verbatim).** "Bimodality in the distribution for one of the two pulsing directions (orange) is caused by a spin-triplet state inhibiting charge tunnelling between operating and readout voltage points." (Fig. 3c caption, p. 7)

**Internal evidence.** Fig. 3c shows unimodal reference and mirrored-pulse distributions and a bimodal one only in one direction, 2750 shots each. Fig. 3e, 3f show coherent oscillations at the same points.

**Literature.** The criteria follow Ref. [40] [C-002], read as a preprint.

**Alternatives.** Latching: excluded by the mirrored sequence. Charge excitation without spin: would not give the long coherent oscillations of Fig. 3f.

**Standard practice.** Met.

**Strongest reading.** As claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c, 3f
- **Summary:** Mirrored pulse, references and oscillations support spin blockade.

### C-03: ST oscillations from g-factor difference

**Claim (verbatim).** "These oscillations are predominantly driven by g-factor differences between the two quantum dots [67]." (Qubit tuning, p. 8)

**Internal evidence.** No field dependence of the oscillation is shown. Read from Fig. 3f, the period is 85 ± 2 ns (11.8 ± 0.3 MHz). The Larmor resonances of Fig. 4b differ by 16 ± 1 MHz (175 and 191 MHz). At one field and one operating point the S-T0 frequency cannot be below the Zeeman difference, so the two were measured at different detunings (voltage-dependent g-factors) or fields, or something else is unaccounted for; the paper does not say. The ramp simulation uses 20 mT (Table S6) whereas p. 4 gives 30 mT unless stated.

**Literature.** Ref. [67] [C-006] studies S-T0 oscillations with large g-factor differences in a planar Ge hole double dot; it supports the mechanism in that system, not this measurement.

**Alternatives.** Residual exchange with g-factor difference: likely to contribute; its size is not measured.

**Standard practice.** Oscillation frequency against field.

**Strongest reading.** A g-factor difference is the expected cause in Ge holes; its dominance here is not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; Fig. 4b; Table S6; C-006
- **Would settle it:** S-T0 frequency against |B| at the Fig. 3f barrier setting, with the field used for Fig. 3 and 4 stated.
- **Summary:** No field dependence; 11.8 MHz oscillation versus 16 MHz Larmor splitting is unexplained.

### C-04: Nelder-Mead improves visibility

**Check.** Visibility rises from about 0.3 peak to peak (Fig. 3e) to about 0.6 (Fig. 3f) over 23 iterations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Before and after traces show the gain.

### C-05: Singlet-triplet qubit tuned autonomously

**Claim (verbatim).** "our pipeline autonomously tunes up a singlet-triplet qubit" (Abstract, p. 1)

**Internal evidence.** Fig. 3f shows singlet-triplet oscillations visible to 3 µs after the automated search and fine-tuning.

**Literature.** Ref. [40] [C-002] reports automated singlet-triplet tuning at 12 transitions, so the capability is established elsewhere.

**Alternatives.** An oscillation from another source (charge, latching): excluded by Fig. 3c.

**Standard practice.** A success rate would be needed for a claim of reliability, which this sentence does not make.

**Strongest reading.** As claimed, for one tile and one run.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c, 3f
- **Summary:** Coherent oscillations with blockade controls, from the shown run.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
